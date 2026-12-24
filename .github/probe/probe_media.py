import re, time, html, requests
UA = "HourlyWageSurveyBot/1.0 (+https://github.com/knoro-hue/HourlyWageSurvey)"
S = requests.Session(); S.headers["User-Agent"] = UA
def text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))
def get(u):
    time.sleep(3)
    try:
        r = S.get(u, timeout=25, allow_redirects=True); return r
    except Exception as e:
        print("ERR", u, type(e).__name__); return None
def prohibited(u, n=2200):
    r = get(u)
    if not r: return
    print(" terms", r.status_code, r.url)
    t = text(r.text)
    i = t.find("禁止事項")
    if i < 0: i = t.find("禁止")
    print("  ...", t[i:i+n] if i >= 0 else "(禁止事項なし)")
    for w in ["スクレイピング", "クローラ", "ロボット", "自動的", "機械的", "大量"]:
        for m in list(re.finditer(w, t))[:2]:
            print(f"  [{w}]", t[max(0, m.start()-120): m.end()+120])
print("##### スタンバイ robots"); r = get("https://jp.stanby.com/robots.txt"); print(r.text[:2900] if r else "")
r = get("https://jp.stanby.com/search?q=%E5%AE%B6%E9%9B%BB&l=%E5%A4%A7%E9%98%AA%E5%B8%82%E6%B5%AA%E9%80%9F%E5%8C%BA")
if r: print("search", r.status_code, len(r.text), r.url, "時給" in r.text, len(re.findall("時給", r.text)))
r = get("https://jp.stanby.com/r_%E5%A4%A7%E9%98%AA%E5%B8%82%E6%B5%AA%E9%80%9F%E5%8C%BA_%E3%82%A2%E3%83%AB%E3%83%90%E3%82%A4%E3%83%88")
if r: print("search2", r.status_code, len(r.text), r.url, len(re.findall("時給", r.text)))
prohibited("https://jp.stanby.com/about/terms")
print("\n##### タウンワーク")
r = get("https://townwork.net/"); print("top", r.status_code if r else None, r.url if r else "", text(r.text)[:300] if r else "")
r = get("https://townwork.net/osaka/"); print("osaka", r.status_code if r else None, r.url if r else "", len(r.text) if r else 0)
for u in ["https://townwork.net/terms/", "https://townwork.net/kiyaku/", "https://www.recruit.co.jp/terms/"]:
    prohibited(u, 1500)
print("\n##### マッハバイト")
r = get("https://machbaito.jp/search/area/27"); print("area", r.status_code if r else None, r.url if r else "", len(re.findall("時給", r.text)) if r else 0)
prohibited("https://machbaito.jp/information/terms_of_service")
print("\n##### ハローワーク")
r = get("https://www.hellowork.mhlw.go.jp/robots.txt"); print("robots", r.status_code if r else None, (r.text[:300] if r else ""))
for u in ["https://www.hellowork.mhlw.go.jp/info/terms.html", "https://www.hellowork.mhlw.go.jp/info/riyokiyaku.html", "https://www.hellowork.mhlw.go.jp/info/api_guide.html"]:
    prohibited(u, 1500)
r = get("https://www.hellowork.mhlw.go.jp/"); 
if r:
    for href, lab in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>([^<]{0,30}(?:規約|ご利用|API|提供)[^<]{0,20})<', r.text)[:10]: print(" link", lab.strip(), href)
print("\n##### シフトワークス")
r = get("https://shiftworks.jp/"); print("top", r.status_code if r else None, r.url if r else "", (r.text[:200] if r else ""))
