# Lokale Kopien aktualisieren. Kein automatischer ChatGPT-Upload.
import json, shutil
from pathlib import Path
root = Path(__file__).resolve().parents[1]
mapping = json.loads((root/'scripts/upload_mapping.json').read_text(encoding='utf-8'))
target = root/'09_ChatGPT_Upload'
target.mkdir(exist_ok=True)
for source, name in mapping.items():
    shutil.copyfile(root/source, target/name)
print(f'{len(mapping)} Upload-Kopien aktualisiert.')
