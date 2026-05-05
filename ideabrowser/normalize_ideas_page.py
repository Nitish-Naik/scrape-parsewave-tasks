#!/usr/bin/env python3
import re
from pathlib import Path

SRC = Path('ideabrowser/ideabrowser/ideas_page_wise/1.md')
BACKUP = SRC.with_suffix('.md.bak')

text = SRC.read_text(encoding='utf-8')
# Replace escaped newline markers with real paragraph breaks
text = re.sub(r'\\n\\n', '\n\n', text)
text = re.sub(r'\\n', '\n\n', text)
# Remove remaining literal backslashes that are not in code fences
text = text.replace('\\', '')
# Unescape single quotes
text = text.replace("\\'", "'")
# Normalize Idea headings to level 2
text = re.sub(r'(?m)^###\s*Idea\s*(\d+)', r'## Idea \1', text)

# Split into blocks by '## Idea N'
parts = re.split(r'(?m)(^## Idea \d+)', text)
if parts[0].strip() == '':
    parts = parts[1:]

out_blocks = []
for i in range(0, len(parts), 2):
    heading = parts[i].rstrip()  # e.g., '## Idea 1'
    content = parts[i+1] if i+1 < len(parts) else ''
    # Preserve original leading newlines after heading
    # Ensure there is exactly one blank line after heading
    content = re.sub(r'\A\s*', '\n', content, flags=re.M)

    # Split content into lines for inspection
    lines = content.splitlines()
    # find first non-empty line index
    j = 0
    while j < len(lines) and lines[j].strip() == '':
        j += 1
    insert_desc_at = None
    # If next non-empty line is a bold title, keep it and insert Description after it
    if j < len(lines) and lines[j].strip().startswith('**') and lines[j].strip().endswith('**'):
        # find index after title
        k = j + 1
        while k < len(lines) and lines[k].strip() == '':
            k += 1
        if k < len(lines) and lines[k].strip().lower().startswith('### description'):
            # already has Description
            pass
        else:
            insert_desc_at = k
    else:
        # No bold title; check if next non-empty line is '### Description'
        if j < len(lines) and lines[j].strip().lower().startswith('### description'):
            pass
        else:
            insert_desc_at = j

    if insert_desc_at is not None:
        # Insert '### Description' with a blank line following
        lines.insert(insert_desc_at, '')
        lines.insert(insert_desc_at+1, '### Description')
        lines.insert(insert_desc_at+2, '')

    new_content = '\n'.join(lines)
    # Normalize any sequence of 3+ newlines down to exactly 2 (one blank line)
    new_content = re.sub(r'\n{3,}', '\n\n', new_content)
    # Trim trailing spaces on lines
    new_content = '\n'.join([ln.rstrip() for ln in new_content.splitlines()])
    block_text = heading + '\n' + new_content
    out_blocks.append(block_text)

clean = '\n'.join(out_blocks)
# Final pass: ensure exactly one blank line between paragraphs and files start has no leading blank
clean = re.sub(r'\n{3,}', '\n\n', clean)
clean = clean.lstrip('\n')

# Backup original
SRC.rename(BACKUP)
SRC.write_text(clean, encoding='utf-8')
print(f'Wrote cleaned file to {SRC} (backup at {BACKUP})')
