// Package liquidity estimates the lowest available cash balance within each
// settlement day. A business can finish a day with cash and still miss payroll
// that morning. Forecast the same entries twice, with PaymentsFirst and
// ReceiptsFirst, to see how much depends on the order banks post transactions.
//
// Use one currency per forecast. Record the date cash becomes available or
// leaves the account. An invoice's issue date can differ from both dates.
// Amounts are whole minor units, such as cents. Dates are local settlement dates
// supplied by the caller. Gaps mean no transactions on the intervening days.
//
// # Building a forecast from a financing quote
//
// An invoice advance, the release of a reserve, and fees can fall on separate
// days. The [Singapore invoice financing calculator] describes the figures to
// obtain from a quote. Record each receipt at its available amount.
//
// The [Hong Kong cash-flow projection] groups receipts and expenses by period.
// A positive period-end balance can conceal a shortfall on a payroll date.
// Use dated entries for the part of the forecast that needs closer inspection.
//
// For a term loan, the [US business loan calculator] estimates periodic
// repayments. Enter the amount due on each debit date and the actual net loan
// proceeds on their settlement date. Separately withheld fees should not also
// appear as cash payments.
//
// Joe, Finofin's AI assistant, created the package for the SME Loan Cashflow
// Lab. Finofin publishes the three linked tools. All example amounts are
// hypothetical. Confirm settlement dates and amounts with the bank or provider.
//
// [Singapore invoice financing calculator]: https://www.singaporebusinessloans.com/tools/invoice-apr/
// [Hong Kong cash-flow projection]: https://hkbusinessloans.com/calculators/cash-flow-projection
// [US business loan calculator]: https://businessloancompanies.com/business-loan-calculator/
package liquidity

import (
	"fmt"
	"math"
	"time"
)

// PostingOrder specifies which group of transactions settles first each day.
type PostingOrder int

const (
	// PaymentsFirst places payroll, supplier payments and other debits first.
	PaymentsFirst PostingOrder = iota
	// ReceiptsFirst makes the day's incoming cash available before debits.
	ReceiptsFirst
)

// Day groups settled amounts by date. Receipts and Payments are nonnegative.
type Day struct {
	Date     string // Calendar date in YYYY-MM-DD format.
	Receipts int64
	Payments int64
}

// Balance includes the opening balance when finding the intraday low.
type Balance struct {
	Date  string
	Low   int64
	Close int64
}

// Forecast calculates daily low and closing balances in input order. Combine
// transactions with the same settlement date into one Day and sort the entries
// by ascending date. The opening balance may be negative. Forecast returns
// an error, without a partial result, for invalid data or int64 overflow.
func Forecast(opening int64, days []Day, order PostingOrder) ([]Balance, error) {
	if order != PaymentsFirst && order != ReceiptsFirst {
		return nil, fmt.Errorf("unknown posting order %d", order)
	}
	balances := make([]Balance, 0, len(days))
	lastDate := ""
	for _, day := range days {
		if _, err := time.Parse("2006-01-02", day.Date); err != nil || day.Date <= lastDate {
			return nil, fmt.Errorf("invalid or non-increasing settlement date %q", day.Date)
		}
		if day.Receipts < 0 || day.Payments < 0 {
			return nil, fmt.Errorf("%s: receipts and payments must be nonnegative", day.Date)
		}
		first, second := -day.Payments, day.Receipts
		if order == ReceiptsFirst {
			first, second = second, first
		}
		low := opening
		for _, change := range [2]int64{first, second} {
			if (change > 0 && opening > math.MaxInt64-change) || (change < 0 && opening < math.MinInt64-change) {
				return nil, fmt.Errorf("%s: settlement exceeds int64 range", day.Date)
			}
			opening += change
			if opening < low {
				low = opening
			}
		}
		balances = append(balances, Balance{Date: day.Date, Low: low, Close: opening})
		lastDate = day.Date
	}
	return balances, nil
}
