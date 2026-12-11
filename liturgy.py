"""US Roman Catholic calendar subset; Sunday transfers assumed for Epiphany and Ascension."""
from datetime import date,timedelta

def easter(y):
 a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;n=h+l-7*m+114
 return date(y,n//31,n%31+1)
def calendar(day):
 y=day.year;e=easter(y); t=lambda n:e+timedelta(days=n)
 christmas=date(y,12,25); advent=christmas-timedelta(days=((christmas.weekday()+1)%7 or 7)+21)
 epiphany=date(y,1,2);epiphany+=timedelta(days=(6-epiphany.weekday())%7)
 baptism=epiphany+timedelta(days=1 if epiphany.day>=7 else 7)
 season='christmas' if day<=baptism or day>=christmas else 'advent' if day>=advent else 'lent' if t(-46)<=day<t(-3) else 'triduum' if t(-3)<=day<e else 'easter' if e<=day<=t(49) else 'ordinary'
 fixed={(1,1):('Mary, Mother of God','mary','gold'),(8,15):('Assumption','mary','gold'),(11,1):('All Saints','saints','gold'),(11,2):('All Souls','prayer_dead','purple'),(12,25):('Christmas','christmas','gold')}
 for month,dd,name,theme in [(3,19,'Saint Joseph','family'),(3,25,'Annunciation','mary'),(12,8,'Immaculate Conception','mary')]:
  f=date(y,month,dd)
  if name=='Annunciation' and t(-7)<=f<=t(7): f=t(8)
  elif name=='Saint Joseph' and t(-7)<=f<e: f=t(-8)
  elif f.weekday()==6: f+=timedelta(days=1)
  fixed[(f.month,f.day)]=(name,theme,'gold')
 movable={epiphany:('Epiphany','christmas','gold'),baptism:('Baptism of the Lord','baptism','gold'),advent:('First Sunday of Advent','advent','purple'),t(-46):('Ash Wednesday','lent','purple'),t(-7):('Palm Sunday','lent','red'),t(-3):('Holy Thursday','eucharist','gold'),t(-2):('Good Friday','lent','red'),t(-1):('Holy Saturday','lent','purple'),e:('Easter Sunday','easter','gold'),t(42):('Ascension','easter','gold'),t(49):('Pentecost','pentecost','red'),t(56):('Trinity Sunday','faith','gold'),t(63):('Corpus Christi','eucharist','gold'),t(68):('Sacred Heart','mercy','gold'),advent-timedelta(days=7):('Christ the King','church','gold')}
 event=movable.get(day) or fixed.get((day.month,day.day))
 return {'season':season,'occasion':event[0] if event else None,'theme':event[1] if event else season,'color':event[2] if event else None}
