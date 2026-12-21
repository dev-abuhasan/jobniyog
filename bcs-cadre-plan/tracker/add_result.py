"""কুইজের ফল data.json-এ তোলে: python add_result.py result.json YYYY-MM-DD ; তারপর build.py
result.json = কুইজ পাতার results/ থেকে একটা রেকর্ড (quiz, at, answers)"""
import json, os, sys
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(H,os.environ.get("DATA","data.json"))
r=json.load(open(sys.argv[1])); date=sys.argv[2]; D=json.load(open(P)); Q=json.load(open(os.path.join(H,"..","questions",r["quiz"]+".json")))
key=f'{r["quiz"]}-{r["at"]}'; D.setdefault("answers",[])
if any(x["key"]==key for x in D["answers"]): sys.exit("এই ফল আগেই তোলা আছে")
A=r["answers"]; K={"n":"নিশ্চিত","h":"৫০/৫০","a":"আন্দাজ"}; c={"ঠিক":0,"ভুল":0,"বাদ":0}
for i,x in enumerate(Q["questions"]):
    z=(A[i] if i<len(A) else None) if isinstance(A,list) else A.get(str(i))
    o=z.get("o") if z else None; res="বাদ" if o is None else "ঠিক" if o==x["a"] else "ভুল"; c[res]+=1
    D["answers"].append({"key":key,"date":date,"test":Q["title"],"subject":x.get("subject",Q["subject"]),"topic":x.get("topic",Q["topic"]),"no":i+1,"q":x["q"],
        "mine":"" if o is None else x["o"][o],"right":x["o"][x["a"]],"kind":"বাদ" if o is None else K.get(z.get("c"),"বলেননি"),"result":res})
new={}
for x in D["answers"]:
    if x["key"]==key: g=new.setdefault((x["subject"],x["topic"]),[0,0,0]); g[0]+=1; g[1]+=x["result"]=="ঠিক"; g[2]+=x["result"]=="ভুল"
for (s,t),g in new.items(): D["tests"].append({"date":date,"subject":s,"topic":t,"q":g[0],"right":g[1],"wrong":g[2],"note":"কুইজ: "+Q["title"]})
json.dump(D,open(P,"w"),ensure_ascii=False,indent=1); print(c,"নেট",c["ঠিক"]-c["ভুল"]*.5)
