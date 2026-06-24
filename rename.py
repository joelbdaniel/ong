import os, re

# Directory containing the images
al_dir = 'al'
files = os.listdir(al_dir)
new_images = []

for i, f in enumerate(files, start=1):
    # Only process files
    if not os.path.isfile(os.path.join(al_dir, f)): continue
    ext = os.path.splitext(f)[1]
    new_name = f'scatter{i}{ext}'
    os.rename(os.path.join(al_dir, f), os.path.join(al_dir, new_name))
    new_images.append(new_name)

# Read app.js
with open('app.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Build the new JS array string
new_arr = ',\n        '.join([f'"{name}"' for name in new_images])
replacement = f'const images = [\n        {new_arr}\n    ];'

# Replace the array in app.js
content = re.sub(r'const images = \[[^\]]+\];', replacement, content, flags=re.DOTALL)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully renamed images and updated app.js")
