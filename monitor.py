import urllib.request, hashlib, json, pathlib, datetime, re
from html import unescape
sites = {"Masan":"https://www.masan.ac.kr","Kyungnam":"https://ipsi.kyungnam.ac.kr/","Kosin":"https://www.kosin.ac.kr","Inje":"https://iphak.inje.ac.kr","Dongeui":"https://ipsi.deu.ac.kr","Ulsan":"https://iphak.ulsan.ac.kr/main","Changwon":"https://www.changwon.ac.kr/ipsi/main.do","Gimcheon":"https://www.gimcheon.ac.kr","Youngsan":"https://www.ysu.ac.kr"}
for source in json.loads(pathlib.Path("sources.json").read_text())["official"]:
    sites[source["name"]]=source["url"]
p=pathlib.Path("status.json")
old=json.loads(p.read_text()) if p.exists() else {}
out={}
for name,url in sites.items():
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"Admissions public notice monitor/1.0"})
        with urllib.request.urlopen(req,timeout=25) as response:
            raw=response.read(3000000).decode(response.headers.get_content_charset() or "utf-8",errors="replace")
        raw=re.sub(r"<(script|style)\b[^>]*>.*?</\1>"," ",raw,flags=re.I|re.S)
        body=" ".join(unescape(re.sub(r"<[^>]+>"," ",raw)).split())
        digest=hashlib.sha256(body.encode()).hexdigest()
        out[name]={"url":url,"hash":digest,"status":"changed" if old.get(name,{}).get("hash")!=digest else "unchanged","notice_snippets":[body[max(0,m.start()-40):m.end()+90] for m in list(re.finditer(r"수시이월|충원합격|정시|모집인원|입시결과",body))[:20]]}
    except Exception as e:
        out[name]={"url":url,"status":"error","error":str(e),"hash":old.get(name,{}).get("hash")}
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:v["status"] for k,v in out.items()},ensure_ascii=False))
