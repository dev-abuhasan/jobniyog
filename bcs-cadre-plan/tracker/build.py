"""data.json থেকে progress.xlsx বানায়। লাগে: pip install xlsxwriter
revision.done: যে রিভিশনগুলো হয়েছে তার তারিখ; আবার শুরু হলে learned বদলান
results: {"বাংলা": [সঠিক, ভুল]}; time: date, subject, topic, start "05:45", end "06:40", done, confidence, note"""
import json, os, datetime as dt
import xlsxwriter
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, "data.json")))
# বিষয়: (নতুন নম্বর, পুরোনো নম্বর, নিরাপদ, স্বপ্ন)
S = {"বাংলা": (30,35,22,26), "ইংরেজি": (30,35,16,22), "বাংলাদেশ": (25,30,17,21), "আন্তর্জাতিক": (25,20,15,21),
     "গণিত": (20,15,10,14), "মানসিক দক্ষতা": (15,15,10,12), "নৈতিকতা": (15,10,11,13), "আইসিটি": (15,15,12,14),
     "বিজ্ঞান": (15,15,9,10), "ভূগোল": (10,10,6,7)}
wb = xlsxwriter.Workbook(os.path.join(H, "progress.xlsx"))
def F(**k): return wb.add_format({"font_name": "Arial", "font_size": 11, "valign": "vcenter", **k})
t, hd, tx, nu, pc, da, tm, no, tot, totp = (F(bold=True, font_size=16), F(bold=True, bg_color="#1F4E5F", font_color="white", text_wrap=True, border=1, border_color="#D0D7DB"),
    F(text_wrap=True), F(num_format="0.##;-0.##;0"), F(num_format="0%"), F(num_format="d mmm yyyy", align="left"), F(num_format="h:mm"), F(font_color="#666666"),
    F(bold=True, top=1, num_format="0.##;-0.##;0"), F(bold=True, top=1, num_format="0%"))
good, mid, bad = (wb.add_format({"bg_color": a, "font_color": b}) for a, b in (("#D9F0DD","#1B5E20"),("#FFF2CC","#7A5200"),("#F9D6D5","#8B1A1A")))
def day(s): return dt.datetime.strptime(s, "%Y-%m-%d")
def sheet(n, title, note, heads, widths, frz=4):
    w = wb.add_worksheet(n); w.hide_gridlines(2); w.write(0,0,title,t); w.write(1,0,note,no); w.set_row(3,34)
    for i,(h,x) in enumerate(zip(heads,widths)): w.write(3,i,h,hd); w.set_column(i,i,x)
    w.freeze_panes(frz,0); w.set_landscape(); w.fit_to_pages(1,0); return w
def state(r, n): return "শুরু হয়নি" if n==0 else "আরও প্রশ্ন লাগবে" if n<10 else "ভালো" if r/n>=.8 else "মাঝারি" if r/n>=.6 else "দুর্বল"
def sf(r,w): return f'=IF({r}+{w}=0,"শুরু হয়নি",IF({r}+{w}<10,"আরও প্রশ্ন লাগবে",IF({r}/({r}+{w})>=0.8,"ভালো",IF({r}/({r}+{w})>=0.6,"মাঝারি","দুর্বল"))))'
def colour(w, rng):
    for c,f in (("ভালো",good),("ক্লিয়ার",good),("মাঝারি",mid),("দুর্বল",bad),("আবার",bad)):
        w.conditional_format(rng, {"type":"cell","criteria":"==","value":f'"{c}"',"format":f})
su = sheet("সারাংশ","বিসিএস অগ্রগতি","আপনি শুধু দেখবেন; ফল চ্যাটে লিখলে এখানে বসে। দুর্বল: ৬০%-এর নিচে, ভালো: ৮০% বা বেশি, অন্তত ১০ প্রশ্নের পর।",
    ["বিষয়","মোট নম্বর","নিরাপদ লক্ষ্য","স্বপ্নের লক্ষ্য","সঠিক","ভুল","সঠিকের হার","পড়ার মিনিট","অবস্থা"],[20,10,11,11,9,9,12,12,20])
tp = sheet("টপিক","টপিক ধরে অবস্থা","সব পরীক্ষার যোগফল। সবচেয়ে কম হারের টপিক আগে ঝালাই।",["বিষয়","টপিক","সঠিক","ভুল","সঠিকের হার","অবস্থা"],[18,34,9,9,12,20])
te = sheet("পরীক্ষা","ছোট পরীক্ষার ফল","ক্লিয়ার মানে ৮০% বা বেশি। আবার দেখার দিন: রিভিশন পাতায়।",["তারিখ","বিষয়","টপিক","প্রশ্ন","সঠিক","ভুল","সঠিকের হার","ফল","মন্তব্য"],[13,14,30,8,8,8,11,11,40])
mk = sheet("মক","পূর্ণ মক, ২০০ নম্বর","নেট = সঠিক − ভুল × ০.৫। ৪৬ ও ৪৭তমে পুরোনো নম্বর বণ্টন, তাই তুলনা হার দেখে।",["মক","তারিখ","বিষয়","মোট নম্বর","সঠিক","ভুল","ফাঁকা","নেট","নেটের হার"],[12,13,18,10,9,9,9,9,11])
ti = sheet("সময়","কোন কাজে কত সময়","সকাল ও রাতে চ্যাটে যা লেখেন, তা-ই এখানে।",["তারিখ","বিষয়","টপিক","শুরু","শেষ","মিনিট","হয়েছে?","কনফিডেন্স (১–১০)","মন্তব্য"],[13,16,30,9,9,9,12,14,34])
gs = sheet("আন্দাজ","নিশ্চিত, ৫০/৫০ আর আন্দাজ কেমন হয়","ঠিক হলে +১, ভুল হলে −০.৫০। সঠিকের হার ৩৩%-এর বেশি হলে দাগানো লাভ, কম হলে ক্ষতি। অন্তত ২০টা প্রশ্নের পর রায়।",["বিষয়","ধরন","দাগিয়েছেন","সঠিক","ভুল","সঠিকের হার","মোট মার্ক","রায়"],[20,14,12,9,9,12,12,24])
aq = sheet("প্রতি প্রশ্ন","কোন প্রশ্নে কী দাগিয়েছেন, কত মার্ক","সব কুইজের প্রতিটা প্রশ্ন, নতুনগুলো নিচে।",["তারিখ","টেস্ট","বিষয়","টপিক","নং","প্রশ্ন","আপনার উত্তর","ঠিক উত্তর","ধরন","ফল","মার্ক"],[13,24,14,16,6,46,24,24,12,9,9])
rv = sheet("রিভিশন","কবে কোন টপিক আবার","পড়ার ১, ৩, ৭, ১৫, ৩০ দিন পর। ✓ মানে হয়ে গেছে।",["বিষয়","টপিক","পড়া হয়েছে"]+[f"{k} দিন পর" for k in (1,3,7,15,30)]+["হয়েছে কয়বার"],[16,32,14,14,14,14,14,14,12])
GAP=(1,3,7,15,30); due={}; okf=F(num_format='"✓ "d mmm yyyy',align="left",font_color="#1B5E20")
for i,x in enumerate(D["revision"]):
    r=i+4; R=r+1; d=day(x["learned"]); n=len(x["done"])
    rv.write(r,0,x["subject"],tx); rv.write(r,1,x["topic"],tx); rv.write_datetime(r,2,d,da); rv.write(r,8,n,nu)
    for j,k in enumerate(GAP):
        rv.write_formula(r,3+j,f"=C{R}+{k}",okf if j<n else da,(d-dt.datetime(1899,12,30)).days+k)
        if j>=n: due.setdefault(d+dt.timedelta(k),[]).append((x,k))
BN=str.maketrans("0123456789","০১২৩৪৫৬৭৮৯"); MO="জানু ফেব্রু মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টে অক্টো নভে ডিসে".split()
out=["# রিভিশনের তালিকা","","পড়ার **১, ৩, ৭, ১৫, ৩০ দিন পর** আবার: ৩ মিনিট নোট, তারপর ৫ প্রশ্ন না দেখে। ১০-এ ৮-এর কম হলে পরদিন আবার, দিন গোনা নতুন করে।","","`tracker/data.json` থেকে তৈরি, এখানে হাতে লিখবেন না।","","| কবে | বিষয় | টপিক | কততম দিন | নোট |","|---|---|---|---|---|"]
for d in sorted(due):
    for x,k in due[d]: out.append(f"| {str(d.day).translate(BN)} {MO[d.month-1]} | {x['subject']} | {x['topic']} | {str(k).translate(BN)} | `{x['file']}` |")
open(os.path.join(H,"..","revision.md"),"w").write("\n".join(out)+"\n")
T = D["tests"]; N = 2000
for i,x in enumerate(T):
    r=i+4; R=r+1; d=day(x["date"]); p=x["right"]/x["q"]
    te.write_datetime(r,0,d,da); te.write(r,1,x["subject"],tx); te.write(r,2,x["topic"],tx)
    for c,k in ((3,"q"),(4,"right"),(5,"wrong")): te.write(r,c,x[k],nu)
    te.write_formula(r,6,f'=IF(D{R}=0,"",E{R}/D{R})',pc,p); te.write_formula(r,7,f'=IF(D{R}=0,"",IF(E{R}/D{R}>=0.8,"ক্লিয়ার","আবার"))',tx,"ক্লিয়ার" if p>=.8 else "আবার")
    te.write(r,8,x["note"],tx)
colour(te,f"H5:H{N}")
r=4; mr={s:[0,0] for s in S}
for m in D["mocks"]:
    a=r+1; sumv=[0,0,0]
    for s,v in S.items():
        R=r+1; q=v[0 if m["marks"]=="new" else 1]; mk.write(r,0,m["name"],tx); mk.write_datetime(r,1,day(m["date"]),da); mk.write(r,2,s,tx); mk.write(r,3,q,nu)
        z=m["results"].get(s)
        if z: mk.write(r,4,z[0],nu); mk.write(r,5,z[1],nu); mr[s][0]+=z[0]; mr[s][1]+=z[1]; sumv[0]+=z[0]; sumv[1]+=z[1]; sumv[2]+=q
        n = z[0]-z[1]*.5 if z else ""
        mk.write_formula(r,6,f'=IF(E{R}="","",D{R}-E{R}-F{R})',nu,q-sum(z) if z else ""); mk.write_formula(r,7,f'=IF(E{R}="","",E{R}-F{R}*0.5)',nu,n); mk.write_formula(r,8,f'=IF(E{R}="","",H{R}/D{R})',pc,n/q if z else "")
        r+=1
    R=r+1; has=bool(m["results"]); net=sumv[0]-sumv[1]*.5
    mk.write(r,0,m["name"]+" মোট",tot); mk.write(r,1,"",tot); mk.write(r,2,"",tot); mk.write_formula(r,3,f"=SUM(D{a}:D{r})",tot,200)
    for c,L,v in ((4,"E",sumv[0]),(5,"F",sumv[1]),(6,"G",sumv[2]-sumv[0]-sumv[1]),(7,"H",net)): mk.write_formula(r,c,f'=IF(COUNT(E{a}:E{r})=0,"",SUM({L}{a}:{L}{r}))',tot,v if has else "")
    mk.write_formula(r,8,f'=IF(COUNT(E{a}:E{r})=0,"",H{R}/D{R})',totp,net/200 if has else ""); r+=2
mins={s:0 for s in S}
def hm(s): h,m=s.split(":"); return (int(h)*60+int(m))/1440
for i,x in enumerate(D["time"]):
    r=i+4; R=r+1; a,b=hm(x["start"]),hm(x["end"]); v=round((b-a)%1*1440); mins[x["subject"]]+=v
    ti.write_datetime(r,0,day(x["date"]),da); ti.write(r,1,x["subject"],tx); ti.write(r,2,x["topic"],tx); ti.write(r,3,a,tm); ti.write(r,4,b,tm)
    ti.write_formula(r,5,f"=ROUND(MOD(E{R}-D{R},1)*1440,0)",nu,v); ti.write(r,6,x.get("done",""),tx); ti.write(r,7,x.get("confidence",""),nu); ti.write(r,8,x.get("note",""),tx)
A=D.get("answers",[])
for i,x in enumerate(A):
    r=i+4; R=r+1; aq.write_datetime(r,0,day(x["date"]),da)
    for c,k in ((1,"test"),(2,"subject"),(3,"topic"),(5,"q"),(6,"mine"),(7,"right"),(8,"kind"),(9,"result")): aq.write(r,c,x[k],tx)
    aq.write(r,4,x["no"],nu); aq.write_formula(r,10,f'=IF(J{R}="ঠিক",1,IF(J{R}="ভুল",-0.5,0))',nu,{"ঠিক":1,"ভুল":-.5}.get(x["result"],0))
aq.conditional_format(f"J5:J{N*10}",{"type":"cell","criteria":"==","value":'"ঠিক"',"format":good}); aq.conditional_format(f"J5:J{N*10}",{"type":"cell","criteria":"==","value":'"ভুল"',"format":bad})
r=4; Z=N*10; P="'প্রতি প্রশ্ন'!"
for s in ["সব বিষয়"]+[s for s in S if any(x["subject"]==s for x in A)]:
    for k in ("নিশ্চিত","৫০/৫০","আন্দাজ"):
        R=r+1; g=[sum(x["kind"]==k and x["result"]==z and s in (x["subject"],"সব বিষয়") for x in A) for z in ("ঠিক","ভুল")]; n=sum(g)
        gs.write(r,0,s,tx); gs.write(r,1,k,tx); gs.write_formula(r,2,f"=D{R}+E{R}",nu,n)
        for c,z,v in ((3,"ঠিক",g[0]),(4,"ভুল",g[1])):
            e="" if s=="সব বিষয়" else f",{P}$C$5:$C${Z},A{R}"
            gs.write_formula(r,c,f'=COUNTIFS({P}$I$5:$I${Z},B{R},{P}$J$5:$J${Z},"{z}"{e})',nu,v)
        gs.write_formula(r,5,f'=IF(C{R}=0,"",D{R}/C{R})',pc,g[0]/n if n else ""); gs.write_formula(r,6,f"=D{R}-E{R}*0.5",nu,g[0]-g[1]*.5)
        gs.write_formula(r,7,f'=IF(C{R}=0,"শুরু হয়নি",IF(C{R}<20,"আরও প্রশ্ন লাগবে",IF(G{R}>0,"দাগানো লাভ","দাগানো ক্ষতি")))',tx,"শুরু হয়নি" if not n else "আরও প্রশ্ন লাগবে" if n<20 else "দাগানো লাভ" if g[0]>g[1]*.5 else "দাগানো ক্ষতি"); r+=1
gs.conditional_format(f"H5:H{N}",{"type":"cell","criteria":"==","value":'"দাগানো লাভ"',"format":good}); gs.conditional_format(f"H5:H{N}",{"type":"cell","criteria":"==","value":'"দাগানো ক্ষতি"',"format":bad})
tops=[]
for x in T:
    if (x["subject"],x["topic"]) not in tops: tops.append((x["subject"],x["topic"]))
for i,(s,q) in enumerate(tops):
    r=i+4; R=r+1; g=[sum(x[k] for x in T if (x["subject"],x["topic"])==(s,q)) for k in ("right","wrong")]
    tp.write(r,0,s,tx); tp.write(r,1,q,tx)
    for c,L,v in ((2,"E",g[0]),(3,"F",g[1])): tp.write_formula(r,c,f"=SUMIFS('পরীক্ষা'!${L}$5:${L}${N},'পরীক্ষা'!$B$5:$B${N},A{R},'পরীক্ষা'!$C$5:$C${N},B{R})",nu,v)
    tp.write_formula(r,4,f'=IF(C{R}+D{R}=0,"",C{R}/(C{R}+D{R}))',pc,g[0]/sum(g) if sum(g) else ""); tp.write_formula(r,5,sf(f"C{R}",f"D{R}"),tx,state(g[0],sum(g)))
colour(tp,f"F5:F{N}")
tr=[0,0,0]
for i,(s,v) in enumerate(S.items()):
    r=i+4; R=r+1; g=[sum(x[k] for x in T if x["subject"]==s)+mr[s][j] for j,k in enumerate(("right","wrong"))]
    su.write(r,0,s,tx); su.write(r,1,v[0],nu); su.write(r,2,v[2],nu); su.write(r,3,v[3],nu)
    for c,L,M,y in ((4,"E","E",g[0]),(5,"F","F",g[1])): su.write_formula(r,c,f"=SUMIFS('পরীক্ষা'!${L}$5:${L}${N},'পরীক্ষা'!$B$5:$B${N},A{R})+SUMIFS('মক'!${M}$5:${M}${N},'মক'!$C$5:$C${N},A{R})",nu,y)
    su.write_formula(r,6,f'=IF(E{R}+F{R}=0,"",E{R}/(E{R}+F{R}))',pc,g[0]/sum(g) if sum(g) else ""); su.write_formula(r,7,f"=SUMIFS('সময়'!$F$5:$F${N},'সময়'!$B$5:$B${N},A{R})",nu,mins[s])
    su.write_formula(r,8,sf(f"E{R}",f"F{R}"),tx,state(g[0],sum(g))); tr[0]+=g[0]; tr[1]+=g[1]; tr[2]+=mins[s]
r=4+len(S); R=r+1; su.write(r,0,"মোট",tot)
for c,L,v in ((1,"B",200),(2,"C",sum(v[2] for v in S.values())),(3,"D",sum(v[3] for v in S.values())),(4,"E",tr[0]),(5,"F",tr[1]),(7,"H",tr[2])): su.write_formula(r,c,f"=SUM({L}5:{L}{r})",tot,v)
su.write_formula(r,6,f'=IF(E{R}+F{R}=0,"",E{R}/(E{R}+F{R}))',totp,tr[0]/sum(tr[:2]) if sum(tr[:2]) else ""); su.write(r,8,"",tot); colour(su,f"I5:I{r}")
su.write(r+2,0,"লক্ষ্য আপনার ঠিক করা (নেট ১৬০) ও আগের প্ল্যানের নিরাপদ সীমা (১২৮)। নম্বর বণ্টন ৫০তমের সিলেবাস থেকে; ৫২তমের সার্কুলার এলে মেলানো হবে।",no)
wb.close()
