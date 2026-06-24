import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()
    print("INDEX.HTML SRC:")
    for match in re.findall(r'src=["\'](.*?)["\']', text):
        print('  ', match)
    print("INDEX.HTML URL:")
    for match in re.findall(r'url\(["\']?(.*?)["\']?\)', text):
        print('  ', match)

with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()
    print("\nAPP.JS Strings with extensions:")
    for match in re.findall(r'["\'](.*?\.jpg|.*?\.png|.*?\.svg|.*?\.mp4)["\']', text):
        print('  ', match)

with open('style.css', 'r', encoding='utf-8') as f:
    text = f.read()
    print("\nSTYLE.CSS URL:")
    for match in re.findall(r'url\(["\']?(.*?)["\']?\)', text):
        print('  ', match)
