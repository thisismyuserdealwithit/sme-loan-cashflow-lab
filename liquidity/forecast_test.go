package liquidity_test

import (
	"fmt"
	"math"
	"testing"

	"github.com/thisismyuserdealwithit/sme-loan-cashflow-lab/liquidity"
)

// Payroll and an invoice receipt settle on Tuesday. The closing balance is
// positive either way. The bank's posting order determines whether the firm
// needs 500 currency units beforehand. All stored values are in cents.
func ExampleForecast() {
	days := []liquidity.Day{
		{Date: "2027-01-04", Payments: 70000},
		{Date: "2027-01-05", Receipts: 150000, Payments: 80000},
	}
	for _, order := range []liquidity.PostingOrder{liquidity.PaymentsFirst, liquidity.ReceiptsFirst} {
		balances, err := liquidity.Forecast(100000, days, order)
		if err != nil {
			panic(err)
		}
		tuesday := balances[1]
		fmt.Printf("Tuesday low: %d cents; close: %d cents\n", tuesday.Low, tuesday.Close)
	}
	// Output:
	// Tuesday low: -50000 cents; close: 100000 cents
	// Tuesday low: 30000 cents; close: 100000 cents
}

func TestInvalidInputs(t *testing.T) {
	for _, tt := range []struct {
		name    string
		opening int64
		days    []liquidity.Day
		order   liquidity.PostingOrder
	}{
		{"unknown order", 0, nil, 3},
		{"invalid date", 0, []liquidity.Day{{Date: "2027-02-29"}}, 0},
		{"unordered dates", 0, []liquidity.Day{{Date: "2027-01-02"}, {Date: "2027-01-01"}}, 0},
		{"duplicate date", 0, []liquidity.Day{{Date: "2027-01-02"}, {Date: "2027-01-02"}}, 0},
		{"negative receipt", 0, []liquidity.Day{{Date: "2027-01-02", Receipts: -1}}, 0},
		{"negative payment", 0, []liquidity.Day{{Date: "2027-01-02", Payments: -1}}, 0},
		{"positive intermediate overflow", math.MaxInt64, []liquidity.Day{{Date: "2027-01-02", Receipts: 1, Payments: 1}}, liquidity.ReceiptsFirst},
		{"negative intermediate overflow", math.MinInt64, []liquidity.Day{{Date: "2027-01-02", Receipts: 1, Payments: 1}}, liquidity.PaymentsFirst},
	} {
		t.Run(tt.name, func(t *testing.T) {
			got, err := liquidity.Forecast(tt.opening, tt.days, tt.order)
			if err == nil || got != nil {
				t.Fatalf("Forecast = %v, %v; want nil and error", got, err)
			}
		})
	}
}

func TestStartingOverdraftAndReceiptOnly(t *testing.T) {
	days := []liquidity.Day{{Date: "2028-02-29", Receipts: 75}}
	got, err := liquidity.Forecast(-50, days, liquidity.ReceiptsFirst)
	if err != nil || len(got) != 1 || got[0].Low != -50 || got[0].Close != 25 {
		t.Fatalf("Forecast = %v, %v", got, err)
	}
	empty, err := liquidity.Forecast(35, nil, liquidity.ReceiptsFirst)
	if len(empty) != 0 || err != nil {
		t.Fatalf("empty Forecast = %v, %v", empty, err)
	}
}
