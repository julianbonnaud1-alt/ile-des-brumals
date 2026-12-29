#!/bin/bash
# scint.sh port nom scène... : images consécutives, caméra fixe, qualité éco ; écart moyen entre images et part de pixels qui bougent
cd /tmp/claude-0/s/766091449422/scratchpad/bench; exec node -e '
const fs=require("fs"),{execFileSync}=require("child_process"),[,p,nom,...V]=process.argv,S=JSON.parse(fs.readFileSync("scenes.json"));(async()=>{const q=b=>fetch("http://127.0.0.1:"+p,{method:"POST",body:JSON.stringify(b),signal:AbortSignal.timeout(900000)}).then(r=>r.json());
let o=await q({js:"1"});if(o.err)await q({open:1});await q({lib:1});for(const k of V){const base="/tmp/claude-0/s/766091449422/scratchpad/out/eco/s_"+nom+"_"+k;await q({shot:base+".jpg",a:{...S[k],qm:2,hq:0,n:22,seq:4,nohero:1,pre:"uT.value=9"}});}console.log("fait",nom)})()' "$@"
