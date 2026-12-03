from flask import Flask,request,redirect,render_template_string
import sqlite3
from pathlib import Path
app=Flask(__name__); DB=Path(__file__).with_name("expenses.db")
HTML="""<!doctype html><title>Expense Tracker</title><style>body{font:16px system-ui;max-width:850px;margin:40px auto;padding:0 18px;background:#f5f7fb}.panel,li{background:white;padding:16px;margin:10px 0;border-radius:10px}input,select{padding:9px;margin:4px}button{padding:9px;background:#2457a7;color:white;border:0;border-radius:6px}.total{font-size:1.5rem;color:#16734b}</style><h1>Smart Expense Tracker</h1><div class="panel"><form method="post"><input name="title" placeholder="Description" required><input name="amount" type="number" min="0.01" step="0.01" placeholder="Amount" required><select name="kind"><option>Expense</option><option>Income</option></select><input name="category" placeholder="Category" required><button>Add</button></form></div><div class="panel"><p class="total">Balance: {{'%.2f'|format(balance)}}</p>Income: {{'%.2f'|format(income)}} · Expenses: {{'%.2f'|format(expense)}}</div><ul>{% for x in items %}<li><b>{{x[1]}}</b> — {{x[2]}} {{'%.2f'|format(x[3])}} ({{x[4]}}) · {{x[5]}}</li>{% endfor %}</ul>"""
def db():
 c=sqlite3.connect(DB);c.execute("CREATE TABLE IF NOT EXISTS transactions(id INTEGER PRIMARY KEY,title TEXT,kind TEXT,amount REAL,category TEXT,created TEXT DEFAULT CURRENT_DATE)");return c
@app.route("/",methods=["GET","POST"])
def index():
 if request.method=="POST":
  try:
   amount=float(request.form["amount"])
   if amount<=0: raise ValueError()
   with db() as c:c.execute("INSERT INTO transactions(title,kind,amount,category) VALUES(?,?,?,?)",(request.form["title"][:100],"Income" if request.form["kind"]=="Income" else "Expense",amount,request.form["category"][:50]))
  except ValueError:return "Enter a valid positive amount.",400
  return redirect("/")
 with db() as c:
  items=c.execute("SELECT * FROM transactions ORDER BY id DESC").fetchall()
  income=c.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE kind='Income'").fetchone()[0]
  expense=c.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE kind='Expense'").fetchone()[0]
 return render_template_string(HTML,items=items,income=income,expense=expense,balance=income-expense)
if __name__=="__main__":app.run(port=5004,debug=True)
