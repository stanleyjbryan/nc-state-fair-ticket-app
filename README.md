# NC State Fair Ticket Sales App

A Python desktop app for selling and tracking NC State Fair tickets, built for BUS 442 (Information Systems Development) at NC State University, December 2026.

Staff enter a sale, the app calculates the total with 8% tax and saves it to a MySQL database. Managers can search sales by ticket type, view every transaction, and chart ticket prices.

**Built with:** Python, PyQt6 (Qt Designer), MySQL, pandas, Seaborn, Matplotlib

## Screens

| Dashboard | Purchase |
|---|---|
| ![Dashboard](screenshots/1_dashboard.png) | ![Purchase](screenshots/2_purchase.png) |

| Search | All transactions |
|---|---|
| ![Search](screenshots/3_search.png) | ![Display](screenshots/4_display.png) |

![Chart](screenshots/5_chart.png)

*Screenshots show sample data entered through the app's Purchase screen.*

## Features

- **Loads ticket prices** from `price_data.txt` into the database at startup, skipping types that already exist.
- **Validates input:** customer names (hyphens and apostrophes allowed), positive whole-number quantities and transaction IDs, and duplicate transaction IDs.
- **Saves sales** with 8% tax using parameterized SQL queries (protects against SQL injection).
- **Searches** by ticket type with a dropdown built from the database, showing matching sales and the average total.
- **Charts data** by loading query results into a pandas DataFrame and embedding a Seaborn chart in the window.
- **Handles errors** on every database call with clear messages.

## Files

| File | Purpose |
|---|---|
| `dashboard.py` | Main window; opens every other screen |
| `purchase.py` | Record a sale, calculate tax, save to MySQL |
| `search.py` | Search sales by ticket type |
| `display.py` | Show all transactions |
| `chart_display.py` | Seaborn chart embedded in PyQt |
| `*.ui` | Qt Designer layouts |
| `finalprojectdb.sql` | Creates the database and tables |
| `price_data.txt` | Ticket types and prices |
| `db_config.py` | Reads the database login from `config.ini` |

## How to run

1. Install Python 3 and MySQL.
2. Install the packages: `pip install PyQt6 mysql-connector-python pandas seaborn matplotlib`
3. Run `finalprojectdb.sql` in MySQL to create the database.
4. Copy `config.example.ini` to `config.ini` and enter your MySQL login.
5. Start the app: `python dashboard.py`

## Author

Stanley Bryan, B.S. Business Administration (Information Technology), NC State University
