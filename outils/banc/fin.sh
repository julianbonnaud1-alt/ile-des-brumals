#!/bin/bash
# fin.sh port préfixe n "nom|s:scene ou expression js|extra json" ... : rendus finaux plein cadre
cd /tmp/claude-0/s/766091449422/scratchpad/bench; exec node -e '
const fs=require("fs"),[,p,pre,n,...V]=process.argv,S=JSON.parse(fs.readFileSync("scenes.json"));
(async()=>{const q=b=>fetch("http://127.0.0.1:"+p,{method:"POST",body:JSON.stringify(b),signal:AbortSignal.timeout(900000)}).then(r=>r.json());
console.log(p,"ouvert",(await q({open:1})).load);await q({lib:1});
for(const v of V){const[o,e,x]=v.split("|"),t=Date.now();let a;if(e.startsWith("s:"))a=S[e.slice(2)];else{const r=await q({js:"JSON.stringify("+e+")"});if(!r.r){console.log(o,"ERR",r.err?.slice(0,300));continue}a={t:.42,...JSON.parse(r.r)}}
const s=await q({shot:"/tmp/claude-0/s/766091449422/scratchpad/out/fin/"+pre+"_"+o+".jpg",a:{...a,qm:1,hq:1,n:+n,...JSON.parse(x||"{}")}});console.log(o,Math.round((Date.now()-t)/1000)+"s",s.err?.slice(0,300)||"",(s.log||[]).filter(l=>!/ERR_FAILED|warning/.test(l)).join().slice(0,300))}console.log("FINI")})()' "$@"
