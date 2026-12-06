import sys, re, html

def extract(path):
    with open(path, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    paras = re.findall(r'<p[^>]*>(.*?)</p>', content, re.S)
    out = []
    for p in paras:
        text = re.sub(r'<[^>]+>', '', p)
        text = html.unescape(text).strip()
        if len(text) > 20:
            out.append(text)
    return out

if __name__ == '__main__':
    for path in sys.argv[1:]:
        print(f"===== {path} =====")
        for t in extract(path):
            print(t)
        print()
