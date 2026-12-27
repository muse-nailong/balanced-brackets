import sys
s=open(sys.argv[1],encoding="utf-8").read() if len(sys.argv)>1 else sys.stdin.read()
lines=s.split("\n")
if lines and lines[-1]=="":lines.pop()
pairs={")":"(","]":"[","}":"{"}
out=[]
for l in lines:
 stack=[];ok=True
 for ch in l:
  if ch in "([{":stack.append(ch)
  elif ch in pairs:
   if not stack or stack.pop()!=pairs[ch]:ok=False;break
 out.append("true" if ok and not stack else "false")
sys.stdout.write("\n".join(out)+("\n" if out else ""))
