import re,subprocess
s=open('/home/user/ile-des-brumals/ile-des-brumals/index.html').read();m=re.findall(r'<script type="module">(.*?)</script>',s,re.S);open('/tmp/claude-0/s/766091449422/scratchpad/dev/_m.mjs','w').write(m[0]);r=subprocess.run(['node','--check','/tmp/claude-0/s/766091449422/scratchpad/dev/_m.mjs'],capture_output=True,text=True);print(r.stderr[:1500] or 'syntaxe ok')
