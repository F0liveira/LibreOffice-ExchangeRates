import uno
import urllib.request
import json

# ==================== GLOBAL CONFIGURATION VARIABLES ====================
SHEET_NAME = "API - Exchange Rates"
API_BASE_URL = "https://open.er-api.com/v6/latest/"
START_ROW = 3                          # First data row (1-based)
CURRENCY_PAIR_COLUMN = 0               # Column A
RATE_RESULT_COLUMN = 1                 # Column B
MAX_ROWS = 998

DEFAULT_PAIRS = [
    "EUR/USD",
    "USD/EUR",
    "USD/JPY",
    "GBP/USD",
    "USD/GBP",
    "USD/CHF",
    "EUR/GBP",
]
# =====================================================================

def get_or_create_sheet(doc, sheet_name):
    """Create or retrieve sheet with the exact requested header."""
    sheets = doc.Sheets
    if sheets.hasByName(sheet_name):
        return sheets.getByName(sheet_name)

    sheets.insertNewByName(sheet_name, sheets.getCount())
    sheet = sheets.getByName(sheet_name)

    # Custom Header
    # A1: open.er-api
    cell_a1 = sheet.getCellByPosition(0, 0)
    cell_a1.setString("open.er-api")
    cell_a1.CharWeight = 150  # Bold

    # A2: Pair
    cell_a2 = sheet.getCellByPosition(0, 1)
    cell_a2.setString("Pair")
    cell_a2.CharWeight = 150  # Bold

    # B2: Value
    cell_b2 = sheet.getCellByPosition(1, 1)
    cell_b2.setString("Value")
    cell_b2.CharWeight = 150  # Bold

    # Populate default pairs from A3 downward
    for i, pair in enumerate(DEFAULT_PAIRS):
        row = START_ROW + i - 1
        sheet.getCellByPosition(CURRENCY_PAIR_COLUMN, row).setString(pair)

    return sheet


def update_exchange_rates(*args):
    """Main function: fetch rates, update sheet, and protect it."""
    doc = XSCRIPTCONTEXT.getDocument()
    sheet = get_or_create_sheet(doc, SHEET_NAME)
    doc.CurrentController.setActiveSheet(sheet)

    success_count = 0
    error_count = 0

    for row in range(START_ROW - 1, START_ROW - 1 + MAX_ROWS):
        pair_cell = sheet.getCellByPosition(CURRENCY_PAIR_COLUMN, row)
        pair = pair_cell.getString().strip()

        if not pair:
            continue
        if '/' not in pair:
            rate_cell = sheet.getCellByPosition(RATE_RESULT_COLUMN, row)
            rate_cell.setString("Invalid format (use BASE/TARGET)")
            error_count += 1
            continue

        base, target = [x.strip().upper() for x in pair.split('/', 1)]

        try:
            url = f"{API_BASE_URL}{base}"
            with urllib.request.urlopen(url, timeout=15) as response:
                data = json.loads(response.read().decode())

            if data.get("result") == "success":
                rates = data.get("rates", {})
                if target in rates:
                    rate = rates[target]
                    rate_cell = sheet.getCellByPosition(RATE_RESULT_COLUMN, row)
                    rate_cell.setValue(rate)
                    rate_cell.NumberFormat = 2  # Decimal format for clean display
                    success_count += 1
                else:
                    raise ValueError(f"Target '{target}' not available")
            else:
                raise Exception(data.get("error", "API error"))

        except Exception as e:
            rate_cell = sheet.getCellByPosition(RATE_RESULT_COLUMN, row)
            rate_cell.setString(f"Error: {str(e)}")
            error_count += 1

    # Safe sheet protection (handles different LibreOffice versions)
    try:
        sheet.Protect("")          # Standard call with empty password
    except Exception:
        try:
            # Fallback for versions where Protect expects no argument or different interface
            sheet.Protect()
        except Exception:
            pass  # Protection failed, but rates are already updated

    # Feedback message
    msg = f"Exchange rates updated successfully.\n\nSuccess: {success_count}\nErrors: {error_count}"
    toolkit = uno.getComponentContext().ServiceManager.createInstanceWithContext(
        "com.sun.star.awt.Toolkit", uno.getComponentContext())
    msgbox = toolkit.createMessageBox(None, 0, 0, "Update Complete", msg)
    msgbox.execute()


g_exportedScripts = (update_exchange_rates,)