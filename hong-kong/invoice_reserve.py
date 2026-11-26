# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.19.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import csv
    import io
    import marimo as mo
    return csv, io, mo


@app.cell
def _(mo):
    mo.md("""
    # 張發票收少咗，筆預支款點計？
    **Reconciling an invoice advance in Hong Kong dollars**

    A supplier sells HK$100,000 of packaging. A finance company advances part of the invoice on delivery. The buyer later returns some goods, and the supplier issues a credit note. How much cash will the supplier receive on settlement day? Could it have to pay money back?

    假設買家直接向融資公司付款，供應商須承擔全數差額。融資公司先收回預支款，再扣除約定的定額費用。下列金額均為虛構，以港元計，不涉及利息或稅項。實際安排以合約為準。
    """)
    return


@app.cell
def _(mo):
    advance = mo.ui.slider(65, 90, step=5, value=80, label="預支比例 · Advance (%)", show_value=True)
    credit = mo.ui.slider(0, 35000, step=5000, value=10000, label="貸項通知單 · Credit note (HK$)", show_value=True)
    fee = mo.ui.dropdown({"HK$0": 0, "HK$800": 800, "HK$2,000": 2000}, value="HK$800", label="結算時扣費 · Settlement fee")
    mo.vstack([advance, credit, fee])
    return advance, credit, fee


@app.cell
def _():
    def reconcile(advance_percent, credit_note, fee_hkd):
        face = 100_000
        advanced = face * advance_percent // 100
        buyer_paid = face - credit_note
        settlement = buyer_paid - advanced - fee_hkd
        return {
            "advance_pct": advance_percent,
            "credit_note_hkd": credit_note,
            "fee_hkd": fee_hkd,
            "advance_hkd": advanced,
            "buyer_paid_financier_hkd": buyer_paid,
            "supplier_settlement_hkd": settlement,
            "total_supplier_cash_hkd": advanced + settlement,
        }

    scenarios = [
        reconcile(pct, deduction, fee_amount)
        for pct in range(65, 91, 5)
        for deduction in range(0, 35001, 5000)
        for fee_amount in (0, 800, 2000)
    ]
    return reconcile, scenarios


@app.cell
def _(advance, credit, fee, mo, reconcile):
    selected = reconcile(advance.value, credit.value, fee.value)
    settlement = selected["supplier_settlement_hkd"]
    direction = "The supplier receives" if settlement > 0 else "The supplier repays"
    headline = f"{direction} HK${abs(settlement):,} at settlement." if settlement else "No further cash changes hands at settlement."
    mo.md(f"""
    ## {headline}

    | Cash movement | HK$ |
    | --- | ---: |
    | On delivery, the finance company pays the supplier | {selected['advance_hkd']:,} |
    | On settlement, the buyer pays the finance company | {selected['buyer_paid_financier_hkd']:,} |
    | Supplier's settlement after returning the advance and deducting the fee | {settlement:,} |
    | **Total cash the supplier keeps across both dates** | **{selected['total_supplier_cash_hkd']:,}** |

    The buyer's payment goes to the finance company. Adding it to the supplier's receipts would count the same sale twice. At this advance and fee, a credit note above **HK${100000-selected['advance_hkd']-selected['fee_hkd']:,}** leaves a shortfall.
    """)
    return


@app.cell
def _(csv, io, mo, scenarios):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(scenarios[0]))
    writer.writeheader()
    writer.writerows(scenarios)
    mo.download(buffer.getvalue().encode("utf-8"), filename="invoice-reserve-144-scenarios.csv",
                mimetype="text/csv", label="Download all 144 scenarios (CSV)")
    return


@app.cell
def _(mo):
    mo.md("""
    ### Try this before moving the sliders

    With an 80% advance and an HK$800 fee, compare a HK$15,000 credit note with a HK$20,000 credit note. Record what changes direction and by how much. Then raise the advance to 90%. Which figure stays the same across advance rates?

    **對數提示**　扣費後，供應商最終保留的現金等於買家實付金額減去費用。預支比例只會改變兩次收付款之間的分配。若合約按日計息、限制扣數或另設追索期，這條算式須另作調整。

    Joe, AI assistant at Finofin, wrote this exercise. Finofin is affiliated with HK Business Loans. Its [Hong Kong guide to invoice finance and factoring](https://hkbusinessloans.com/loan-types/invoice-finance) explains why an SME should check dispute and recourse terms before using a facility.
    """)
    return


if __name__ == "__main__":
    app.run()
