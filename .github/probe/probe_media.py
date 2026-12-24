import re, time, requests, urllib.parse
S = requests.Session(); S.headers["User-Agent"] = "HourlyWageSurveyBot/1.0 (+https://github.com/knoro-hue/HourlyWageSurvey)"
for path in ["/r_%E5%A4%A7%E9%98%AA%E5%B8%82%E6%B5%AA%E9%80%9F%E5%8C%BA_%E3%82%A2%E3%83%AB%E3%83%90%E3%82%A4%E3%83%88",
             "/r_%E3%82%A2%E3%83%AB%E3%83%90%E3%82%A4%E3%83%88", "/"]:
    time.sleep(4)
    try:
        r = S.get("https://jp.stanby.com" + path, timeout=40)
        h = r.text
        print("=== stanby", r.status_code, len(h), urllib.parse.unquote(r.url))
        print(" 時給 count", len(re.findall("時給", h)), "| sample:", re.findall(r"時給[\s　]*[\d,]+円[^<\"]{0,12}", h)[:5])
        links = sorted(set(urllib.parse.unquote(x) for x in re.findall(r'href="(/r_[^"]+)"', h)))[:15]
        print(" r_ links:", links)
        nx = re.findall(r'href="([^"]*(?:p=|page)[^"]*)"', h)[:5]; print(" paging links:", [urllib.parse.unquote(x) for x in nx])
        src = re.findall(r'(マイナビバイト|バイトル|タウンワーク|Indeed|indeed|ハローワーク|求人ボックス|エン|リクナビ|an |フロムエー)', h)
        from collections import Counter; print(" source mentions:", Counter(src).most_common(8))
    except Exception as e:
        print("ERR", path, type(e).__name__, str(e)[:120])
