#!/bin/bash
# eco.sh port préfixe n scène... : vues en qualité économique
cd /tmp/claude-0/s/766091449422/scratchpad/bench; exec node -e '
const fs=require("fs"),[,p,pre,n,...V]=process.argv,S=JSON.parse(fs.readFileSync("scenes.json"));(async()=>{const q=b=>fetch("http://127.0.0.1:"+p,{method:"POST",body:JSON.stringify(b),signal:AbortSignal.timeout(900000)}).then(r=>r.json());
let o=await q({js:"1"});if(o.err){await q({open:1})}await q({lib:1});
for(const v of V){const[k,e,x]=v.split("|"),t=Date.now(),a=e?{t:.42,...JSON.parse((await q({js:"JSON.stringify("+e+")"})).r)}:S[k];const s=await q({shot:"/tmp/claude-0/s/766091449422/scratchpad/out/eco/"+pre+"_"+k+".jpg",a:{...a,qm:2,hq:0,n:+n,...JSON.parse(x||"{}")}});console.log(pre,k,Math.round((Date.now()-t)/1000)+"s",s.err?.slice(0,300)||"",(s.log||[]).filter(l=>!/ERR_FAILED/.test(l)).join().slice(0,600))}})()' "$@"
