import json, sitelib, site_html
d = sitelib.build_data()
try:
    news = json.load(open('news.json', encoding='utf-8'))
except Exception:
    news = []
open('index.html','w',encoding='utf-8').write(site_html.render(d, news))
print('written', len(json.dumps(d, ensure_ascii=False)), 'bytes data, news', len(news))
