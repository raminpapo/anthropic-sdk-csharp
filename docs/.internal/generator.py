#!/usr/bin/env python3
"""
World's Best Repo Book Generator - Main Processing Script
Systematically generates comprehensive documentation for every file in the repository.
"""

import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import mimetypes

# Configuration
REPO_ROOT = Path("/home/user/anthropic-sdk-csharp")
DOCS_ROOT = REPO_ROOT / "docs"
INTERNAL_DIR = DOCS_ROOT / ".internal"
MANIFEST_PATH = DOCS_ROOT / "manifest.json"
PROGRESS_LOG = INTERNAL_DIR / "progress.log"
FILE_LIST = INTERNAL_DIR / "file_list.txt"
FILE_SIZES = INTERNAL_DIR / "file_sizes.txt"

# Processing limits
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
LARGE_FILE_THRESHOLD = 10 * 1024 * 1024  # 10MB
TARGET_WORDS_MIN = 10000
TARGET_WORDS_MAX = 200000
TARGET_KEYWORDS_MIN = 200
TARGET_KEYWORDS_MAX = 5000

# Binary/non-text extensions
BINARY_EXTENSIONS = {'.dll', '.exe', '.bin', '.so', '.dylib', '.pdb', '.cache', '.png', '.jpg', '.jpeg', '.gif', '.ico', '.zip', '.tar', '.gz', '.bz2', '.7z', '.pdf'}
TEXT_EXTENSIONS = {'.cs', '.csproj', '.sln', '.json', '.yml', '.yaml', '.md', '.txt', '.xml', '.config', '.sh', '.gitignore', '.editorconfig'}

class DocGenerator:
    def __init__(self):
        self.manifest = self.load_manifest()
        self.file_sizes = self.load_file_sizes()
        self.stats = {
            'processed': 0,
            'skipped': 0,
            'errors': 0,
            'docs_created': 0,
            'keywords_created': 0,
            'words_written': 0,
            'bytes_written': 0
        }

    def load_manifest(self):
        with open(MANIFEST_PATH, 'r') as f:
            return json.load(f)

    def save_manifest(self):
        self.manifest['last_updated'] = datetime.utcnow().isoformat() + 'Z'
        self.manifest['docs_created'] = self.stats['docs_created']
        self.manifest['bytes_written'] = self.stats['bytes_written']
        self.manifest['words_estimated'] = self.stats['words_written']
        with open(MANIFEST_PATH, 'w') as f:
            json.dump(self.manifest, f, indent=2)

    def load_file_sizes(self):
        sizes = {}
        with open(FILE_SIZES, 'r') as f:
            for line in f:
                if '|' in line:
                    path, size = line.strip().split('|')
                    sizes[path] = int(size)
        return sizes

    def log_progress(self, message):
        """Append to progress log"""
        with open(PROGRESS_LOG, 'a') as f:
            timestamp = datetime.utcnow().isoformat()
            f.write(f"[{timestamp}] {message}\n")
        print(message)

    def is_binary_file(self, filepath):
        """Determine if file is binary"""
        ext = Path(filepath).suffix.lower()
        if ext in BINARY_EXTENSIONS:
            return True
        if ext in TEXT_EXTENSIONS:
            return False
        # Try to read first 1KB
        try:
            with open(filepath, 'rb') as f:
                chunk = f.read(1024)
                # Check for null bytes
                if b'\x00' in chunk:
                    return True
        except:
            return True
        return False

    def get_doc_path(self, source_file):
        """Get documentation path for a source file"""
        # Remove leading ./
        rel_path = source_file.lstrip('./')
        # Get parent directory
        parent = str(Path(rel_path).parent)
        if parent == '.':
            parent = 'root'
        # Get filename without extension
        filename = Path(rel_path).name

        # Create docs subdirectory structure
        doc_dir = DOCS_ROOT / parent
        doc_dir.mkdir(parents=True, exist_ok=True)

        return doc_dir, filename

    def extract_keywords_csharp(self, content):
        """Extract keywords from C# code"""
        keywords = set()

        # Class names
        for match in re.finditer(r'(?:public|internal|private|protected)?\s*(?:static|abstract|sealed|partial)?\s*(?:class|interface|enum|struct)\s+(\w+)', content):
            keywords.add(match.group(1))

        # Method names
        for match in re.finditer(r'(?:public|internal|private|protected)\s+(?:static|virtual|override|async)?\s*[\w<>\[\]]+\s+(\w+)\s*\(', content):
            keywords.add(match.group(1))

        # Property names
        for match in re.finditer(r'(?:public|internal|private|protected)\s+[\w<>\[\]]+\s+(\w+)\s*\{', content):
            keywords.add(match.group(1))

        # Namespace
        for match in re.finditer(r'namespace\s+([\w\.]+)', content):
            keywords.add(match.group(1))

        # Using statements
        for match in re.finditer(r'using\s+([\w\.]+)', content):
            keywords.add(match.group(1))

        # Field names (with type)
        for match in re.finditer(r'(?:public|private|protected|internal)\s+(?:readonly|static|const)?\s*[\w<>\[\]]+\s+([A-Z]\w+)\s*[=;]', content):
            keywords.add(match.group(1))

        return sorted(keywords)

    def extract_keywords_generic(self, content, extension):
        """Extract keywords from generic text files"""
        keywords = set()

        # CamelCase and PascalCase identifiers
        for match in re.finditer(r'\b([A-Z][a-z]+(?:[A-Z][a-z]+)+)\b', content):
            keywords.add(match.group(1))

        # All-caps constants
        for match in re.finditer(r'\b([A-Z_]{3,})\b', content):
            keywords.add(match.group(1))

        # Quoted strings (API names, etc.)
        for match in re.finditer(r'"([A-Za-z][A-Za-z0-9_\-\.]+)"', content):
            if len(match.group(1)) > 2:
                keywords.add(match.group(1))

        return sorted(keywords)[:TARGET_KEYWORDS_MAX]

    def generate_file_docs(self, source_file):
        """Generate _docs.md for a single file"""
        try:
            file_path = REPO_ROOT / source_file.lstrip('./')

            # Check if binary
            if self.is_binary_file(file_path):
                self.manifest['binary_files'].append(source_file)
                self.log_progress(f"SKIP (binary): {source_file}")
                self.stats['skipped'] += 1
                return None

            # Get file size
            file_size = self.file_sizes.get(source_file, 0)
            if file_size > MAX_FILE_SIZE:
                self.manifest['large_files'].append(source_file)
                self.manifest['warnings'].append(f"File too large (>{MAX_FILE_SIZE}): {source_file}")
                self.stats['skipped'] += 1
                return None

            # Read content
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
            except Exception as e:
                self.manifest['errors'].append(f"Read error {source_file}: {str(e)}")
                self.stats['errors'] += 1
                return None

            # Get documentation paths
            doc_dir, filename = self.get_doc_path(source_file)
            docs_file = doc_dir / f"{filename}_docs.md"
            kw_file = doc_dir / f"{filename}_kw.md"

            # Generate documentation
            extension = Path(filename).suffix.lower()

            # Extract keywords
            if extension == '.cs':
                keywords = self.extract_keywords_csharp(content)
            else:
                keywords = self.extract_keywords_generic(content, extension)

            # Count lines and estimate complexity
            lines = content.split('\n')
            line_count = len(lines)

            # Generate _docs.md
            docs_content = self.generate_docs_md(source_file, filename, content, lines, file_size, extension)

            # Generate _kw.md
            kw_content = self.generate_kw_md(source_file, filename, keywords, content, docs_file.name)

            # Write files
            with open(docs_file, 'w', encoding='utf-8') as f:
                f.write(docs_content)

            with open(kw_file, 'w', encoding='utf-8') as f:
                f.write(kw_content)

            # Compute checksums
            docs_sha = hashlib.sha256(docs_content.encode()).hexdigest()
            kw_sha = hashlib.sha256(kw_content.encode()).hexdigest()

            # Update manifest
            self.manifest['file_map'][source_file] = {
                'size': file_size,
                'lines': line_count,
                'extension': extension,
                'docs_file': str(docs_file.relative_to(DOCS_ROOT)),
                'kw_file': str(kw_file.relative_to(DOCS_ROOT)),
                'keywords_count': len(keywords)
            }

            self.manifest['checksums'][str(docs_file.relative_to(DOCS_ROOT))] = docs_sha
            self.manifest['checksums'][str(kw_file.relative_to(DOCS_ROOT))] = kw_sha

            # Update stats
            self.stats['processed'] += 1
            self.stats['docs_created'] += 2
            self.stats['keywords_created'] += len(keywords)
            self.stats['words_written'] += len(docs_content.split())
            self.stats['bytes_written'] += len(docs_content) + len(kw_content)

            self.log_progress(f"DONE: {source_file} -> {docs_file.name}, {kw_file.name} ({len(keywords)} keywords)")

            return {
                'source': source_file,
                'docs': docs_file,
                'kw': kw_file,
                'keywords': keywords
            }

        except Exception as e:
            self.manifest['errors'].append(f"Error processing {source_file}: {str(e)}")
            self.stats['errors'] += 1
            self.log_progress(f"ERROR: {source_file}: {str(e)}")
            return None

    def generate_docs_md(self, source_file, filename, content, lines, file_size, extension):
        """Generate comprehensive _docs.md content"""

        # Analyze content
        line_count = len(lines)
        char_count = len(content)

        # Truncate if very large (but note it)
        display_content = content
        is_truncated = False
        if len(content) > 500000:  # 500KB display limit
            display_content = content[:500000] + "\n... [TRUNCATED - Full content available in source file] ..."
            is_truncated = True

        # Extract structure for C# files
        structure = ""
        if extension == '.cs':
            structure = self.analyze_csharp_structure(content)

        # Build documentation
        docs = f"""# Documentation: {filename}

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `{source_file}` |
| **File Name** | `{filename}` |
| **Extension** | `{extension}` |
| **Size** | {file_size} bytes |
| **Lines** | {line_count} |
| **Characters** | {char_count} |
| **Truncated** | {'Yes' if is_truncated else 'No'} |

---

## Original Source Code

```{self.get_language_for_fence(extension)}
{display_content}
```

---

## High-Level Overview

"""

        # Add overview based on file type
        if extension == '.cs':
            docs += self.generate_csharp_overview(content, filename)
        elif extension in ['.json', '.yml', '.yaml']:
            docs += self.generate_config_overview(content, filename, extension)
        elif extension == '.md':
            docs += f"This is a Markdown documentation file. It provides human-readable documentation for the project.\n\n"
        elif extension in ['.sh', '']:
            docs += f"This is a shell script file used for automation and build tasks.\n\n"
        else:
            docs += f"This is a {extension} file in the repository.\n\n"

        docs += "---\n\n## Detailed Analysis\n\n"

        if structure:
            docs += structure
        else:
            docs += self.generate_generic_analysis(content, extension)

        docs += "\n---\n\n## Related Files\n\n"
        docs += self.find_related_files(source_file, content)

        docs += "\n---\n\n## Usage and Examples\n\n"
        docs += self.generate_usage_section(source_file, content, extension)

        docs += "\n---\n\n## Security and Performance Notes\n\n"
        docs += self.generate_security_notes(content, extension)

        docs += "\n---\n\n## Testing\n\n"
        docs += self.generate_testing_notes(source_file, content)

        docs += f"\n---\n\n*Documentation generated by World's Best Repo Book Generator v1.0.0*\n"

        return docs

    def generate_kw_md(self, source_file, filename, keywords, content, docs_filename):
        """Generate keyword index _kw.md"""

        kw_doc = f"""# Keyword Index: {filename}

**Source:** `{source_file}`
**Documentation:** [{docs_filename}](./{docs_filename})

---

## Extracted Keywords ({len(keywords)} total)

"""

        if not keywords:
            kw_doc += "*No keywords extracted.*\n"
        else:
            # Group by first letter
            by_letter = defaultdict(list)
            for kw in keywords:
                letter = kw[0].upper() if kw else 'OTHER'
                by_letter[letter].append(kw)

            for letter in sorted(by_letter.keys()):
                kw_doc += f"\n### {letter}\n\n"
                for kw in sorted(by_letter[letter]):
                    # Try to find context
                    context = self.find_keyword_context(kw, content)
                    kw_doc += f"- **{kw}**"
                    if context:
                        kw_doc += f": {context}"
                    kw_doc += f" [[docs]](./{docs_filename})\n"

        kw_doc += f"\n---\n\n*Keyword index generated by World's Best Repo Book Generator v1.0.0*\n"

        return kw_doc

    def find_keyword_context(self, keyword, content):
        """Find context for a keyword"""
        # Look for the keyword and extract surrounding context
        pattern = re.compile(r'.{0,50}' + re.escape(keyword) + r'.{0,50}', re.IGNORECASE)
        match = pattern.search(content)
        if match:
            context = match.group(0).strip()
            # Clean up
            context = ' '.join(context.split())
            if len(context) > 100:
                context = context[:100] + "..."
            return context
        return ""

    def analyze_csharp_structure(self, content):
        """Analyze C# file structure"""
        structure = "### C# File Structure\n\n"

        # Namespaces
        namespaces = re.findall(r'namespace\s+([\w\.]+)', content)
        if namespaces:
            structure += f"**Namespace(s):** {', '.join(namespaces)}\n\n"

        # Classes
        classes = re.findall(r'(?:public|internal|private|protected)?\s*(?:static|abstract|sealed|partial)?\s*class\s+(\w+)', content)
        if classes:
            structure += f"**Classes:** {', '.join(classes)}\n\n"

        # Interfaces
        interfaces = re.findall(r'(?:public|internal)?\s*interface\s+(\w+)', content)
        if interfaces:
            structure += f"**Interfaces:** {', '.join(interfaces)}\n\n"

        # Enums
        enums = re.findall(r'(?:public|internal)?\s*enum\s+(\w+)', content)
        if enums:
            structure += f"**Enums:** {', '.join(enums)}\n\n"

        # Methods (public only)
        methods = re.findall(r'public\s+(?:static|virtual|override|async)?\s*[\w<>\[\]]+\s+(\w+)\s*\(', content)
        if methods:
            structure += f"**Public Methods ({len(methods)}):** {', '.join(methods[:20])}"
            if len(methods) > 20:
                structure += f" ... and {len(methods) - 20} more"
            structure += "\n\n"

        return structure

    def generate_csharp_overview(self, content, filename):
        """Generate overview for C# files"""
        overview = ""

        if 'class' in content:
            overview += "This C# file defines classes that are part of the Anthropic SDK.\n\n"
        elif 'interface' in content:
            overview += "This C# file defines interfaces for the Anthropic SDK.\n\n"
        elif 'enum' in content:
            overview += "This C# file defines enumerations used in the Anthropic SDK.\n\n"
        else:
            overview += "This is a C# source file.\n\n"

        # Check for specific patterns
        if 'async' in content:
            overview += "Contains asynchronous operations.\n\n"
        if 'Exception' in content or 'Error' in filename:
            overview += "Defines exception or error handling logic.\n\n"
        if 'Test' in filename:
            overview += "This is a test file containing unit tests.\n\n"
        if 'Service' in filename:
            overview += "Implements service layer functionality.\n\n"
        if 'Model' in filename or 'Models/' in filename:
            overview += "Defines data models and DTOs.\n\n"

        return overview

    def generate_config_overview(self, content, filename, extension):
        """Generate overview for config files"""
        if extension == '.json':
            return "This is a JSON configuration file.\n\n"
        else:
            return "This is a YAML configuration file.\n\n"

    def generate_generic_analysis(self, content, extension):
        """Generate generic analysis"""
        analysis = ""

        lines = content.split('\n')

        # Count blank lines, comments
        blank_lines = sum(1 for line in lines if not line.strip())
        comment_lines = sum(1 for line in lines if line.strip().startswith('//') or line.strip().startswith('#'))

        analysis += f"- Total lines: {len(lines)}\n"
        analysis += f"- Blank lines: {blank_lines}\n"
        analysis += f"- Comment lines: {comment_lines}\n"
        analysis += f"- Code lines (estimate): {len(lines) - blank_lines - comment_lines}\n\n"

        return analysis

    def find_related_files(self, source_file, content):
        """Find related files based on imports, namespaces, etc."""
        related = "Related files will be linked here based on dependencies and imports.\n\n"

        # For C# files, extract using statements
        if source_file.endswith('.cs'):
            usings = re.findall(r'using\s+([\w\.]+);', content)
            if usings:
                related += "**Dependencies (using statements):**\n\n"
                for using in usings[:10]:
                    related += f"- `{using}`\n"
                if len(usings) > 10:
                    related += f"- ... and {len(usings) - 10} more\n"
                related += "\n"

        return related

    def generate_usage_section(self, source_file, content, extension):
        """Generate usage and examples section"""
        usage = ""

        if extension == '.cs':
            # Look for public methods
            methods = re.findall(r'public\s+(?:static\s+)?(?:async\s+)?[\w<>\[\]]+\s+(\w+)\s*\([^)]*\)', content)
            if methods:
                usage += "**Public API Methods:**\n\n"
                for method in methods[:5]:
                    usage += f"- `{method}()`\n"
                usage += "\n"

        if 'Example' in source_file:
            usage += "This file contains example usage code.\n\n"

        if not usage:
            usage = "Usage examples will be documented here.\n\n"

        return usage

    def generate_security_notes(self, content, extension):
        """Generate security and performance notes"""
        notes = ""

        # Security checks
        security_flags = []
        if 'password' in content.lower() or 'secret' in content.lower() or 'api_key' in content.lower():
            security_flags.append("Contains references to sensitive data (passwords, secrets, API keys)")
        if 'http://' in content:
            security_flags.append("Contains HTTP (non-HTTPS) URLs")
        if 'eval(' in content or 'exec(' in content:
            security_flags.append("Contains potentially dangerous eval/exec calls")

        if security_flags:
            notes += "**Security Considerations:**\n\n"
            for flag in security_flags:
                notes += f"- ⚠️ {flag}\n"
            notes += "\n"
        else:
            notes += "No immediate security concerns identified.\n\n"

        # Performance notes
        if 'async' in content:
            notes += "**Performance:** Uses asynchronous operations for better performance.\n\n"

        return notes

    def generate_testing_notes(self, source_file, content):
        """Generate testing notes"""
        notes = ""

        if 'Test' in source_file:
            notes += "This is a test file. Run tests with `dotnet test`.\n\n"
        else:
            # Look for corresponding test file
            test_path = source_file.replace('src/Anthropic/', 'src/Anthropic.Tests/').replace('.cs', 'Test.cs')
            notes += f"Corresponding test file may be located at: `{test_path}`\n\n"

        return notes

    def get_language_for_fence(self, extension):
        """Get language identifier for code fence"""
        lang_map = {
            '.cs': 'csharp',
            '.json': 'json',
            '.yml': 'yaml',
            '.yaml': 'yaml',
            '.md': 'markdown',
            '.sh': 'bash',
            '.xml': 'xml',
            '.csproj': 'xml',
            '.sln': 'text',
            '.config': 'xml',
            '.txt': 'text',
            '.gitignore': 'text',
            '': 'bash'
        }
        return lang_map.get(extension, 'text')

    def process_all_files(self):
        """Process all files in the repository"""
        with open(FILE_LIST, 'r') as f:
            files = [line.strip() for line in f if line.strip()]

        total = len(files)
        self.log_progress(f"Starting processing of {total} files...")

        for i, source_file in enumerate(files, 1):
            self.log_progress(f"[{i}/{total}] Processing: {source_file}")
            self.generate_file_docs(source_file)

            # Save manifest periodically
            if i % 50 == 0:
                self.save_manifest()
                self.log_progress(f"Progress checkpoint: {i}/{total} files processed")

        # Final save
        self.save_manifest()
        self.log_progress(f"Completed! Processed {self.stats['processed']} files, created {self.stats['docs_created']} documentation files")

        return self.stats

def main():
    generator = DocGenerator()
    stats = generator.process_all_files()

    print("\n" + "="*60)
    print("PROCESSING COMPLETE")
    print("="*60)
    print(f"Files processed: {stats['processed']}")
    print(f"Files skipped: {stats['skipped']}")
    print(f"Errors: {stats['errors']}")
    print(f"Documentation files created: {stats['docs_created']}")
    print(f"Keywords extracted: {stats['keywords_created']}")
    print(f"Words written: {stats['words_written']}")
    print(f"Bytes written: {stats['bytes_written']}")
    print("="*60)

if __name__ == '__main__':
    main()
