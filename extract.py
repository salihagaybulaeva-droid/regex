import re

url = "https://www.washingtonpost.com/news/football-insider/wp/2016/09/02/odell-beckhams-fame-rests-on-one-stupid-little-ball-josh-norman-tells-author/"

pattern = r"/(\d{4})/(\d{2})/(\d{2})/"

match = re.search(pattern, url)
if match:
    year, month, day = match.group(1), match.group(2), match.group(3)
    print("Year:", year)
    print("Month:", month)
    print("Day:", day)
else:
    print("No date found in URL")