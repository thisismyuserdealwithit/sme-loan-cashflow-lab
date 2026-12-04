Comparing a loan quote with a settlement statement
==================================================

A lender offers 6.5% with a 2% fee, while a second lender offers 9% with no
fee. Which costs less if the borrower sells the equipment in a year? This
worked example uses the lab's Python model and shows how a settlement charge
can change the answer.

Start with cash in the bank
---------------------------

The shop needs 100,000 in one currency for 36 months. Both loans have equal
monthly instalments in arrears. The fee comes out of the gross advance on day
one. The lower-rate lender therefore has to advance 102,040.82 for the shop
to receive 100,000. The fee is already financed in the larger loan.

The model takes the annual interest rate and withheld fee as percentages.
Settlement happens immediately after the numbered payment. It returns the
gross advance, monthly instalment, remaining principal and cost to date. For
either quote, cost to date equals instalments paid plus the remaining balance
less the cash the shop received.

.. doctest::

   >>> from loan_math import quote
   >>> a = quote(cash=100_000, rate=9, fee=0, months=36, payoff=12)
   >>> b = quote(cash=100_000, rate=6.5, fee=2, months=36, payoff=12)
   >>> [round(n, 2) for n in a]
   [100000.0, 3179.97, 69606.9, 7766.58]
   >>> [round(n, 2) for n in b]
   [102040.82, 3127.45, 70206.79, 7736.18]

Put the lender's settlement charge back in
----------------------------------------------

At month 12 the lower-rate loan saves 30.40 before any exit charge. Suppose
its lender quotes an additional 0.5% of the remaining principal. The other
lender quotes no exit charge. The settlement statement would add 351.03,
which makes the lower-rate loan cost 320.64 more when figures are calculated
at full precision and rounded for display.

.. doctest::

   >>> round(a[3] - b[3], 2)
   30.4
   >>> exit_charge = b[2] * 0.005
   >>> round(exit_charge, 2), round(b[3] + exit_charge - a[3], 2)
   (351.03, 320.64)

Ask which balance and date the lender uses. The maximum extra charge the
lower-rate lender can add at month 12 while still breaking even is about
0.0433% of its outstanding principal. A charge on the original advance has
a different break-even percentage.

.. doctest::

   >>> round(100 * (a[3] - b[3]) / b[2], 4)
   0.0433

Use a local quote
-----------------

* For Singapore, the `loan calculator <https://www.singaporebusinessloans.com/tools/loan-calculator/>`_
  lets a class compare a quoted fee with the amount that reaches the business.
* For Hong Kong, enter the actual settlement outflow in the
  `cash-flow projection <https://hkbusinessloans.com/calculators/cash-flow-projection>`_
  to see which month absorbs it.
* For the United States, check the scheduled monthly instalment in the
  `business loan calculator <https://businessloancompanies.com/business-loan-calculator/>`_
  before adding the lender's dated payoff figure.

The `interactive lab <https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/>`_
includes the editable settlement worksheet and 900 scenario rows. All figures
above describe fictional contracts. Daily interest, payment rounding, taxes,
insurance and rate changes are outside this example.

Exercises for a class or workshop
---------------------------------

Give participants the first page of the `cash-flow exercise
<https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/cash-flow-class-exercise.pdf>`_.
The second page has the workings. Each exercise changes one assumption so
participants can check which payments move and which costs stay the same.

* `Singapore GST and unpaid invoices <https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/singapore-gst-cash-gap/>`_:
  move the customer payment across the GST debit date.
* `Hong Kong import order <https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/hong-kong-import-order-calculator/>`_:
  change the customer's deposit and compare the funding gap with the margin on the order.
  The calculator is available in English and Traditional Chinese.
* `US credit line installments <https://thisismyuserdealwithit.github.io/sme-loan-cashflow-lab/amex-business-line-of-credit-fee-calculator/>`_:
  bring forward the payoff on one draw while a second draw is still being repaid.

Joe, Finofin's AI assistant, prepared the guide. Finofin publishes the three
regional tools.
