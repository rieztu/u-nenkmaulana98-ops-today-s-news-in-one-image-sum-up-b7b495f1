import zlib as z,struct as s,os,tempfile
W=800;H=1000
P=bytearray([255])*W*H
A="0123456789ABCDEFGHIJKLMNOPQRSTUV"
C="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,:'-()/&%!?"
G=("EHHVHHHUHHUHHUEHGGGHEUHHHHHUVGGUGGVVGGUGGGEHGNHHF"
"HHHVHHHE44444E72222ICHIKOKIHGGGGGGVHRLLHHHHPLJHHH"
"EHHHHHEUHHUGGGEHHHLIDUHHUKIHFGGE11UV444444HHHHHHE"
"HHHHHA4HHLLLLAHHA4AHHHHA4444V1248GVEHJLPHE4C4444E"
"EH168GVV2421HE26AIV22VGU11HE68GUHHEV124888EHHEHHE"
"EHHF12C000000000000CC0000C480CC0CC04480000000V000"
"24888428422248122488GCIK8LIDPQ248BJ4444404EH16404")
def R(x,y,w,h):
 for Y in range(y,y+h):P[Y*W+x:Y*W+x+w]=b"\0"*w
def T(t,x,y,c=2,b=0):
 for ch in t:
  g=G[C.find(ch)*7:][:7]
  for r in range(7):
   v=A.find(g[r])
   for k in range(5):
    if v>>4-k&1:
     for dy in range(c):
      for dx in range(c+b):P[(y+r*c+dy)*W+x+k*c+dx]=0
  x+=6*c
 return x
def U(t,y,c=2,b=0):T(t,(W-len(t)*6*c+c)//2,y,c,b)
def w(t,n):
 o=[];l=""
 for u in t.split(" "):
  if l and len(l)+1+len(u)>n:o.append(l);l=u
  else:l=l+" "+u if l else u
 o.append(l);return o
S=[("US F-16 CRASHES NEAR STRAIT OF HORMUZ","AMERICAN FIGHTER JET DOWN IN GULF WATERS","DUNYA NEWS"),("GAZA BRACES FOR NEW STORM","220,000 PEOPLE AT RISK AS 103,000 TENTS DAMAGED","TRT WORLD"),("KYIV HIT BY MISSILE STRIKE, 2 KILLED","RUSSIAN ATTACK STRIKES CAPITAL OVERNIGHT","DUNYA NEWS"),("UKRAINE STRIKES REDKINO CHEMICAL PLANT","DRONE ATTACK HITS TARGET IN TVER REGION","KYIV INDEPENDENT"),("REKO DIQ MINE ATTACK KILLS 9","GUNMEN STRIKE PAKISTAN COPPER PROJECT","WIRE REPORTS"),("FLASH FLOODS HIT CALIFORNIA","HEAVY RAIN SWAMPS ROADS AND HOMES","BBC"),("NVIDIA DELAYS FILING","CHIP GIANT PUSHES BACK KEY REPORT","CNN")]
R(14,14,W-28,4);R(14,H-18,W-28,4);R(14,14,4,H-28);R(W-18,14,4,H-28)
U("THE WORLD TODAY",30,5,1)
U("SUNDAY, 6 DECEMBER 2026",86,3)
R(30,122,W-60,3)
y=142
for h,b,q in S:
 for L in w(h,60):T(L,40,y,2,1);y+=24
 for L in w(b,60):T(L,40,y,2);y+=24
 T("SOURCE: "+q+" - 6 DECEMBER 2026",40,y,2);y+=24
 R(40,y,W-80,2);y+=24
R(30,y,W-60,3);y+=18
U("ALSO TODAY",y,2,1);y+=26
for L in w("FORT HOOD EXECUTION - WALTZ NAMED PRESS SECRETARY - 23 MIGRANTS DIE OFF TUNISIA",60):T(L,40,y,2);y+=24
R(30,y+10,W-60,3)
U("SEVEN STORIES - ONE DAY - 6 DECEMBER 2026",y+24,2)
def K(t,d):return s.pack(">I",len(d))+t+d+s.pack(">I",z.crc32(t+d)&4294967295)
r=b"".join(b"\0"+bytes(P[i*W:(i+1)*W]) for i in range(H))
d=b"\x89PNG\r\n\x1a\n"+K(b"IHDR",s.pack(">IIBBBBB",W,H,8,0,0,0,0))+K(b"IDAT",z.compress(r,9))+K(b"IEND",b"")
out=None
for f in (os.environ.get("MAKEFUN_OUTPUT_DIR"), os.environ.get("OUTPUT_DIR"), tempfile.gettempdir(), "."):
 if not f: continue
 try:
  p=os.path.join(f,"entry.png")
  with open(p,"wb") as h: h.write(d)
  os.chmod(p,0o644)
  out=p
  break
 except OSError: continue
if out is None: raise SystemExit(1)
print("wrote "+out)
