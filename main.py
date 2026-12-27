import os,sys
def solve(s):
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
 return "\n".join(out)+("\n" if out else "")
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
files=sorted(f for f in os.listdir(I) if f.endswith(".in")) if os.path.isdir(I) else []
if files:
 os.makedirs(O,exist_ok=True)
 for f in files:
  open(os.path.join(O,f[:-3]+".out"),"w",encoding="utf-8").write(solve(open(os.path.join(I,f),encoding="utf-8").read()))
else:
 sys.stdout.write(solve(sys.stdin.read()))
