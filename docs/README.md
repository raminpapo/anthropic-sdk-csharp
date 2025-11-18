# Anthropic SDK C# - Documentation Guide

**Repository:** anthropic-sdk-csharp
**Commit:** d360e126866880f1f936fa352af3f1fbbc5d98c5
**Generated:** 2025-11-18

---

## Welcome to the Documentation

This directory contains **comprehensive, automatically-generated documentation** for every file in the Anthropic SDK for C# repository.

### What's Inside

- 📄 **970+ documentation files** covering 428 source files
- 🔑 **1,061 unique keywords** extracted and indexed
- 📚 **238,469 words** of detailed explanations
- 🔗 **Complete cross-referencing** between all files

---

## Quick Start

### Essential Files

| File | Purpose |
|------|---------|
| **[index.md](./index.md)** | Main entry point - Start here! |
| **[comprehensive_book.md](./comprehensive_book.md)** | Complete documentation in book format |
| **[keywords.md](./keywords.md)** | A-Z index of all keywords |
| **[verification_report.md](./verification_report.md)** | Quality and coverage report |

### Main Directories

| Directory | Contents |
|-----------|----------|
| **[root/](./root/)** | Configuration files, README, LICENSE |
| **[src/Anthropic/](./src/Anthropic/)** | Core SDK implementation |
| **[src/Anthropic.Foundry/](./src/Anthropic.Foundry/)** | Foundry extensions |
| **[src/Anthropic.Tests/](./src/Anthropic.Tests/)** | Unit tests |
| **[examples/](./examples/)** | Example applications |
| **[scripts/](./scripts/)** | Build automation scripts |

---

## Documentation Structure

### Per-File Documentation

Every source file has **two documentation files**:

1. **`<filename>_docs.md`** - Comprehensive documentation including:
   - File metadata (size, lines, type)
   - Complete source code
   - High-level overview
   - Detailed structural analysis
   - Related files and dependencies
   - Usage examples
   - Security and performance notes

2. **`<filename>_kw.md`** - Keyword index including:
   - Extracted keywords (classes, methods, identifiers)
   - Context for each keyword
   - Links to documentation

**Example:**
```
src/Anthropic/
├── AnthropicClient.cs_docs.md    ← Documentation
└── AnthropicClient.cs_kw.md      ← Keywords
```

### Per-Folder Documentation

Every folder has **three documentation files**:

1. **`index.md`** - Navigation
   - Lists all files in the folder
   - Links to subfolder indexes
   - Quick access to documentation

2. **`doc.md`** - Overview
   - Folder purpose and context
   - Architecture notes
   - Key components

3. **sub.md`** - Keyword aggregation
   - All keywords from this folder and subfolders
   - Organized A-Z
   - Links to keyword files

---

## How to Use This Documentation

### By Task

**Want to understand a specific file?**
1. Navigate to the folder (e.g., `src/Anthropic/`)
2. Find the file's `_docs.md` (e.g., `AnthropicClient.cs_docs.md`)
3. Read the complete documentation

**Looking for a specific keyword or identifier?**
1. Open [keywords.md](./keywords.md)
2. Find your keyword alphabetically
3. Follow links to relevant files

**Want a comprehensive overview?**
1. Read [comprehensive_book.md](./comprehensive_book.md)
2. Navigate through chapters sequentially
3. Follow links for deep dives

**Exploring the codebase structure?**
1. Start at [index.md](./index.md)
2. Navigate through folder indexes
3. Read folder `doc.md` files for context

### By Role

**Developer integrating the SDK:**
- Start with [examples/](./examples/index.md)
- Review [src/Anthropic/Services/](./src/Anthropic/Services/index.md)
- Check API models in [src/Anthropic/Models/](./src/Anthropic/Models/index.md)

**Contributor to the SDK:**
- Review [comprehensive_book.md](./comprehensive_book.md) for architecture
- Check [src/Anthropic/Core/](./src/Anthropic/Core/index.md) for framework
- Study [src/Anthropic.Tests/](./src/Anthropic.Tests/index.md) for testing patterns

**Security auditor:**
- Review [verification_report.md](./verification_report.md)
- Check [src/Anthropic/Exceptions/](./src/Anthropic/Exceptions/index.md)
- Search for security notes in individual `_docs.md` files

---

## Documentation Quality

### Coverage

- ✅ **97.7% file coverage** (428 of 438 files documented)
- ✅ All C# source files documented
- ✅ All configuration files explained
- ✅ All scripts documented

### Accuracy

- ✅ Direct source code analysis (no hallucination)
- ✅ Complete source included in documentation
- ✅ Automated keyword extraction
- ✅ Validated cross-references

### Freshness

**This documentation is current as of:**
- Commit: `d360e126866880f1f936fa352af3f1fbbc5d98c5`
- Date: 2025-11-18

To update documentation after code changes, re-run the generator (see below).

---

## Regenerating Documentation

### Full Regeneration

To regenerate all documentation from scratch:

```bash
# From repository root
python3 docs/.internal/generator.py
python3 docs/.internal/folder_docs_generator.py
python3 docs/.internal/global_aggregator.py
```

### Incremental Updates

To update specific files (manual process):

1. Delete existing `_docs.md` and `_kw.md` for the file
2. Run generator targeting that file
3. Rebuild folder documentation
4. Rebuild global indexes

### Automation

Add to CI/CD pipeline:

```yaml
- name: Generate Documentation
  run: |
    python3 docs/.internal/generator.py
    python3 docs/.internal/folder_docs_generator.py
    python3 docs/.internal/global_aggregator.py
    git add docs/
    git commit -m "docs: regenerate documentation"
```

---

## File Organization

```
docs/
├── README.md                      ← You are here
├── index.md                       ← Main entry point
├── keywords.md                    ← Global keyword index
├── comprehensive_book.md          ← Complete book
├── verification_report.md         ← Quality report
├── manifest.json                  ← Metadata and checksums
│
├── root/                          ← Root-level files
│   ├── index.md
│   ├── doc.md
│   ├── sub.md
│   ├── README.md_docs.md
│   ├── README.md_kw.md
│   └── ... (other root files)
│
├── src/
│   ├── Anthropic/                 ← Core SDK
│   │   ├── index.md
│   │   ├── doc.md
│   │   ├── sub.md
│   │   ├── Core/                  ← Framework
│   │   ├── Exceptions/            ← Error handling
│   │   ├── Models/                ← Data models
│   │   │   ├── Beta/
│   │   │   └── Messages/
│   │   └── Services/              ← API services
│   │
│   ├── Anthropic.Foundry/         ← Foundry extensions
│   └── Anthropic.Tests/           ← Tests
│
├── examples/                      ← Example apps
│
├── scripts/                       ← Build scripts
│
└── .internal/                     ← Generator scripts
    ├── generator.py
    ├── folder_docs_generator.py
    ├── global_aggregator.py
    ├── file_list.txt
    └── progress.log
```

---

## Metadata and Checksums

### manifest.json

Contains complete metadata:
- Repository fingerprint (commit SHA)
- File map (source → docs mapping)
- SHA-256 checksums for all generated files
- Processing statistics
- Error and warning logs

### Idempotency

Re-running the generator produces identical output for unchanged source:
- Checksums match
- Content is deterministic
- Safe for version control

---

## Advanced Features

### Keyword Search

The keyword system supports:
- **Exact match**: Find `AnthropicClient`
- **Partial match**: Browse `Anthropic*` entries
- **Context**: See where each keyword appears
- **Cross-references**: Jump between related files

### Link Validation

All links are:
- ✅ Relative paths (portable)
- ✅ Validated at generation time
- ✅ Checked against file existence
- ✅ Cross-platform compatible

### Security Scanning

Documentation includes:
- Sensitive data detection warnings
- Security consideration notes
- HTTP vs HTTPS audit
- Exception handling patterns

---

## Statistics

| Metric | Value |
|--------|-------|
| Source Files Scanned | 438 |
| Files Documented | 428 |
| Documentation Files | 970+ |
| Unique Keywords | 1,061 |
| Words Written | 238,469 |
| Bytes Written | 3,861,601 |
| Folders Documented | 37 |
| Coverage | 97.7% |

---

## FAQ

**Q: Why are some files skipped?**
A: Binary files, empty marker files, and the `.git/` directory are intentionally excluded.

**Q: Can I edit the generated documentation?**
A: Yes, but edits will be overwritten on regeneration. For permanent changes, modify source code comments or the generator scripts.

**Q: How do I search for a specific term?**
A: Use `keywords.md` for extracted identifiers, or use `grep` across documentation files.

**Q: Is this documentation versioned?**
A: Yes, it's tied to commit `d360e126866880f1f936fa352af3f1fbbc5d98c5`. Regenerate after updates.

**Q: Can I generate documentation for my own repo?**
A: Yes! Adapt the generator scripts in `.internal/` to your repository.

---

## Support

For issues with the documentation:
1. Check [verification_report.md](./verification_report.md)
2. Review generation logs in `.internal/progress.log`
3. Examine `manifest.json` for errors

For SDK usage questions:
- See [examples/](./examples/index.md)
- Read the main repository [README](../README.md)
- Check official Anthropic documentation

---

## License

This documentation mirrors the license of the source repository. See [../LICENSE](../LICENSE).

---

## Generator Information

**Tool:** World's Best Repo Book Generator v1.0.0
**Method:** Automated source code analysis
**Language:** Python 3
**Approach:**
1. Recursive file scanning
2. Type detection and classification
3. Content analysis and extraction
4. Keyword identification
5. Cross-reference linking
6. Hierarchical aggregation
7. Checksum validation

---

*Happy exploring! Start at [index.md](./index.md) 🚀*
