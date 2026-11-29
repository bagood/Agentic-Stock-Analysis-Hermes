# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Collection adapter: stock wiki lifecycle with explicit .md/.json/.txt sources.
Run from the repository root; keep --corpus technical-features and --input-root instructions.
No original source or skill file is rewritten.
"""
import sys
from pathlib import Path

SKILL = Path.cwd() / '.agents/skills/llm-wiki-markdown'
sys.path.insert(0, str(SKILL / 'scripts'))
import ingest_markdown as adapter

EXTENSIONS = {'.md', '.json', '.txt'}

def discover(inputs, root, workspace):
    found, errors = set(), []
    for value in inputs:
        given = Path(value).absolute()
        if given.is_symlink():
            errors.append({'input': str(given), 'error': 'symlink inputs are excluded'})
            continue
        path = given.resolve()
        if not path.exists() or not path.is_relative_to(root):
            errors.append({'input': str(path), 'error': 'missing or outside input root'})
            continue
        if path.is_file() and path.suffix.lower() not in EXTENSIONS:
            errors.append({'input': str(path), 'error': 'only .md/.json/.txt sources are accepted'})
            continue
        for file in path.rglob('*') if path.is_dir() else [path]:
            if not file.is_file() or file.suffix.lower() not in EXTENSIONS:
                continue
            rel = file.relative_to(root)
            if file.is_relative_to(workspace) or any(part in adapter.EXCLUDED for part in rel.parts[:-1]):
                continue
            if any((root / Path(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts) + 1)):
                errors.append({'input': rel.as_posix(), 'error': 'symlink inputs are excluded'})
                continue
            found.add(file)
    return sorted(found), errors

_original_attachments = adapter.attachment_paths

def attachment_paths(text, file, root):
    files, warnings = _original_attachments(text, file, root)
    return [p for p in files if p.suffix.lower() not in EXTENSIONS], warnings

adapter.discover = discover
adapter.attachment_paths = attachment_paths
if __name__ == '__main__':
    sys.exit(adapter.main())
