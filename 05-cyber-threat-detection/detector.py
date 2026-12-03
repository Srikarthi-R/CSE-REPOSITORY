import csv,sys
from pathlib import Path
def classify(row):
 alerts=[]; severity=0
 try: fails=int(row.get("failed_attempts",0) or 0)
 except ValueError:fails=0
 try: sent=int(row.get("bytes_sent",0) or 0)
 except ValueError:sent=0
 event=(row.get("event") or "").lower()
 if fails>=5: alerts.append(f"Repeated failed logins ({fails})");severity+=2
 if "port scan" in event or "scan" in event:alerts.append("Possible port scanning activity");severity+=3
 if sent>=10_000_000:alerts.append(f"Unusually high outbound transfer ({sent:,} bytes)");severity+=2
 if "malware" in event or "command injection" in event:alerts.append("Known high-risk event keyword");severity+=4
 return ("HIGH" if severity>=4 else "MEDIUM" if severity>=2 else "LOW"),alerts
def main(path):
 with Path(path).open(newline="",encoding="utf-8") as f:
  rows=list(csv.DictReader(f))
 print(f"Analyzed {len(rows)} events")
 for row in rows:
  level,alerts=classify(row)
  if alerts:print(f"[{level}] {row.get('timestamp','')} {row.get('source_ip','unknown')} — "+"; ".join(alerts))
if __name__=="__main__":
 if len(sys.argv)!=2:raise SystemExit("Usage: python detector.py sample_events.csv")
 main(sys.argv[1])
