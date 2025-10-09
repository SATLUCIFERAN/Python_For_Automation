
from __future__ import annotations
from pathlib import Path
from datetime import datetime
import sys, argparse
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RULES={"STARBUCKS":"Coffee","BEAN":"Coffee","UBER":"Transport","GRAB":"Transport","TESCO":"Groceries","WALMART":"Groceries",
       "AMAZON":"Shopping","LAZADA":"Shopping","SHOPEE":"Shopping","NETFLIX":"Subscriptions","SPOTIFY":"Subscriptions",
       "RENT":"Housing","MORTGAGE":"Housing","ELECTRIC":"Utilities","WATER":"Utilities","PHONE":"Utilities"}
BUDGET={"Groceries":8000,"Transport":4000,"Dining Out":6000,"Coffee":1200,"Shopping":5000,"Subscriptions":1000,
        "Utilities":3000,"Housing":20000,"Healthcare":2000,"Misc":2000}
ALIASES={"date":{"date","posting date","transaction date","book date","posted"},
         "description":{"description","details","memo","narrative","merchant"},
         "amount":{"amount","value","transaction amount","debit","credit"},
         "account":{"account","card","source","account name"}}

# ---------- tiny IO & prep ----------
def expand(paths:list[str]) -> list[Path]:
    out=[]
    for x in paths:
        p=Path(x)
        out += list(p.glob("*.csv")) if p.is_dir() else ([p] if p.exists() and p.suffix.lower()==".csv" else [])
    if not out: sys.exit("No CSV inputs found.")
    return out

def wizard():
    src=input("CSV file or folder (Enter=.): ").strip() or "."
    files=expand([src])
    freq={"1":"M","2":"Q","3":"Y"}.get((input("Period [1]M [2]Q [3]Y (Enter=1): ").strip() or "1"),"M")
    out =input("Output folder (Enter=reports): ").strip() or "reports"
    ok  =(input(f"\nSource: {src}\nFiles: {len(files)}\nPeriod: {freq}\nOutput: {out}\nProceed? [Y/n]: ").strip() or "Y")
    if not ok.lower().startswith("y"): sys.exit("Cancelled.")
    return files,out,freq

def args():
    ap=argparse.ArgumentParser(description="Automated Budget → Excel")
    ap.add_argument("--in", dest="inputs", nargs="*", help="CSV files or folders")
    ap.add_argument("--freq", default="M", choices=["M","Q","Y"])
    ap.add_argument("--out", default="reports")
    ap.add_argument("--wizard", action="store_true")
    a=ap.parse_args()
    return (wizard() if (a.wizard or not a.inputs) else (expand(a.inputs), a.out, a.freq))

# ---------- ingest / normalize / categorize ----------
def ingest(paths:list[Path]) -> pd.DataFrame:
    frames=[]
    for p in paths:
        df=pd.read_csv(p)
        low={c.lower():c for c in df.columns}; m={}
        for std,alts in ALIASES.items():
            for a in alts:
                if a in low: m[low[a]]=std; break
        need={"date","description","amount"}-set(m.values())
        if need: sys.exit(f"Missing columns {need} in {p.name}")
        df=df.rename(columns=m)
        if "account" not in df: df["account"]=p.stem
        df["date"]=pd.to_datetime(df["date"],errors="coerce"); df=df[df["date"].notna()]
        df["description"]=df["description"].astype(str).str.upper().str.strip()
        df["amount"]=pd.to_numeric(df["amount"],errors="coerce"); df=df[df["amount"].notna()]
        frames.append(df[["date","description","amount","account"]])
    out=pd.concat(frames,ignore_index=True).sort_values(["date","account","amount"])
    out["date"]=out["date"].dt.normalize()
    return out

def categorize(df:pd.DataFrame)->pd.DataFrame:
    def label(s:str):
        for k,c in RULES.items():
            if k in s: return c
        if any(x in s for x in ("CAFE","COFFEE","TEA")): return "Coffee"
        if any(x in s for x in ("FOOD","DINING","RESTAURANT")): return "Dining Out"
        return "Misc"
    g=df.copy(); g["category"]=g["description"].apply(label); return g

def envelopes()->pd.DataFrame:
    return pd.DataFrame([{"category":k,"budget":float(v)} for k,v in BUDGET.items()])

# ---------- metrics ----------
def metrics(dfp:pd.DataFrame, env:pd.DataFrame, start, end)->pd.DataFrame:
    s=pd.to_datetime(start); e=pd.to_datetime(end)
    period=max(1,(e-s).days+1); days=max(1,min((pd.Timestamp.today().normalize()-s).days+1, period))
    t=dfp.copy(); t["expense"]=t["amount"].where(t["amount"]<0,0).abs()
    spent=t.groupby("category",dropna=False)["expense"].sum().rename("spent")
    m=env.merge(spent,left_on="category",right_index=True,how="left").fillna({"spent":0})
    m["remaining"]=m["budget"]-m["spent"]; m["avg_daily"]=m["spent"]/days; m["projected"]=m["avg_daily"]*period
    m["status"]=m.apply(lambda r:"OK" if r.projected<=0.9*r.budget else ("TIGHT" if r.projected<=1.05*r.budget else "OVER"),axis=1)
    return m.round(2)

# ---------- charts ----------
def charts(m:pd.DataFrame, dfp:pd.DataFrame, env:pd.DataFrame, start, end, outdir:Path):
    outdir.mkdir(parents=True,exist_ok=True)
    # bar
    f=plt.figure(); plt.bar(m["category"],m["spent"]); plt.xticks(rotation=30,ha="right")
    plt.title("Spend by Category"); plt.ylabel("Amount"); f.tight_layout()
    p_bar=outdir/"bar.png"; f.savefig(p_bar,dpi=150); plt.close(f)
    # pie (collapse small -> Other)
    tot=float(m["spent"].sum())
    if tot>0:
        x=m.copy(); x["pct"]=x["spent"]/tot
        big=x[x["pct"]>=0.03][["category","spent"]]; small=x[x["pct"]<0.03]["spent"].sum()
        m2=big if small==0 else pd.concat([big,pd.DataFrame([{"category":"Other","spent":small}])],ignore_index=True)
        vals,labs=m2["spent"].values, m2["category"].values
    else:
        vals,labs=[],[]
    f=plt.figure()
    if len(vals)==0:
        plt.text(0.5,0.5,"No spend",ha="center",va="center"); plt.axis("off")
    else:
        wedges,_,_=plt.pie(vals,startangle=90,pctdistance=0.72,
                           autopct=lambda p:f"{p:.0f}%" if p>=4 else "",
                           wedgeprops=dict(linewidth=0.5,edgecolor="#fff"))
        plt.legend(wedges,labs,loc="center left",bbox_to_anchor=(1,0.5),frameon=False)
    plt.title("Category Share"); f.tight_layout()
    p_pie=outdir/"pie.png"; f.savefig(p_pie,dpi=150); plt.close(f)
    # line
    s=pd.to_datetime(start); e=pd.to_datetime(end); days=pd.date_range(s,e,freq="D")
    d=dfp.copy(); d["date"]=pd.to_datetime(d["date"]).dt.date
    cum=(d[d["amount"]<0].groupby("date")["amount"].sum().reindex(days.date,fill_value=0).cumsum().abs())
    plan=pd.Series(env["budget"].sum()/len(days), index=days.date).cumsum()
    f=plt.figure(); plt.plot(cum.index,cum.values,label="Cumulative Spend"); plt.plot(plan.index,plan.values,label="Planned Pace")
    plt.xticks(rotation=30,ha="right"); plt.legend(); plt.title("Cumulative Spend vs Plan"); plt.ylabel("Amount"); f.tight_layout()
    p_line=outdir/"line.png"; f.savefig(p_line,dpi=150); plt.close(f)
    return p_bar,p_pie,p_line

# ---------- Excel ----------
def to_excel(outdir:Path, label:str, tx:pd.DataFrame, summ:pd.DataFrame, code:str, charts_paths:tuple[Path,Path,Path]):
    xlsx=outdir/f"budget_{code}.xlsx"
    with pd.ExcelWriter(xlsx, engine="xlsxwriter") as xw:
        tx.to_excel(xw, index=False, sheet_name="Transactions")
        summ.to_excel(xw, index=False, sheet_name="Summary")
        ws=xw.book.add_worksheet("Dashboard")
        ws.write(0,0,f"Automated Budget — {label} [{code}]")
        ws.write(2,0,"Tip: Freeze OVER; trim TIGHT by 10–15%.")
        ws.insert_image(4,0, str(charts_paths[0]), {"x_scale":0.9,"y_scale":0.9})
        ws.insert_image(4,9, str(charts_paths[1]), {"x_scale":0.9,"y_scale":0.9})
        ws.insert_image(25,0,str(charts_paths[2]), {"x_scale":0.9,"y_scale":0.9})
    return xlsx

# ---------- tiny run ----------
def run():
    files,out,freq = args()  # ← wizard or CLI in one liner
    df=categorize(ingest(files)); env=envelopes()
    per=pd.to_datetime(df["date"]).dt.to_period(freq); tags=sorted(per.unique())
    root=Path(out); outputs=[]
    for tag in tags:
        sub=df.loc[per==tag]
        s,e=tag.start_time.normalize(),tag.end_time.normalize()
        label=s.strftime("%Y-%m-%d") if freq=="M" else (f"{s.year}-Q{tag.quarter}" if freq=="Q" else f"{s.year}")
        summ=metrics(sub,env,s,e); code=freq
        outdir=root/f"{code}_{str(tag)}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"; outdir.mkdir(parents=True,exist_ok=True)
        charts_paths=charts(summ, sub, env, s, e, outdir/"charts")
        sub.to_csv(outdir/"transactions_categorized.csv", index=False, encoding="utf-8")
        summ.to_csv(outdir/"summary.csv", index=False, encoding="utf-8")
        outputs.append(to_excel(outdir,label,sub,summ,code,charts_paths))
    print("Reports ->"); [print(" ",p) for p in outputs]

if __name__=="__main__":
    run()
