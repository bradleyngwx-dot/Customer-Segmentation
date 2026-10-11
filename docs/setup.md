# Environment and first data load

## 1. Create the project environment

A virtual environment keeps this project's Python libraries separate from other projects. Run these commands in the VS Code PowerShell terminal:

```powershell
Set-Location 'C:\Users\bradl\Documents\Customer Segmentation'
& 'C:\Users\bradl\AppData\Local\Programs\Python\Python312\python.exe' -m venv .venv
.\.venv\Scripts\python.exe -m pip install 'pandas==3.0.6' 'openpyxl==3.1.5' ipykernel
```

The installed base interpreter was verified as Python 3.12.5. The pandas and openpyxl versions above are stable releases whose published Python requirements include Python 3.12. The notebook kernel package is resolved by pip to a compatible stable release. Installation and compatibility in this project remain unverified until these commands succeed.

Calling `.venv\Scripts\python.exe` explicitly uses this environment without needing to activate it or change PowerShell execution policy.

Verify the environment:

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "import sys, pandas, numpy, openpyxl, ipykernel; print(sys.executable); print(sys.version); print('pandas:', pandas.__version__); print('numpy:', numpy.__version__); print('openpyxl:', openpyxl.__version__); print('ipykernel:', ipykernel.__version__)"
```

After both checks succeed, record installed versions:

```powershell
.\.venv\Scripts\python.exe -m pip freeze | Set-Content -LiteralPath requirements.txt -Encoding utf8
```

We will add charting and ML libraries when their stages begin.

## 2. Download the real source

1. Open https://archive.ics.uci.edu/dataset/352/online+retail.
2. Click **Download** and extract the downloaded archive.
3. Copy the original **Online Retail.xlsx** into this project's **data/raw/** folder.
4. Keep the workbook unchanged. Do not remove rows, resave it, or replace it with a different dataset.
5. Record the actual download date and workbook checksum in the README:

```powershell
Get-FileHash -LiteralPath 'data\raw\Online Retail.xlsx' -Algorithm SHA256
```

The source workbook is now present. Its local extraction date and SHA-256 checksum are recorded in README.md. The full quality audit is still in progress.

## 3. Open the notebook in VS Code

Use the Microsoft Python and Jupyter extensions for VS Code if they are not already installed. Open **notebooks/01_data_loading.ipynb**. Use **Select Kernel** to select this project's **.venv** Python environment. If it is not listed, use **Python: Select Interpreter** in the Command Palette and select **.venv/Scripts/python.exe**, then select that environment as the notebook kernel.

Run the imports/path cell and the loading cell. Reading the Excel workbook can take a little time.

## First learner exercise

Add and run code to inspect the table's shape and first five rows. Send those outputs and your interpretation of what one raw row represents. Keep all records intact; cleaning decisions are a later exercise.

## References

- Python virtual environments: https://docs.python.org/3.12/library/venv.html
- pandas Excel loading: https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html
- VS Code notebooks: https://code.visualstudio.com/docs/datascience/jupyter-notebooks
- Selected package releases: https://pypi.org/project/pandas/3.0.6/ and https://pypi.org/project/openpyxl/3.1.5/
