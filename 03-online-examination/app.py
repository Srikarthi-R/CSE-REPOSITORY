from flask import Flask, request, jsonify
import sqlite3
from pathlib import Path
app=Flask(__name__); DB=Path(__file__).with_name("exam.db")
QUESTIONS=[("Which data structure uses FIFO?","Stack|Queue|Tree|Graph",1),("Which protocol secures web traffic?","FTP|HTTP|HTTPS|SMTP",2),("What is the time complexity of binary search?","O(n)|O(log n)|O(n²)|O(1)",1),("Which language runs natively in browsers?","Python|C|JavaScript|SQL",2)]
def connect():
 c=sqlite3.connect(DB); c.execute("CREATE TABLE IF NOT EXISTS results(id INTEGER PRIMARY KEY,candidate TEXT,score INTEGER,total INTEGER,submitted_at TEXT DEFAULT CURRENT_TIMESTAMP)"); return c
@app.get("/api/questions")
def questions():
 return jsonify([{"id":i+1,"question":q,"options":opts.split("|")} for i,(q,opts,a) in enumerate(QUESTIONS)])
@app.post("/api/submit")
def submit():
 data=request.get_json(silent=True) or {}; name=str(data.get("candidate","")).strip()[:100]; answers=data.get("answers",{})
 if not name or not isinstance(answers,dict): return jsonify(error="candidate and answers object are required"),400
 score=0
 for i,(_,_,correct) in enumerate(QUESTIONS,1):
  try: score += int(answers.get(str(i),-1))==correct
  except (ValueError,TypeError): pass
 with connect() as c: cur=c.execute("INSERT INTO results(candidate,score,total) VALUES(?,?,?)",(name,score,len(QUESTIONS))); rid=cur.lastrowid
 return jsonify(result_id=rid,candidate=name,score=score,total=len(QUESTIONS),percentage=round(score/len(QUESTIONS)*100)),201
@app.get("/api/results")
def results():
 with connect() as c: rows=c.execute("SELECT id,candidate,score,total,submitted_at FROM results ORDER BY id DESC").fetchall()
 return jsonify([dict(zip(("id","candidate","score","total","submitted_at"),r)) for r in rows])
if __name__=="__main__": app.run(port=5003,debug=True)
