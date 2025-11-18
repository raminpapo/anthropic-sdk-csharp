#!/usr/bin/env python3
"""Update manifest with final statistics"""

import json
from pathlib import Path
from datetime import datetime

DOCS_ROOT = Path("/home/user/anthropic-sdk-csharp/docs")
MANIFEST_PATH = DOCS_ROOT / "manifest.json"

# Load manifest
with open(MANIFEST_PATH, 'r') as f:
    manifest = json.load(f)

# Update final stats
manifest['processing_status'] = 'completed'
manifest['generation_completed'] = datetime.utcnow().isoformat() + 'Z'
manifest['last_updated'] = datetime.utcnow().isoformat() + 'Z'

# Count docs files
import os
markdown_count = 0
total_files = 0
total_bytes = 0

for root, dirs, files in os.walk(DOCS_ROOT):
    if '.internal' in root:
        continue
    for file in files:
        total_files += 1
        if file.endswith('.md'):
            markdown_count += 1
        filepath = Path(root) / file
        try:
            total_bytes += filepath.stat().st_size
        except:
            pass

manifest['total_doc_files'] = total_files
manifest['markdown_files'] = markdown_count
manifest['total_doc_bytes'] = total_bytes

# Save
with open(MANIFEST_PATH, 'w') as f:
    json.dump(manifest, f, indent=2)

print(f"Manifest updated:")
print(f"- Total doc files: {total_files}")
print(f"- Markdown files: {markdown_count}")
print(f"- Total bytes: {total_bytes:,}")
