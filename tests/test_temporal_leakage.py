import pandas as pd
import pytest

from src.preprocessing import make_snapshot


def test_purchase_at_cutoff_counts_only_toward_label():
    cutoff = pd.Timestamp("2011-09-01 00:00:00")
    purchases = pd.DataFrame({
        "CustomerID": ["C001", "C001"],
        "InvoiceNo": ["INV001", "INV002"],
        "InvoiceDate": pd.to_datetime(["2011-08-25 00:00:00", "2011-09-01 00:00:00"]),
        "Value": [40.0, 100.0],
    })

    snapshot = make_snapshot(purchases, cutoff)

    assert snapshot["CustomerID"].tolist() == ["C001"], "Expected one row for customer C001"
    customer = snapshot.iloc[0]
    assert customer["daysSinceLastPurchase"] == 7, (
        "Recency should be 7 days from 25 August, excluding the midnight purchase"
    )
    assert customer["numPurchases"] == 1, (
        "Only the 25 August invoice should count as a historical purchase"
    )
    assert customer["totalValue"] == 40, (
        "Historical spending should be £40, excluding the £100 purchase at the cutoff"
    )
    assert customer["label"] == 1, (
        "The purchase exactly at midnight on 1 September should set the label to 1"
    )


def test_future_data_removal_invariance():
    # Arrange
    cutoff = pd.Timestamp("2011-09-01 00:00:00")
    purchases = pd.DataFrame(
        [
            ("C001", "INV001", "2011-08-25", 40.0),
            ("C001", "INV002", "2011-09-01", 100.0),
            ("C002", "INV003", "2011-08-20", 65.0),  # History only
            ("C003", "INV004", "2011-09-05", 90.0),  # Future only
            ("C004", "INV005", "2011-07-12", 25.0),
            ("C004", "INV006", "2011-08-30", 55.0),
            ("C004", "INV007", "2011-09-10", 120.0),
            ("C004", "INV008", "2011-09-22", 30.0),
        ],
        columns=["CustomerID", "InvoiceNo", "InvoiceDate", "Value"],
    )
    purchases["InvoiceDate"] = pd.to_datetime(purchases["InvoiceDate"])

    # Act
    full = make_snapshot(purchases, cutoff)
    history = purchases.loc[purchases["InvoiceDate"] < cutoff].copy()
    past_only = make_snapshot(history, cutoff)

    # Assert that both snapshots contain exactly one row per eligible customer.
    for name, snapshot in [("full", full), ("past-only", past_only)]:
        ids = snapshot["CustomerID"].tolist()
        assert "C003" not in ids, f"Future-only customer C003 appeared in the {name} snapshot"
        assert sorted(ids) == ["C001", "C002", "C004"], (
            f"Expected one row each for C001, C002 and C004 in the {name} snapshot, got {ids}"
        )

    historical_columns = [
        "CustomerID",
        "daysSinceLastPurchase",
        "numPurchases",
        "totalValue",
        "lastPurchaseDate",
    ]
    pd.testing.assert_frame_equal(
        full[historical_columns].sort_values("CustomerID").reset_index(drop=True),
        past_only[historical_columns].sort_values("CustomerID").reset_index(drop=True),
        check_exact=True,
        obj="Historical features before and after removing transactions at or after cutoff",
    )

    # Labels depend on future purchases, so check them separately.
    full_labels = full.set_index("CustomerID")["label"].to_dict()
    past_labels = past_only.set_index("CustomerID")["label"].to_dict()
    assert full_labels == {"C001": 1, "C002": 0, "C004": 1}, (
        "Only C001 and C004 should have observed repurchases in the full dataset"
    )
    assert past_labels == {"C001": 0, "C002": 0, "C004": 0}, (
        "No repurchases should be visible after removing all transactions at or after the cutoff"
    )


def test_historical_window_boundary():
    # Arrange: put purchases on both sides of each historical boundary.
    cutoff = pd.Timestamp("2011-09-01 00:00:00")
    purchases = pd.DataFrame(
        [
            ("C001", "INV001", "2011-06-02 23:59:59", 5.0),
            ("C001", "INV002", "2011-06-03 00:00:00", 20.0),
            ("C001", "INV003", "2011-08-31 23:59:59", 50.0),
            ("C001", "INV004", "2011-09-01 00:00:00", 100.0),
            ("C002", "INV005", "2011-06-02 23:59:59", 30.0),  # Too early
            ("C003", "INV006", "2011-09-01 00:00:00", 40.0),  # At cutoff
        ],
        columns=["CustomerID", "InvoiceNo", "InvoiceDate", "Value"],
    )
    purchases["InvoiceDate"] = pd.to_datetime(purchases["InvoiceDate"])

    # Act
    snapshot = make_snapshot(purchases, cutoff)

    # Assert
    assert snapshot["CustomerID"].tolist() == ["C001"], (
        "Only C001 is eligible. C002 bought before the window and C003 at the cutoff"
    )
    customer = snapshot.iloc[0]
    assert customer["numPurchases"] == 2, "Only the 3 June and 31 August invoices should count"
    assert customer["totalValue"] == 70, "Historical spending should include only £20 and £50"
    assert customer["daysSinceLastPurchase"] == 1, (
        "A 31 August purchase is one calendar day before the 1 September cutoff"
    )


@pytest.mark.parametrize(
    "customer_id, subsequent_purchase, expected_label",
    [
        pytest.param("C001", "2011-09-01 00:00:00", 1, id="at-cutoff"),
        pytest.param("C002", "2011-09-30 23:59:59", 1, id="last-second-in-window"),
        pytest.param("C003", "2011-10-01 00:00:00", 0, id="at-outcome-end"),
        pytest.param("C004", "2011-10-15 00:00:00", 0, id="after-outcome-end"),
        pytest.param("C005", None, 0, id="no-repurchase"),
    ],
)
def test_outcome_window_boundary(customer_id, subsequent_purchase, expected_label):
    # Arrange: a historical invoice makes each customer eligible even without a repurchase.
    cutoff = pd.Timestamp("2011-09-01 00:00:00")
    rows = [(customer_id, "INV001", "2011-08-25 12:00:00", 40.0)]
    if subsequent_purchase is not None:
        rows.append((customer_id, "INV002", subsequent_purchase, 25.0))
    purchases = pd.DataFrame(rows, columns=["CustomerID", "InvoiceNo", "InvoiceDate", "Value"])
    purchases["InvoiceDate"] = pd.to_datetime(purchases["InvoiceDate"])

    # Act
    snapshot = make_snapshot(purchases, cutoff)

    # Assert
    assert snapshot["CustomerID"].tolist() == [customer_id], (
        f"Expected one row for {customer_id} because of the 25 August purchase"
    )
    assert snapshot.iloc[0]["label"] == expected_label, (
        f"Expected label {expected_label} for {customer_id} with subsequent purchase "
        f"{subsequent_purchase}. Only purchases from 1 September through 30 September count"
    )


def test_customer_aggregation_integrity():
    # Arrange: interleave customers and put the most recent C001 invoice first.
    cutoff = pd.Timestamp("2011-09-01")
    purchases = pd.DataFrame(
        [
            ("C001", "INV002", "Product C", "2011-08-27", 40.0),
            ("C002", "INV003", "Product A", "2011-08-31", 15.0),
            ("C001", "INV001", "Product A", "2011-08-10", 20.0),
            ("C001", "INV001", "Product B", "2011-08-10", 30.0),
        ],
        columns=["CustomerID", "InvoiceNo", "Description", "InvoiceDate", "Value"],
    )
    purchases["InvoiceDate"] = pd.to_datetime(purchases["InvoiceDate"])

    # Act
    snapshot = make_snapshot(purchases, cutoff).set_index("CustomerID")

    # Assert
    assert sorted(snapshot.index) == ["C001", "C002"], "Expected exactly one row per customer"
    assert snapshot.at["C001", "numPurchases"] == 2, (
        "C001 has two distinct invoices even though INV001 contains two product lines"
    )
    assert snapshot.at["C001", "totalValue"] == 90, "C001 should include all three product values"
    assert snapshot.at["C001", "daysSinceLastPurchase"] == 5, (
        "C001's most recent purchase was 27 August, regardless of row order"
    )
    assert snapshot.at["C002", "numPurchases"] == 1, "Only INV003 belongs to C002"
    assert snapshot.at["C002", "totalValue"] == 15, "C002 should include only its own £15 purchase"
    assert snapshot.at["C002", "daysSinceLastPurchase"] == 1, "C002 last bought on 31 August"
