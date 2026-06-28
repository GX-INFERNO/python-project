import urllib.request
import urllib.error

city=input("city name:")
url= f"https://wttr.in/{city}?format=%C+%t"
try:
    resp=urllib.request.urlopen(url)
    w=resp.read().decode()
    print(f"weather in {city}:{w}")
except urllib.error.URLError :
    print("URL not reached......network issue")
    
except:
    print("could not fetch data. try another city")
