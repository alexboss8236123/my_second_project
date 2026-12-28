import re, os

base = open(r'D:\domainextractor\backup.txt').read().strip()
apps = [a.strip() for a in open(r'D:\domainextractor\applist.txt') if a.strip()]

domains = set()
for root, _, files in os.walk(base):
    for f in files:
        if f.lower() in ('manifest.plist', 'manifest.db'):
            path = os.path.join(root, f)
            try:
                data = open(path, 'rb').read()
            except Exception:
                continue
            folder = os.path.basename(root)
            text = data.decode('latin-1')
            for app in apps:
                for m in re.finditer(r'[A-Za-z0-9][A-Za-z0-9.\-]*' + re.escape(app) + r'[A-Za-z0-9.\-]*', text, re.IGNORECASE):
                    token = m.group(0).strip('.-')
                    if len(token) > len(app):
                        domains.add((folder, token))

out = r'D:\domainextractor\domainoutput.txt'
# group by folder
by_folder = {}
for folder, d in domains:
    by_folder.setdefault(folder, set()).add(d)

with open(out, 'w', encoding='utf-8') as fh:
    for folder in sorted(by_folder):
        fh.write(folder + ':\n')
        for d in sorted(by_folder[folder]):
            fh.write(d + '\n')
        fh.write('-' * 60 + '\n')
print('count', len(domains))
