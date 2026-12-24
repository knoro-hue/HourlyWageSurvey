import re, time, html, urllib.parse, requests
UA = "HourlyWageSurveyBot/1.0 (+https://github.com/knoro-hue/HourlyWageSurvey)"
S = requests.Session(); S.headers["User-Agent"] = UA
SITES = {
  "バイトル": "https://www.baitoru.com",
  "求人ボックス": "https://xn--pckua2a7gp15o89zb.com",
  "スタンバイ": "https://jp.stanby.com",
  "シフトワークス": "https://shiftworks.jp",
  "ジョブアイデム": "https://www.jobaidem.com",
  "マッハバイト": "https://machbaito.jp",
  "タウンワーク": "https://townwork.net",
  "フロムエーナビ": "https://www.froma.com",
  "ハローワーク": "https://www.hellowork.mhlw.go.jp",
  "モッピーバイト": "https://baito.moppy.jp",
  "ギガバイト": "https://gigabaito.com",
}
KW = ["自動", "ロボット", "クローラ", "スクレイピング", "機械的", "プログラム", "収集", "API"]
def text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))
for name, base in SITES.items():
    print(f"\n##### {name} {base}")
    try:
        r = S.get(base + "/robots.txt", timeout=25); print("robots", r.status_code, len(r.text))
        if r.ok and "html" not in r.headers.get("content-type", ""):
            grp, cur = [], False
            for ln in r.text.splitlines():
                l = ln.strip()
                if l.lower().startswith("user-agent"):
                    cur = l.split(":", 1)[1].strip() == "*"
                elif cur and re.match(r"(?i)(dis)?allow", l):
                    grp.append(l)
            print("  UA* rules:", len(grp)); [print("   ", g) for g in grp[:40]]
        time.sleep(3)
        h = S.get(base + "/", timeout=25); print("top", h.status_code, len(h.text), "challenge" if re.search(r"(?i)captcha|challenge-platform|Just a moment|Access Denied", h.text) else "")
        links = re.findall(r'<a[^>]+href="([^"]+)"[^>]*>([^<]{0,40}規約[^<]{0,20})<', h.text)
        seen = set()
        for href, label in links[:3]:
            u = urllib.parse.urljoin(base + "/", href)
            if u in seen: continue
            seen.add(u); time.sleep(3)
            k = S.get(u, timeout=25); print(" terms", k.status_code, label.strip(), u)
            if k.ok:
                t = text(k.text)
                for w in KW:
                    for m in list(re.finditer(w, t))[:2]:
                        print(f"   [{w}]", t[max(0, m.start()-90): m.end()+90])
    except Exception as e:
        print("ERR", type(e).__name__, str(e)[:150])
    time.sleep(3)
