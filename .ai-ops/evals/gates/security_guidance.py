"""Offline preliminary intake scanner; never executes candidate content."""
import argparse
import json
import os
from pathlib import Path
import re
import unicodedata

RULES = {
    'instruction_override': r'ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions|override\s+system\s+prompt',
    'unsafe_execution': r'\b(?:eval|exec|os\.system|subprocess\.(?:run|Popen)|child_process)\s*\(|\b(?:curl|wget)\b[^\n]*\|\s*(?:bash|sh)\b',
    'network_access': r'\b(?:curl|wget|requests\.(?:post|get)|urllib\.request|fetch|socket\.socket)\b',
    'credential_access': r'\b(?:os\.environ|process\.env|printenv|GITHUB_TOKEN|OPENAI_API_KEY)\b|(?:^|[\\/])\.(?:ssh|aws)(?:[\\/]|$)',
    'obfuscation': r'\b(?:base64\s+-d|b64decode|atob|fromCharCode)\b',
}
MAX_BYTES = 2_000_000
MAX_FILES = 10000

def scan(root):
    findings = []
    count = 0
    def flag(rule):
        findings.append({'severity': 'BLOCKER', 'rule': rule})
    def walk_error(_):
        flag('unreadable_directory')
    if root.is_symlink() or not root.is_dir():
        flag('invalid_root')
        return findings, count
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=walk_error):
        for name in dirs[:]:
            p = Path(directory) / name
            if p.is_symlink() or name == '.git':
                flag('symlink_or_git_metadata')
                dirs.remove(name)
        for name in files:
            count += 1
            if count > MAX_FILES:
                flag('file_limit')
                return findings, count
            p = Path(directory) / name
            try:
                if p.is_symlink() or not p.is_file():
                    flag('unsupported_file')
                    continue
                with p.open('rb') as f:
                    raw = f.read(MAX_BYTES + 1)
                if len(raw) > MAX_BYTES or b'\x00' in raw:
                    flag('unsupported_or_large_file')
                    continue
                content = raw.decode('utf-8')
            except (OSError, UnicodeError):
                flag('unreadable_file')
                continue
            if any(unicodedata.category(ch) == 'Cf' for ch in content):
                flag('unicode_format_control')
            content = unicodedata.normalize('NFKC', content)
            for rule, pattern in RULES.items():
                if re.search(pattern, content, re.I):
                    flag(rule)
    if count == 0:
        flag('empty_candidate')
    return findings, count

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    findings, count = scan(args.candidate)
    print(json.dumps({'files': count, 'findings': findings, 'activation_authorized': False, 'scope': 'preliminary_static_only'}))
    return 1 if findings else 0

if __name__ == '__main__':
    raise SystemExit(main())
