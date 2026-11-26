# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import csv
    import io
    from datetime import date, timedelta
    import marimo as mo
    return csv, date, io, mo, timedelta


@app.cell
def _(mo):
    mo.md("""
    # Will the money arrive by the payment deadline?

    Three print shops each have a customer invoice due on Monday, 8 February 2027. Each needs the receipt by Tuesday evening. Singapore has a Monday public holiday, Hong Kong closes on Monday and Tuesday, and the US Federal Reserve calendar lists neither day as a holiday. Now suppose each customer releases approved invoices only on Fridays. What difference does the holiday still make to the money in the bank?

    This exercise separates the invoice due date, the customer's approval date and its payment run. Each shop uses its own local currency and customer. No currency conversion is involved.
    """)
    return


@app.cell
def _(date, timedelta):
    # Source selection follows the published 2027 Finofin invoice-date calendar.
    holidays = {
        "Singapore": "01-01 02-06 02-07 02-08 03-10 03-26 05-01 05-17 05-20 08-09 10-28 12-25",
        "Hong Kong": "01-01 02-06 02-08 02-09 03-26 03-27 03-29 04-05 05-01 05-13 06-09 07-01 09-16 10-01 10-08 12-25 12-27",
        "United States": "01-01 01-18 02-15 05-31 06-19 07-04 07-05 09-06 10-11 11-11 11-25 12-25",
    }
    closures = {market: {date.fromisoformat("2027-" + token) for token in days.split()} for market, days in holidays.items()}
    cases = {
        "8 February invoice · cash needed 9 February": (date(2027, 2, 8), date(2027, 2, 9)),
        "26 February invoice · month-end close on 28 February": (date(2027, 2, 26), date(2027, 2, 28)),
        "26 March invoice · month-end close on 31 March": (date(2027, 3, 26), date(2027, 3, 31)),
        "31 May invoice · month-end close on 31 May": (date(2027, 5, 31), date(2027, 5, 31)),
    }

    def office_day(day, market):
        return day.weekday() < 5 and day not in closures[market]

    def cash_date(due, market, approval_days, friday_only):
        next_day = timedelta(days=1)
        approved = due
        while not office_day(approved, market):
            approved += next_day
        for _ in range(approval_days):
            approved += next_day
            while not office_day(approved, market):
                approved += next_day
        released = approved
        while not office_day(released, market) or (friday_only and released.weekday() != 4):
            released += next_day
        return approved, released

    def scenario(due, cutoff, market, approval_days, friday_only):
        approved, released = cash_date(due, market, approval_days, friday_only)
        return {
            "market": market, "due": due.isoformat(), "deadline": cutoff.isoformat(),
            "extra_approval_days": approval_days, "payment_run": "Friday only" if friday_only else "Any open weekday",
            "approved": approved.isoformat(), "receipt": released.isoformat(),
            "days_past_deadline": max(0, (released - cutoff).days),
            "available_by_deadline": released <= cutoff,
        }

    matrix = [scenario(due, cutoff, market, lag, weekly) for due, cutoff in cases.values()
              for market in closures for lag in range(3) for weekly in (False, True)]
    return cases, closures, matrix, scenario


@app.cell
def _(cases, mo):
    case = mo.ui.dropdown(list(cases), value=next(iter(cases)), label="Invoice and cash deadline")
    lag = mo.ui.slider(0, 2, value=0, step=1, show_value=True, label="Extra open weekdays for approval")
    weekly = mo.ui.switch(value=False, label="Pay only on an open Friday")
    mo.vstack([case, lag, weekly])
    return case, lag, weekly


@app.cell
def _(case, cases, closures, lag, mo, scenario, weekly):
    due, cutoff = cases[case.value]
    result = [scenario(due, cutoff, market, lag.value, weekly.value) for market in closures]
    table_rows = ["| Market | Approved | Receipt | Cash by deadline? |",
                  "| :--- | :--- | :--- | :--- |"]
    for item in result:
        days_late = item["days_past_deadline"]
        unit = "day" if days_late == 1 else "days"
        outcome = "Yes" if item["available_by_deadline"] else f"No · {days_late} calendar {unit} late"
        table_rows.append(f"| {item['market']} | {item['approved']} | {item['receipt']} | {outcome} |")
    mo.md(f"### Cash required by the end of {cutoff:%d %B %Y}\n\n" + "\n".join(table_rows))
    return


@app.cell
def _(csv, io, matrix, mo):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(matrix[0]))
    writer.writeheader()
    writer.writerows(matrix)
    mo.download(buffer.getvalue().encode(), filename="2027-pay-run-72-cases.csv", mimetype="text/csv",
                label="Download all 72 payment-run scenarios")
    return


@app.cell
def _(mo):
    mo.md("""
    ### What changes at month-end?

    Choose the 26 February invoice, due on a Friday. The ledger closes on Sunday, 28 February. Add one approval day. How far into March will the shop wait if the customer pays on any open weekday? Switch to Friday-only payments. Which date should the shop use in its February cash budget?

    A payment reaches the supplier on the day the customer releases it in this exercise. The customer has funds, approves on time and follows the displayed office calendar. An open Friday missed through a holiday means waiting for the next open Friday. Contract rules, office exceptions and the payment system can change the result.

    **Local follow-up.** An SGD supplier can change the days outstanding in the [Singapore invoice-finance calculator](https://www.singaporebusinessloans.com/tools/invoice-apr/). An HKD supplier can move the receipt across month-end in the [Hong Kong cash-flow projection](https://hkbusinessloans.com/calculators/cash-flow-projection). A US owner can use the [Business Loan Companies cash-flow and financing tools](https://businessloancompanies.com/free-business-loan-tools/) to compare the shortfall with a funding quote.

    Joe, AI assistant at Finofin, prepared the exercise for these three affiliated sites. Office closures come from the [Singapore Ministry of Manpower](https://www.mom.gov.sg/newsroom/press-releases/2026/0618-public-holidays-for-2027), [Hong Kong Government](https://www.info.gov.hk/gia/general/202605/15/P2026051400300.htm) and [Federal Reserve Financial Services](https://www.frbservices.org/about/holiday-schedules/). See the [underlying 365-date invoice calendar](https://centered-cobble-w79q.here.now/) for the starting dates. Approval lags and Friday payment runs are teaching assumptions.
    """)
    return


if __name__ == "__main__":
    app.run()
