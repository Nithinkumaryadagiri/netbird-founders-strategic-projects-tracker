"""Founders strategic projects tracker. Standard library only."""
from datetime import date

def parse_date(v):
    if isinstance(v,date): return v
    y,m,d=str(v).split("-"); return date(int(y),int(m),int(d))

def health_score(p,today):
    """0 to 100 health from progress, overdue milestones, risk and stale decisions."""
    today=parse_date(today); score=100
    total=max(len(p.get("milestones",[])),1)
    done=sum(1 for m in p.get("milestones",[]) if m["done"])
    overdue=sum(1 for m in p.get("milestones",[]) if not m["done"] and parse_date(m["due"])<today)
    score-=round(30*(1-done/total)); score-=min(30,overdue*12)
    score-={"low":0,"medium":8,"high":18}.get(p.get("risk","low"),8)
    if p.get("decision_needed_since"):
        age=(today-parse_date(p["decision_needed_since"])).days
        score-=min(20,max(0,age-3)*2)
    if p.get("blocked"): score-=15
    return max(0,min(100,score))

def status_label(score):
    return "on track" if score>=75 else "watch" if score>=50 else "at risk"

def escalations(projects,today):
    today=parse_date(today); out=[]
    for p in projects:
        s=health_score(p,today)
        if p.get("blocked") or s<50 or p.get("decision_needed_since"):
            age=(today-parse_date(p["decision_needed_since"])).days if p.get("decision_needed_since") else 0
            out.append({"project":p["name"],"owner":p["owner"],"health":s,"status":status_label(s),
                        "impact":p.get("impact",1),"decision_age_days":age,"blocked":bool(p.get("blocked"))})
    return sorted(out,key=lambda x:(-x["impact"],x["health"],-x["decision_age_days"]))

def portfolio_summary(projects,today):
    rows={}
    for p in projects:
        r=rows.setdefault(p["team"],{"projects":0,"at_risk":0,"blocked":0,"health_total":0})
        s=health_score(p,today); r["projects"]+=1; r["health_total"]+=s
        r["at_risk"]+= 1 if s<50 else 0; r["blocked"]+= 1 if p.get("blocked") else 0
    for r in rows.values(): r["average_health"]=round(r.pop("health_total")/r["projects"],1)
    return rows

def demo_projects():
    return [
      {"name":"Berlin hiring plan","team":"People","owner":"Ops Lead","risk":"medium","impact":5,"blocked":False,
       "decision_needed_since":"2027-01-20","milestones":[{"due":"2027-01-15","done":True},{"due":"2027-01-28","done":False}]},
      {"name":"Self hosted onboarding revamp","team":"Product","owner":"PM","risk":"high","impact":4,"blocked":True,
       "decision_needed_since":"2027-01-10","milestones":[{"due":"2027-01-12","done":False},{"due":"2027-02-01","done":False}]},
      {"name":"Community growth sprint","team":"Growth","owner":"Growth Lead","risk":"low","impact":3,"blocked":False,
       "decision_needed_since":"","milestones":[{"due":"2027-01-20","done":True},{"due":"2027-01-25","done":True}]},
    ]

def main():
    projects=demo_projects(); today="2027-01-26"
    print("Founders strategic projects tracker, review date",today)
    for p in projects:
        s=health_score(p,today); print(p["name"],"health",s,status_label(s),"owner",p["owner"])
    print("Escalations:",escalations(projects,today))
    print("Portfolio by team:",portfolio_summary(projects,today))

if __name__=="__main__": main()
