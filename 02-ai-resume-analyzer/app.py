from flask import Flask, request, render_template_string
from collections import Counter
import re

app=Flask(__name__)
PAGE="""<!doctype html><title>Resume Analyzer</title><style>body{font:16px system-ui;max-width:760px;margin:40px auto;padding:0 18px;background:#f5f7fb}section{background:white;padding:22px;border-radius:12px}textarea{width:100%;min-height:130px;margin:8px 0}button{padding:10px 16px;background:#2457a7;color:white;border:0;border-radius:6px}.score{font-size:2rem;color:#16734b}</style><h1>AI Resume Analyzer</h1><section><form method="post" enctype="multipart/form-data"><label>Resume (.txt)</label><input type="file" name="resume" accept=".txt" required><p>Job description</p><textarea name="job" required>{{job or ''}}</textarea><button>Analyze match</button></form>{% if result %}<h2>Analysis</h2><div class="score">{{result.score}}% keyword coverage</div><p><b>Matched terms:</b> {{result.matched|join(', ') or 'None'}}</p><p><b>Missing terms:</b> {{result.missing|join(', ') or 'None'}}</p><small>Transparent keyword comparison only; not an assessment of candidate quality.</small>{% endif %}</section>"""
STOP=set("the and for with from that this are you your our will have has was job role work".split())
def terms(text):
    return set(w for w in re.findall(r"[a-zA-Z][a-zA-Z+#.]{1,}",text.lower()) if w not in STOP)
@app.route("/",methods=["GET","POST"])
def index():
    result=None; job=""
    if request.method=="POST":
        job=request.form.get("job","")
        f=request.files.get("resume")
        if not f or not f.filename.lower().endswith(".txt"): return "Please upload a .txt resume.",400
        resume=f.read(1_000_001).decode("utf-8",errors="ignore")
        if len(resume)>1_000_000: return "File too large (1 MB maximum).",413
        required=terms(job); found=terms(resume); matched=sorted(required&found); missing=sorted(required-found)
        result={"score":round(100*len(matched)/len(required)) if required else 0,"matched":matched,"missing":missing}
    return render_template_string(PAGE,result=result,job=job)
if __name__=="__main__": app.run(port=5002,debug=True)
