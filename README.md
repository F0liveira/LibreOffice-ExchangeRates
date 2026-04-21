# LibreOffice Exchange Rates

A simple Python macro for **LibreOffice Calc** that fetches current exchange rates from the free [open.er-api.com](https://open.er-api.com) API and updates them in a dedicated sheet.

The macro reads currency pairs (e.g., `EUR/USD`, `USD/JPY`) from the script, retrieves the corresponding rates and writes the results starting from cell **B3**.

## Features

- Creates or uses a sheet named **"API - Exchange Rates"**.
- Custom header exactly as specified:
  - **A1**: `open.er-api`
  - **A2**: `Pair`
  - **B2**: `Value`
- Easy configuration via global variables at the top of the script.
- Column A (currency pairs) remains fully editable.
- User-friendly success/error feedback via message box.

## Sheet Layout (after first run)

| A               | B       |
|-----------------|---------|
| **open.er-api** |         |
| **Pair**        | **Value** |
| EUR/USD         | 1.19    |
| USD/EUR         | 0.84    |
| USD/JPY         | 152.35  |
| ...             | ...     |

## Installation

### 1. Macro Security Settings

Before using any macro, adjust LibreOffice security:

1. Go to **Tools → Options** (or **LibreOffice → Preferences** on macOS).
2. Navigate to **Security → Macro Security**.
3. Set the security level to **Medium** or **High**.
4. (Recommended) Add the folder containing your macro to **Trusted Sources**.

### 2. Place the Python Script

LibreOffice loads Python macros (`.py` files) from two locations:

**User-specific path** (recommended):

- **Linux**: `~/.config/libreoffice/4/user/Scripts/python/`
- **Windows**: `C:\Users\<YourUsername>\AppData\Roaming\LibreOffice\4\user\Scripts\python\`
- **macOS**: `/Users/<YourUsername>/Library/Application Support/LibreOffice/4/user/Scripts/python/`

**All-users (system) path** (requires administrator rights):

- **Linux**: `/usr/lib64/libreoffice/share/Scripts/python/` (or similar)
- **Windows**: `%APPDATA%\LibreOffice\4\user\Scripts\python\`
- **macOS**: Not commonly used.

**Note**: If the `Scripts/python` folders do not exist, create them manually.

1. Copy the file `exchange_rates.py` into the chosen folder.
2. Restart LibreOffice.

### 3. (Optional but Recommended) Install APSO Extension

For easier macro management, install the **Alternative Python Script Organizer (APSO)**:

https://extensions.libreoffice.org/extensions/apso-alternative-script-organizer-for-python

After installation, use **Tools → Macros → Organize Python Scripts**.

## Configuration

Edit the global variables at the top of `exchange_rates.py`:

```python
SHEET_NAME = "API - Exchange Rates"    # Sheet name
API_BASE_URL = "https://open.er-api.com/v6/latest/"
START_ROW = 3                          # First data row (1-based)
CURRENCY_PAIR_COLUMN = 0               # Column A (0 = A)
RATE_RESULT_COLUMN = 1                 # Column B (1 = B)
MAX_ROWS = 998                         # Maximum rows to process

DEFAULT_PAIRS = [                      # Populated on first sheet creation
    "EUR/USD",
    "USD/EUR",
    "USD/JPY",
    "GBP/USD",
    "USD/GBP",
    "USD/CHF",
    "EUR/GBP",
    # Add or remove pairs here
]
```

## Usage

1. Open any Calc spreadsheet.
2. Run the macro for the first time:
   Tools → Macros → Run Macro → My Macros → exchange_rates → update_exchange_rates → Run.
   This creates the "API - Exchange Rates" sheet with the custom header and default pairs.

## How It Works

* The macro fetches rates using the free endpoint https://open.er-api.com/v6/latest/BASE.
* Results are stored as numeric values in column B with proper decimal formatting.
* Errors (network issues, invalid pairs, API problems) are displayed directly in the affected cells.

## Limitations & Notes

* The free API does not require an API key but is subject to rate limiting.
* Currency pairs must follow the BASE/TARGET format (both codes in uppercase).
* Tested with recent LibreOffice versions (2024–2026).

## License

This project is open source and released under the MIT License. Feel free to use, modify and distribute it.

## Contributing

Suggestions, improvements and pull requests are welcome. Please open an issue for any bugs or feature requests.