import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(42)
random.seed(42)

OUTPUT_DIR = "datasets"

# --- Configuration ---
YEARS = [2022, 2023, 2024, 2025]
MONTHS = list(range(1, 13))
DEPARTMENTS = ["Finance", "Sales", "Marketing", "Operations", "IT", "HR", "R&D"]
REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"]
COST_CENTERS = ["CC-1001", "CC-1002", "CC-1003", "CC-1004", "CC-1005", "CC-1006", "CC-1007"]
PRODUCT_LINES = ["Wealth Management", "Corporate Banking", "Retail Banking", "Insurance", "Investment Banking"]
CURRENCIES = ["USD", "EUR", "GBP", "JPY", "AUD"]
CUSTOMER_SEGMENTS = ["Enterprise", "Mid-Market", "SMB", "Consumer"]

# =====================================================
# 1. Revenue Dataset
# =====================================================
def generate_revenue():
    rows = []
    base_rev = {
        "Wealth Management": 2500000,
        "Corporate Banking": 4000000,
        "Retail Banking": 3200000,
        "Insurance": 1800000,
        "Investment Banking": 5500000,
    }
    for year in YEARS:
        growth = 1 + (year - 2022) * 0.08
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            seasonality = 1 + 0.05 * np.sin(2 * np.pi * month / 12)
            for product in PRODUCT_LINES:
                for region in REGIONS:
                    for segment in CUSTOMER_SEGMENTS:
                        region_factor = {"North America": 1.0, "Europe": 0.85, "Asia Pacific": 0.7,
                                         "Latin America": 0.4, "Middle East & Africa": 0.3}[region]
                        segment_factor = {"Enterprise": 1.0, "Mid-Market": 0.6, "SMB": 0.3, "Consumer": 0.15}[segment]
                        base = base_rev[product] * growth * seasonality * region_factor * segment_factor
                        actual = base * np.random.uniform(0.88, 1.12)
                        budget = base * np.random.uniform(0.95, 1.05)
                        transactions = int(actual / np.random.uniform(800, 5000))
                        rows.append({
                            "Date": f"{year}-{month:02d}-01",
                            "Year": year,
                            "Month": month,
                            "Month_Name": datetime(year, month, 1).strftime("%B"),
                            "Quarter": f"Q{(month - 1) // 3 + 1}",
                            "Product_Line": product,
                            "Region": region,
                            "Customer_Segment": segment,
                            "Revenue_Actual": round(actual, 2),
                            "Revenue_Budget": round(budget, 2),
                            "Revenue_Forecast": round(actual * np.random.uniform(0.97, 1.03), 2),
                            "Transaction_Count": transactions,
                            "Avg_Transaction_Value": round(actual / max(transactions, 1), 2),
                            "New_Customers": int(transactions * np.random.uniform(0.05, 0.2)),
                            "Returning_Customers": int(transactions * np.random.uniform(0.6, 0.85)),
                            "Currency": random.choice(CURRENCIES),
                        })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/revenue.csv", index=False)
    print(f"Revenue: {len(df)} rows")
    return df


# =====================================================
# 2. Expenses Dataset
# =====================================================
def generate_expenses():
    expense_categories = {
        "Salaries & Benefits": (800000, 1500000),
        "Technology & Infrastructure": (200000, 600000),
        "Marketing & Advertising": (100000, 400000),
        "Office & Facilities": (80000, 250000),
        "Travel & Entertainment": (30000, 120000),
        "Professional Services": (50000, 200000),
        "Compliance & Regulatory": (40000, 150000),
        "Depreciation & Amortization": (60000, 180000),
        "Insurance": (20000, 80000),
        "Training & Development": (15000, 60000),
    }
    rows = []
    for year in YEARS:
        inflation = 1 + (year - 2022) * 0.04
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            for dept in DEPARTMENTS:
                dept_factor = {"Finance": 0.9, "Sales": 1.1, "Marketing": 0.8, "Operations": 1.0,
                               "IT": 1.2, "HR": 0.7, "R&D": 1.3}[dept]
                for category, (low, high) in expense_categories.items():
                    base = np.random.uniform(low, high) * dept_factor * inflation / 12
                    actual = base * np.random.uniform(0.85, 1.15)
                    budget = base * np.random.uniform(0.95, 1.05)
                    rows.append({
                        "Date": f"{year}-{month:02d}-01",
                        "Year": year,
                        "Month": month,
                        "Month_Name": datetime(year, month, 1).strftime("%B"),
                        "Quarter": f"Q{(month - 1) // 3 + 1}",
                        "Department": dept,
                        "Cost_Center": COST_CENTERS[DEPARTMENTS.index(dept)],
                        "Expense_Category": category,
                        "Expense_Actual": round(actual, 2),
                        "Expense_Budget": round(budget, 2),
                        "Variance": round(actual - budget, 2),
                        "Variance_Pct": round((actual - budget) / budget * 100, 2),
                        "Is_Capital_Expense": category in ["Technology & Infrastructure", "Depreciation & Amortization"],
                        "Approval_Status": random.choice(["Approved", "Approved", "Approved", "Pending", "Under Review"]),
                    })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/expenses.csv", index=False)
    print(f"Expenses: {len(df)} rows")
    return df


# =====================================================
# 3. Profit & Loss (Income Statement) Dataset
# =====================================================
def generate_profit_loss():
    rows = []
    for year in YEARS:
        growth = 1 + (year - 2022) * 0.08
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            for product in PRODUCT_LINES:
                gross_rev = np.random.uniform(8000000, 18000000) * growth / 12
                discounts = gross_rev * np.random.uniform(0.02, 0.06)
                net_rev = gross_rev - discounts
                cogs = net_rev * np.random.uniform(0.35, 0.50)
                gross_profit = net_rev - cogs
                opex_selling = gross_profit * np.random.uniform(0.10, 0.18)
                opex_admin = gross_profit * np.random.uniform(0.08, 0.14)
                opex_rd = gross_profit * np.random.uniform(0.05, 0.10)
                total_opex = opex_selling + opex_admin + opex_rd
                operating_income = gross_profit - total_opex
                interest_income = operating_income * np.random.uniform(0.01, 0.03)
                interest_expense = operating_income * np.random.uniform(0.02, 0.05)
                other_income = operating_income * np.random.uniform(-0.02, 0.02)
                ebt = operating_income + interest_income - interest_expense + other_income
                tax = ebt * np.random.uniform(0.20, 0.28) if ebt > 0 else 0
                net_income = ebt - tax
                rows.append({
                    "Date": f"{year}-{month:02d}-01",
                    "Year": year,
                    "Month": month,
                    "Month_Name": datetime(year, month, 1).strftime("%B"),
                    "Quarter": f"Q{(month - 1) // 3 + 1}",
                    "Product_Line": product,
                    "Gross_Revenue": round(gross_rev, 2),
                    "Discounts_Allowances": round(discounts, 2),
                    "Net_Revenue": round(net_rev, 2),
                    "Cost_of_Goods_Sold": round(cogs, 2),
                    "Gross_Profit": round(gross_profit, 2),
                    "Gross_Margin_Pct": round(gross_profit / net_rev * 100, 2),
                    "OpEx_Selling": round(opex_selling, 2),
                    "OpEx_Administrative": round(opex_admin, 2),
                    "OpEx_Research_Development": round(opex_rd, 2),
                    "Total_Operating_Expenses": round(total_opex, 2),
                    "Operating_Income": round(operating_income, 2),
                    "Operating_Margin_Pct": round(operating_income / net_rev * 100, 2),
                    "Interest_Income": round(interest_income, 2),
                    "Interest_Expense": round(interest_expense, 2),
                    "Other_Income_Expense": round(other_income, 2),
                    "Earnings_Before_Tax": round(ebt, 2),
                    "Income_Tax": round(tax, 2),
                    "Net_Income": round(net_income, 2),
                    "Net_Margin_Pct": round(net_income / net_rev * 100, 2) if net_rev > 0 else 0,
                })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/profit_and_loss.csv", index=False)
    print(f"Profit & Loss: {len(df)} rows")
    return df


# =====================================================
# 4. Balance Sheet Dataset
# =====================================================
def generate_balance_sheet():
    rows = []
    for year in YEARS:
        growth = 1 + (year - 2022) * 0.10
        for quarter in range(1, 5):
            if year == 2025 and quarter > 1:
                break
            month = quarter * 3
            total_assets_base = 500000000 * growth
            cash = total_assets_base * np.random.uniform(0.08, 0.15)
            short_investments = total_assets_base * np.random.uniform(0.05, 0.10)
            accounts_receivable = total_assets_base * np.random.uniform(0.10, 0.18)
            inventory = total_assets_base * np.random.uniform(0.02, 0.05)
            prepaid = total_assets_base * np.random.uniform(0.01, 0.03)
            current_assets = cash + short_investments + accounts_receivable + inventory + prepaid
            ppe = total_assets_base * np.random.uniform(0.15, 0.25)
            intangibles = total_assets_base * np.random.uniform(0.10, 0.20)
            goodwill = total_assets_base * np.random.uniform(0.05, 0.12)
            long_investments = total_assets_base * np.random.uniform(0.08, 0.15)
            non_current_assets = ppe + intangibles + goodwill + long_investments
            total_assets = current_assets + non_current_assets
            accounts_payable = total_assets * np.random.uniform(0.05, 0.10)
            short_debt = total_assets * np.random.uniform(0.03, 0.08)
            accrued_liabilities = total_assets * np.random.uniform(0.02, 0.05)
            current_liabilities = accounts_payable + short_debt + accrued_liabilities
            long_debt = total_assets * np.random.uniform(0.15, 0.30)
            deferred_tax = total_assets * np.random.uniform(0.02, 0.05)
            non_current_liabilities = long_debt + deferred_tax
            total_liabilities = current_liabilities + non_current_liabilities
            equity = total_assets - total_liabilities
            common_stock = equity * np.random.uniform(0.10, 0.20)
            retained_earnings = equity * np.random.uniform(0.60, 0.80)
            other_equity = equity - common_stock - retained_earnings

            rows.append({
                "Date": f"{year}-{month:02d}-01",
                "Year": year,
                "Quarter": f"Q{quarter}",
                "Cash_And_Equivalents": round(cash, 2),
                "Short_Term_Investments": round(short_investments, 2),
                "Accounts_Receivable": round(accounts_receivable, 2),
                "Inventory": round(inventory, 2),
                "Prepaid_Expenses": round(prepaid, 2),
                "Total_Current_Assets": round(current_assets, 2),
                "Property_Plant_Equipment": round(ppe, 2),
                "Intangible_Assets": round(intangibles, 2),
                "Goodwill": round(goodwill, 2),
                "Long_Term_Investments": round(long_investments, 2),
                "Total_Non_Current_Assets": round(non_current_assets, 2),
                "Total_Assets": round(total_assets, 2),
                "Accounts_Payable": round(accounts_payable, 2),
                "Short_Term_Debt": round(short_debt, 2),
                "Accrued_Liabilities": round(accrued_liabilities, 2),
                "Total_Current_Liabilities": round(current_liabilities, 2),
                "Long_Term_Debt": round(long_debt, 2),
                "Deferred_Tax_Liabilities": round(deferred_tax, 2),
                "Total_Non_Current_Liabilities": round(non_current_liabilities, 2),
                "Total_Liabilities": round(total_liabilities, 2),
                "Common_Stock": round(common_stock, 2),
                "Retained_Earnings": round(retained_earnings, 2),
                "Other_Equity": round(other_equity, 2),
                "Total_Shareholders_Equity": round(equity, 2),
                "Current_Ratio": round(current_assets / current_liabilities, 2),
                "Debt_To_Equity": round(total_liabilities / equity, 2),
                "Quick_Ratio": round((cash + short_investments + accounts_receivable) / current_liabilities, 2),
            })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/balance_sheet.csv", index=False)
    print(f"Balance Sheet: {len(df)} rows")
    return df


# =====================================================
# 5. Cash Flow Dataset
# =====================================================
def generate_cash_flow():
    rows = []
    for year in YEARS:
        growth = 1 + (year - 2022) * 0.08
        for quarter in range(1, 5):
            if year == 2025 and quarter > 1:
                break
            month = quarter * 3
            net_income = np.random.uniform(15000000, 35000000) * growth
            depreciation = net_income * np.random.uniform(0.08, 0.15)
            amortization = net_income * np.random.uniform(0.03, 0.07)
            stock_comp = net_income * np.random.uniform(0.02, 0.05)
            ar_change = net_income * np.random.uniform(-0.08, 0.05)
            ap_change = net_income * np.random.uniform(-0.04, 0.06)
            inventory_change = net_income * np.random.uniform(-0.03, 0.03)
            other_ops = net_income * np.random.uniform(-0.02, 0.02)
            operating_cf = net_income + depreciation + amortization + stock_comp - ar_change + ap_change - inventory_change + other_ops
            capex = -abs(net_income * np.random.uniform(0.10, 0.25))
            acquisitions = -abs(net_income * np.random.uniform(0, 0.15)) if random.random() > 0.5 else 0
            invest_purchases = -abs(net_income * np.random.uniform(0.05, 0.15))
            invest_sales = abs(net_income * np.random.uniform(0.02, 0.08))
            investing_cf = capex + acquisitions + invest_purchases + invest_sales
            debt_issuance = abs(net_income * np.random.uniform(0, 0.10)) if random.random() > 0.6 else 0
            debt_repayment = -abs(net_income * np.random.uniform(0.03, 0.10))
            dividends = -abs(net_income * np.random.uniform(0.15, 0.30))
            buybacks = -abs(net_income * np.random.uniform(0, 0.10)) if random.random() > 0.5 else 0
            financing_cf = debt_issuance + debt_repayment + dividends + buybacks
            net_change = operating_cf + investing_cf + financing_cf

            rows.append({
                "Date": f"{year}-{month:02d}-01",
                "Year": year,
                "Quarter": f"Q{quarter}",
                "Net_Income": round(net_income, 2),
                "Depreciation": round(depreciation, 2),
                "Amortization": round(amortization, 2),
                "Stock_Based_Compensation": round(stock_comp, 2),
                "Change_In_Accounts_Receivable": round(ar_change, 2),
                "Change_In_Accounts_Payable": round(ap_change, 2),
                "Change_In_Inventory": round(inventory_change, 2),
                "Other_Operating_Activities": round(other_ops, 2),
                "Operating_Cash_Flow": round(operating_cf, 2),
                "Capital_Expenditures": round(capex, 2),
                "Acquisitions": round(acquisitions, 2),
                "Investment_Purchases": round(invest_purchases, 2),
                "Investment_Sales": round(invest_sales, 2),
                "Investing_Cash_Flow": round(investing_cf, 2),
                "Debt_Issuance": round(debt_issuance, 2),
                "Debt_Repayment": round(debt_repayment, 2),
                "Dividends_Paid": round(dividends, 2),
                "Share_Buybacks": round(buybacks, 2),
                "Financing_Cash_Flow": round(financing_cf, 2),
                "Net_Change_In_Cash": round(net_change, 2),
                "Free_Cash_Flow": round(operating_cf + capex, 2),
            })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/cash_flow.csv", index=False)
    print(f"Cash Flow: {len(df)} rows")
    return df


# =====================================================
# 6. KPI Metrics Dataset
# =====================================================
def generate_kpi_metrics():
    rows = []
    for year in YEARS:
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            base_year_factor = 1 + (year - 2022) * 0.06
            rows.append({
                "Date": f"{year}-{month:02d}-01",
                "Year": year,
                "Month": month,
                "Month_Name": datetime(year, month, 1).strftime("%B"),
                "Quarter": f"Q{(month - 1) // 3 + 1}",
                "Return_On_Equity_Pct": round(np.random.uniform(12, 22) * base_year_factor / base_year_factor, 2),
                "Return_On_Assets_Pct": round(np.random.uniform(2.5, 6.0), 2),
                "Earnings_Per_Share": round(np.random.uniform(2.5, 6.5) * base_year_factor, 2),
                "Price_To_Earnings_Ratio": round(np.random.uniform(12, 25), 2),
                "Debt_To_Equity_Ratio": round(np.random.uniform(0.3, 1.2), 2),
                "Current_Ratio": round(np.random.uniform(1.2, 2.5), 2),
                "Quick_Ratio": round(np.random.uniform(0.8, 2.0), 2),
                "Net_Interest_Margin_Pct": round(np.random.uniform(2.0, 4.5), 2),
                "Cost_To_Income_Ratio_Pct": round(np.random.uniform(45, 68), 2),
                "Loan_To_Deposit_Ratio_Pct": round(np.random.uniform(70, 95), 2),
                "Non_Performing_Loan_Ratio_Pct": round(np.random.uniform(0.5, 3.5), 2),
                "Capital_Adequacy_Ratio_Pct": round(np.random.uniform(12, 18), 2),
                "Tier_1_Capital_Ratio_Pct": round(np.random.uniform(10, 16), 2),
                "Customer_Acquisition_Cost": round(np.random.uniform(150, 450) * base_year_factor, 2),
                "Customer_Lifetime_Value": round(np.random.uniform(5000, 25000) * base_year_factor, 2),
                "Revenue_Per_Employee": round(np.random.uniform(80000, 200000) * base_year_factor, 2),
                "Employee_Count": int(np.random.uniform(4500, 5500) * base_year_factor),
                "Customer_Satisfaction_Score": round(np.random.uniform(7.0, 9.5), 1),
                "Digital_Adoption_Rate_Pct": round(min(np.random.uniform(55, 85) + (year - 2022) * 5, 98), 2),
            })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/kpi_metrics.csv", index=False)
    print(f"KPI Metrics: {len(df)} rows")
    return df


# =====================================================
# 7. Budget vs Actual Dataset
# =====================================================
def generate_budget_vs_actual():
    rows = []
    for year in YEARS:
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            for dept in DEPARTMENTS:
                for category in ["Revenue", "Personnel", "Technology", "Marketing", "Operations", "Other"]:
                    base = {
                        "Revenue": np.random.uniform(500000, 2000000),
                        "Personnel": np.random.uniform(300000, 800000),
                        "Technology": np.random.uniform(100000, 400000),
                        "Marketing": np.random.uniform(50000, 250000),
                        "Operations": np.random.uniform(80000, 300000),
                        "Other": np.random.uniform(20000, 100000),
                    }[category]
                    budget = base * (1 + (year - 2022) * 0.05)
                    actual = budget * np.random.uniform(0.82, 1.18)
                    forecast = budget * np.random.uniform(0.92, 1.08)
                    rows.append({
                        "Date": f"{year}-{month:02d}-01",
                        "Year": year,
                        "Month": month,
                        "Month_Name": datetime(year, month, 1).strftime("%B"),
                        "Quarter": f"Q{(month - 1) // 3 + 1}",
                        "Department": dept,
                        "Budget_Category": category,
                        "Budget_Amount": round(budget, 2),
                        "Actual_Amount": round(actual, 2),
                        "Forecast_Amount": round(forecast, 2),
                        "Variance_Amount": round(actual - budget, 2),
                        "Variance_Pct": round((actual - budget) / budget * 100, 2),
                        "Favorable": actual <= budget if category != "Revenue" else actual >= budget,
                    })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/budget_vs_actual.csv", index=False)
    print(f"Budget vs Actual: {len(df)} rows")
    return df


# =====================================================
# 8. Accounts Receivable / Payable Aging
# =====================================================
def generate_ar_aging():
    rows = []
    aging_buckets = ["Current", "1-30 Days", "31-60 Days", "61-90 Days", "91-120 Days", "120+ Days"]
    customers = [f"Client_{i:03d}" for i in range(1, 51)]
    for year in YEARS:
        for quarter in range(1, 5):
            if year == 2025 and quarter > 1:
                break
            month = quarter * 3
            for customer in customers:
                total_outstanding = np.random.uniform(50000, 2000000)
                remaining = total_outstanding
                for i, bucket in enumerate(aging_buckets):
                    if i < len(aging_buckets) - 1:
                        pct = np.random.dirichlet(np.array([6, 3, 2, 1.5, 1, 0.5]))[i]
                        amount = total_outstanding * pct
                    else:
                        amount = remaining
                    remaining -= amount
                    rows.append({
                        "Date": f"{year}-{month:02d}-01",
                        "Year": year,
                        "Quarter": f"Q{quarter}",
                        "Customer_ID": customer,
                        "Customer_Segment": random.choice(CUSTOMER_SEGMENTS),
                        "Region": random.choice(REGIONS),
                        "Aging_Bucket": bucket,
                        "Outstanding_Amount": round(max(amount, 0), 2),
                        "Credit_Limit": round(total_outstanding * np.random.uniform(1.2, 2.5), 2),
                        "Days_Sales_Outstanding": int(np.random.uniform(25, 90)),
                        "Risk_Rating": random.choice(["Low", "Low", "Medium", "Medium", "High"]),
                    })
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/accounts_receivable_aging.csv", index=False)
    print(f"AR Aging: {len(df)} rows")
    return df


# =====================================================
# 9. GL (General Ledger) Transactions
# =====================================================
def generate_gl_transactions():
    account_map = {
        "1000-Cash": "Asset",
        "1100-Accounts Receivable": "Asset",
        "1200-Inventory": "Asset",
        "1500-Fixed Assets": "Asset",
        "2000-Accounts Payable": "Liability",
        "2100-Short Term Debt": "Liability",
        "2500-Long Term Debt": "Liability",
        "3000-Common Stock": "Equity",
        "3100-Retained Earnings": "Equity",
        "4000-Service Revenue": "Revenue",
        "4100-Interest Income": "Revenue",
        "4200-Fee Income": "Revenue",
        "5000-Salaries Expense": "Expense",
        "5100-Rent Expense": "Expense",
        "5200-Utilities Expense": "Expense",
        "5300-Technology Expense": "Expense",
        "5400-Marketing Expense": "Expense",
    }
    rows = []
    txn_id = 10001
    for year in YEARS:
        for month in MONTHS:
            if year == 2025 and month > 3:
                break
            num_txns = np.random.randint(80, 150)
            for _ in range(num_txns):
                day = min(np.random.randint(1, 29), 28)
                account = random.choice(list(account_map.keys()))
                account_type = account_map[account]
                amount = round(np.random.uniform(500, 500000), 2)
                is_debit = random.choice([True, False])
                rows.append({
                    "Transaction_ID": f"TXN-{txn_id}",
                    "Date": f"{year}-{month:02d}-{day:02d}",
                    "Year": year,
                    "Month": month,
                    "Account_Code": account.split("-")[0],
                    "Account_Name": account.split("-")[1],
                    "Account_Type": account_type,
                    "Department": random.choice(DEPARTMENTS),
                    "Cost_Center": random.choice(COST_CENTERS),
                    "Debit_Amount": amount if is_debit else 0,
                    "Credit_Amount": 0 if is_debit else amount,
                    "Net_Amount": amount if is_debit else -amount,
                    "Description": f"{'Debit' if is_debit else 'Credit'} entry - {account.split('-')[1]}",
                    "Posted_By": random.choice(["System", "JSmith", "AJones", "MWilliams", "RBrown"]),
                    "Status": random.choice(["Posted", "Posted", "Posted", "Pending"]),
                })
                txn_id += 1
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/gl_transactions.csv", index=False)
    print(f"GL Transactions: {len(df)} rows")
    return df


# =====================================================
# 10. Date Dimension Table
# =====================================================
def generate_date_dimension():
    start = datetime(2022, 1, 1)
    end = datetime(2025, 12, 31)
    rows = []
    current = start
    while current <= end:
        fiscal_month = ((current.month - 1 + 3) % 12) + 1
        fiscal_quarter = (fiscal_month - 1) // 3 + 1
        fiscal_year = current.year if current.month >= 4 else current.year - 1
        rows.append({
            "Date": current.strftime("%Y-%m-%d"),
            "Year": current.year,
            "Month": current.month,
            "Day": current.day,
            "Month_Name": current.strftime("%B"),
            "Month_Short": current.strftime("%b"),
            "Day_Name": current.strftime("%A"),
            "Day_Of_Week": current.weekday() + 1,
            "Week_Number": current.isocalendar()[1],
            "Quarter": f"Q{(current.month - 1) // 3 + 1}",
            "Quarter_Number": (current.month - 1) // 3 + 1,
            "Half_Year": "H1" if current.month <= 6 else "H2",
            "Is_Weekend": current.weekday() >= 5,
            "Is_Month_End": (current + timedelta(days=1)).month != current.month,
            "Is_Quarter_End": (current + timedelta(days=1)).month != current.month and current.month in [3, 6, 9, 12],
            "Fiscal_Year": f"FY{fiscal_year}",
            "Fiscal_Quarter": f"FQ{fiscal_quarter}",
            "Fiscal_Month": fiscal_month,
            "Year_Month": current.strftime("%Y-%m"),
            "Sort_Order": int(current.strftime("%Y%m%d")),
        })
        current += timedelta(days=1)
    df = pd.DataFrame(rows)
    df.to_csv(f"{OUTPUT_DIR}/date_dimension.csv", index=False)
    print(f"Date Dimension: {len(df)} rows")
    return df


# =====================================================
# Run All Generators
# =====================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print("Generating Finance Power BI Datasets...")
    print("=" * 50)
    generate_revenue()
    generate_expenses()
    generate_profit_loss()
    generate_balance_sheet()
    generate_cash_flow()
    generate_kpi_metrics()
    generate_budget_vs_actual()
    generate_ar_aging()
    generate_gl_transactions()
    generate_date_dimension()
    print("=" * 50)
    print("All datasets generated successfully!")
