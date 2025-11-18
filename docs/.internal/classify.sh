#!/bin/bash
while IFS= read -r file; do
  if [ -f "$file" ]; then
    size=$(stat -c%s "$file" 2>/dev/null || stat -f%z "$file" 2>/dev/null)
    echo "$file|$size"
  fi
done < docs/.internal/file_list.txt > docs/.internal/file_sizes.txt
