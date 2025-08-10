from flask import Flask

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
  <title>Basit Harcama Takip</title>
</head>
<body>
  <h1>Harcamalar</h1>

  <form id="form">
    Tarih: <input type="date" id="date"><br><br>
    Miktar: <input type="number" id="amount" step="0.01"><br><br>
    Kategori: 
    <select id="category">
      <option>Yemek</option>
      <option>Ulaşım</option>
      <option>Kira</option>
      <option>Fatura</option>
      <option>Eğlence</option>
      <option>Diğer</option>
    </select><br><br>
    Açıklama: <input type="text" id="desc"><br><br>
    <button type="button" onclick="addExpense()">Ekle</button>
  </form>

  <h2>Geçmiş Harcamalar</h2>
  <table border="1" id="table">
    <tr>
      <th>Tarih</th><th>Miktar</th><th>Kategori</th><th>Açıklama</th>
    </tr>
  </table>

<script>
  function getExpenses() {
    let exp = localStorage.getItem('expenses');
    if (!exp) return [];
    return JSON.parse(exp);
  }

  function saveExpenses(expenses) {
    localStorage.setItem('expenses', JSON.stringify(expenses));
  }

  function addExpense() {
    let date = document.getElementById('date').value;
    let amount = parseFloat(document.getElementById('amount').value);
    let category = document.getElementById('category').value;
    let desc = document.getElementById('desc').value;

    if (!date || isNaN(amount)) {
      alert('Tarih ve miktar giriniz!');
      return;
    }

    let expenses = getExpenses();
    expenses.push({date, amount, category, desc});
    saveExpenses(expenses);

    loadExpenses();

    document.getElementById('form').reset();
  }

  function loadExpenses() {
    let expenses = getExpenses();
    let table = document.getElementById('table');
    table.innerHTML = "<tr><th>Tarih</th><th>Miktar</th><th>Kategori</th><th>Açıklama</th></tr>";

    for (let e of expenses) {
      let row = table.insertRow();
      row.insertCell(0).innerText = e.date;
      row.insertCell(1).innerText = e.amount.toFixed(2);
      row.insertCell(2).innerText = e.category;
      row.insertCell(3).innerText = e.desc;
    }
  }

  loadExpenses();
</script>

</body>
</html>
"""

@app.route("/")
def index():
    return html

if __name__ == "__main__":
    app.run(debug=True)