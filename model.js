const model = document.getElementById("model");
const termInput = document.getElementById("term");
const monthInput = document.getElementById("month");
const display = new Intl.NumberFormat("en", {minimumFractionDigits: 2, maximumFractionDigits: 2});
function factor(annualRate, term) {
  const rate = annualRate / 1200;
  return rate === 0 ? 1 / term : rate / -Math.expm1(-term * Math.log1p(rate));
}
function quote(cash, rate, fee, term, month) {
  const gross = cash / (1 - fee / 100);
  const payment = gross * factor(rate, term);
  const balance = month === term ? 0 : payment / factor(rate, term - month);
  return [gross, payment, balance, month * payment + balance - cash];
}
function update() {
  monthInput.max = termInput.value || 360;
  if (!model.checkValidity()) {
    document.getElementById("result").textContent = "Check the inputs. The payoff month must fall within the loan term.";
    document.getElementById("values").replaceChildren();
    return;
  }
  const [cash, term, month, a, b, fee] = Array.from(model.querySelectorAll("input"), element => element.valueAsNumber);
  const left = quote(cash, a, 0, term, month);
  const right = quote(cash, b, fee, term, month);
  const difference = left[3] - right[3];
  let first = null;
  for (let m = 1; m <= term; m++) {
    if (quote(cash, a, 0, term, m)[3] - quote(cash, b, fee, term, m)[3] >= 0.005) { first = m; break; }
  }
  const description = Math.abs(difference) < 0.005 ? "both quotes cost the same to the nearest cent." :
    "Quote " + (difference > 0 ? "B" : "A") + " costs " + display.format(Math.abs(difference)) + " less.";
  document.getElementById("result").textContent = "At month " + month + ", " + description +
    (first ? " Quote B first costs less in month " + first + "." : " Quote B never costs less to the nearest cent during this term.");
  const rows = ["Face amount borrowed", "Monthly payment", "Balance after this payment", "Cost through payoff"].map((label, i) => {
    const row = document.createElement("tr");
    const title = document.createElement("th");
    title.scope = "row"; title.textContent = label; row.append(title);
    for (const amount of [left[i], right[i]]) {
      const cell = document.createElement("td"); cell.textContent = display.format(amount); row.append(cell);
    }
    return row;
  });
  document.getElementById("values").replaceChildren(...rows);
}
model.addEventListener("input", update);
model.addEventListener("submit", event => event.preventDefault());
update();
