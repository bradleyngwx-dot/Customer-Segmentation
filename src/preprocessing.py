import pandas as pd


def make_snapshot(valid_purchase_df, cutoff):
    history_start = cutoff - pd.Timedelta(days=90)
    target_end = cutoff + pd.Timedelta(days=30)

    history = valid_purchase_df.loc[
        (valid_purchase_df["InvoiceDate"] >= history_start)
        & (valid_purchase_df["InvoiceDate"] < cutoff)
    ]

    future_ids = valid_purchase_df.loc[
        (valid_purchase_df["InvoiceDate"] >= cutoff)
        & (valid_purchase_df["InvoiceDate"] < target_end),
        "CustomerID"
    ]

    customers = history.groupby("CustomerID", as_index=False).agg(
        lastPurchaseDate=("InvoiceDate", "max"),
        numPurchases=("InvoiceNo", "nunique"),
        totalValue=("Value", "sum"),
    )
    customers["daysSinceLastPurchase"] = (
        cutoff - customers["lastPurchaseDate"].dt.normalize()
    ).dt.days
    customers["label"] = customers["CustomerID"].isin(future_ids).astype(int)
    return customers
