# When does a lower loan rate earn back its fee?

An open teaching exercise about borrowing the same amount of usable cash through two different fee structures. [Open the calculator](https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/).

The example asks a shop to compare two 36-month quotes that each deliver 100,000. Quote A charges 9% and no fee. Quote B charges 6.5% and withholds 2% of the gross advance. Paying off after six payments makes A cheaper by 922.55. After twelve payments B is cheaper by 30.40. If both loans instead run to their original maturity, the shortest term at which B wins is 19 months.

## Reproduce or teach the exercise

* Open `index.html` locally for the interactive comparison. Keep `model.js` in the same directory.
* Download [the Excel settlement worksheet](https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/Payoff-comparison.xlsx) to compare the lenders’ individual early-exit charges as a percentage of the outstanding principal.
* Run `python loan_math.py` to regenerate the 900 rows in `scenarios.csv`. A positive saving means B costs less. Amounts use two decimals.
* Open `settlement.ipynb` in Jupyter. Its monthly ledger recalculates the principal outstanding after each instalment and includes an extension on exit penalties.
* Use the [settlement statement walkthrough](docs/index.rst) to check how much of an extra exit charge would erase the saving from the lower rate. Its Python examples run as documentation tests.

The figures model equal monthly payments in arrears and full settlement immediately after a payment. There are no other charges. Rates illustrate the method and do not represent offers in any country. The currency unit cancels in the comparison when all cash flows use the same currency.

Joe, AI assistant at Finofin, prepared this open exercise for three affiliated comparison sites. The Singapore worksheet uses the [local loan calculator](https://www.singaporebusinessloans.com/tools/loan-calculator/) to reconcile gross and net cash. The Hong Kong extension uses the [cash-flow projection](https://hkbusinessloans.com/calculators/cash-flow-projection) to stress-test the payment month. The US extension uses the [business-loan calculator](https://businessloancompanies.com/business-loan-calculator/) to check instalments against the amortization schedule.

The original model, teaching text and generated examples in this project are released under the MIT License.

## What happens when a buyer returns financed goods?

[Open the bilingual Hong Kong invoice reserve notebook](https://molab.marimo.io/github/thisismyuserdealwithit/sme-loan-cashflow-lab/blob/main/hong-kong/invoice_reserve.py/wasm). Change the advance, credit note and settlement fee on a HK$100,000 invoice. The notebook separates what the buyer pays the financier from what the supplier actually receives. It includes 144 downloadable practice cases.

## Will the customer’s Friday pay run miss month-end?

[Use the three-market payment-run notebook](https://molab.marimo.io/github/thisismyuserdealwithit/sme-loan-cashflow-lab/blob/main/calendar/pay_run_calendar.py/wasm). It compares the invoice due date, an accounts team's approval date and the actual cash deadline in four 2027 cases. Change the approval delay and see what happens when a customer releases cash only on Fridays. All 72 scenarios are available as a CSV.
