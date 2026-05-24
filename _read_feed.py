import urllib.request, re, html, sys
url = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8001/feed/MP_WXS_FEATURED_ARTICLES.md'
t = urllib.request.urlopen(url).read().decode('utf-8')
for i, e in enumerate(re.findall(r'<entry>(.*?)</entry>', t, re.S), 1):
    title = html.unescape(re.search(r'<title>([^<]+)</title>', e).group(1))
    link = re.search(r'<link href="([^"]+)"', e).group(1)
    author = html.unescape(re.search(r'<author>([^<]+)</author>', e).group(1))
    upd = re.search(r'<updated>([^<]+)</updated>', e).group(1)
    body = html.unescape(re.search(r'<content:encoded>(.*?)</content:encoded>', e, re.S).group(1))
    print(f"=== [{i}] {title} ===")
    print(f"AUTHOR: {author}")
    print(f"UPDATED: {upd}")
    print(f"URL: {link}")
    print("---BODY---")
    print(body)
    print()
