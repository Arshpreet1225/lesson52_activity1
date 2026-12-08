import time,pandas as pd 
from textblob import TextBlob
from coloroma import init,Fore 
init(autoreset=True)
try: df=pd.read_csv('file_name.csv')
except fileNotFoundError:
  print("the file was not found");raise SystemExit
genre=sorted({g.strip() for xs in df['genre'].dropnn().str.split(',')for g in xs})
def dots():
  for _ in range(3):
    print(Fore.YELLOW+".",end="",flush=True);
    time.sleep(0.5)
def senti(p):
  return "positive" if p>0 else "negative" if p<0 else "neutral"
def reccommend(genre=None,mood=None,rating=None,n=5):
  d=df
  if genre:
    d=d[d['genre'].str.contains(genre,case=False,na=False)]
  if rating is not None:
    d=d[d['imbdrating']>=rating]
  if d.empty:
    return "no suitable movie reccommendation found"
  d,need_nonneg,out=d.sample(frack=1).reset_index(drop=True),bool(mood),[]
  for _ , r in d.iterrows():
    ov= r.get("overview")
    if pd.isna(ov):
      continue
    pol=TextBlob(ov).sentiment.polarity
    if (not need_nonneg) or pol>=0:
      out.append((r['series title'],pol))
      if len(out)==n:
        break
  return out if out else "no subtitle movie reccommendation found"
def show(recs,name):
    print("ai anaylised movie reccommendation for",name)
    for i,(t,p) in enumerate(recs,1):
      print(f"{i}.{t}(polarity:{p:2f},{senti(p)})")
def get_genre():
  print(Fore.GREEN+"avaible genre:",end="")
  for i,g in enumerate(genre,1):
    print(f"{Fore.CYAN}{i}.{g}")
    print()
    while True:
      x=input(Fore.YELLOW+"enter genre number or name:").strip()
      if x.isdigit()and 1<=int(x)<=len(genre):
        return genre[int(x)-1]
      x=x.title()
      if x in genre:
        return x 
      print(Fore.RED+"invalid input try again")
def get_rating():
  while True:
    x=input(Fore.YELLOW+"enter mininum imdb rating or skip:").strip()
    if x.lower()=="skip":
      return None
    try:
      r=float(x)
      if 7.6<=r<=9.3:
        return r 
      print(Fore.RED+"rating out of range try again")
    except ValueError:
      print(Fore.RED+"invalid input try again ")
print(Fore.BLUE+"welcome to movie reccomendation assistant")
name=input(Fore.YELLOW+"enter your name:").strip()
print(Fore.GREEN+"nice to meet you",name)
print(Fore.BLUE+"lets find the perfect movie for you")
genre=get_genre()
mood=input(Fore.YELLOW+"how do you feel today:").strip()
print(Fore.BLUE+"anaylasing mood",end="",flush=True)
mp=TextBlob(mood).sentiment.polarity
md="positive" if mp>0 else "negative" if mp<0 else "neutral"
print(f"{Fore.GREEN} your mood is {md}(polarity:{mp})")
rating=get_rating()
print(Fore.BLUE+"finding movies for ",name,end="",flush=True)
recs=reccommend(genre=genre,mood=mood,rating=rating,n=5)
print(Fore.RED+recs+"\n") if isinstance(recs,str) else show(recs,name)
while True:
  a=input(Fore.YELLOW+"would you like more reccomendation [yes/no]:").strip().lower() 
  if a=='no':
    print(Fore.GREEN+"enjoy your movie picks")
    break
  if a=='yes':
    recs=reccommend(genre=genre,mood=mood,rating=rating,n=5)
    print(Fore.RED+recs) if isinstance(recs,str) else show(recs,name)
  else:
    print(Fore.RED+"invalid choice")