import json,subprocess,base64,re
r=subprocess.run(['./c.sh','9210',json.dumps({'js':open('q3.js').read()})],capture_output=True,text=True).stdout
m=re.search(r'(\d+)\|(\d+)\|data:image/jpeg;base64,([A-Za-z0-9+/=]+)',r)
print(m.group(1),m.group(2)) if m else print(r[:300])
open('/tmp/claude-0/s/766091449422/scratchpad/out/T.jpg','wb').write(base64.b64decode(m.group(3)))
