#!/usr/bin/env python3
import re
import os
import sys
from pathlib import Path

STAGING_DIR = Path("$HOME/hermes-open-skills-staging")

# Patterns and replacements
PATTERNS = [
    # Specific IPs -> PLACEHOLDER_TARGET_IP
    (re.compile(r'\b(?:138\.124\.112\.202|192\.168\.30\.1|192\.168\.1\.1|192\.168\.2\.1|138\.124\.118\.110)\b'), 'PLACEHOLDER_TARGET_IP'),
    # Generic private IPs (192.168.x.x, 10.x.x.x, 172.16-31.x.x) -> PLACEHOLDER_TARGET_IP
    (re.compile(r'\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2[0-9]|3[0-1]))\.\d{1,3}\.\d{1,3}\b'), 'PLACEHOLDER_TARGET_IP'),
    # UUID format xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
    (re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b', re.IGNORECASE), 'PLACEHOLDER_YOUR_UUID'),
    # Reality public keys (base64, 44 chars ending with = or ==)
    (re.compile(r'\b[A-Za-z0-9+/]{43}=?\b'), 'PLACEHOLDER_YOUR_PUBLIC_KEY'),
    # Private keys (base64, various lengths, often in PEM format or raw)
    (re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----.*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----', re.DOTALL), 'PLACEHOLDER_YOUR_PRIVATE_KEY'),
    # Raw private key base64 strings (32+ chars)
    (re.compile(r'\b[A-Za-z0-9+/]{32,}={0,2}\b'), 'PLACEHOLDER_YOUR_PRIVATE_KEY'),
    # $HOME/... -> $HOME/...
    (re.compile(r'$HOME/'), '$HOME/'),
    # Personal domains
    (re.compile(r'\b(?:PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN)\.[a-z]{2,}\b', re.IGNORECASE), 'PLACEHOLDER_YOUR_DOMAIN'),
    (re.compile(r'\b(?:PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN)\b', re.IGNORECASE), 'PLACEHOLDER_YOUR_DOMAIN'),
    # Passwords/tokens in configs (common patterns)
    (re.compile(r'(?:password|token|secret|key|api[_-]?key|auth[_-]?token)\s*[:=]\s*\S+', re.IGNORECASE), 'PLACEHOLDER_YOUR_TOKEN'),
    # Bearer tokens
    (re.compile(r'Bearer\s+[A-Za-z0-9\-_=]+\.[A-Za-z0-9\-_=]+\.[A-Za-z0-9\-_=]+'), 'PLACEHOLDER_YOUR_TOKEN'),
    # Generic API keys (sk-..., etc.)
    (re.compile(r'\bsk-[A-Za-z0-9]{32,}\b'), 'PLACEHOLDER_YOUR_TOKEN'),
    # GitHub tokens
    (re.compile(r'\bghp_[A-Za-z0-9]{36}\b'), 'PLACEHOLDER_YOUR_TOKEN'),
    (re.compile(r'\bgithub_pat_[A-Za-z0-9_]{82}\b'), 'PLACEHOLDER_YOUR_TOKEN'),
]

def sanitize_file(filepath):
    try:
        content = filepath.read_text(encoding='utf-8')
        original = content
        changes = []
        
        for pattern, replacement in PATTERNS:
            matches = list(pattern.finditer(content))
            if matches:
                for m in matches:
                    changes.append(f"  - {pattern.pattern[:60]}... -> {replacement} (matched: {m.group()[:50]})")
                content = pattern.sub(replacement, content)
        
        if content != original:
            filepath.write_text(content, encoding='utf-8')
            return True, changes
        return False, []
    except Exception as e:
        return False, [f"ERROR: {e}"]

def main():
    all_files = list(STAGING_DIR.rglob("*.md")) + list(STAGING_DIR.rglob("*.yaml")) + list(STAGING_DIR.rglob("*.yml")) + list(STAGING_DIR.rglob("*.json")) + list(STAGING_DIR.rglob("*.txt")) + list(STAGING_DIR.rglob("*.py")) + list(STAGING_DIR.rglob("*.sh")) + list(STAGING_DIR.rglob("*.conf")) + list(STAGING_DIR.rglob("*.config"))
    
    print(f"Scanning {len(all_files)} files for sanitization...\n")
    
    total_changes = 0
    files_modified = 0
    
    for filepath in all_files:
        modified, changes = sanitize_file(filepath)
        if modified:
            files_modified += 1
            total_changes += len(changes)
            rel_path = filepath.relative_to(STAGING_DIR)
            print(f"MODIFIED: {rel_path}")
            for change in changes:
                print(change)
            print()
    
    print(f"\n=== SANITIZATION REPORT ===")
    print(f"Files scanned: {len(all_files)}")
    print(f"Files modified: {files_modified}")
    print(f"Total replacements: {total_changes}")
    
    # Verification scan
    print("\n=== VERIFICATION SCAN ===")
    verify_patterns = [
        (re.compile(r'\b(?:138\.124\.112\.202|192\.168\.30\.1|192\.168\.1\.1|192\.168\.2\.1|138\.124\.118\.110)\b'), 'SPECIFIC_IPS'),
        (re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b', re.IGNORECASE), 'UUID'),
        (re.compile(r'$HOME/'), 'HOME_PATH'),
        (re.compile(r'\b(?:PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN|PLACEHOLDER_YOUR_DOMAIN)\b', re.IGNORECASE), 'PERSONAL_DOMAINS'),
    ]
    
    issues_found = 0
    for filepath in all_files:
        try:
            content = filepath.read_text(encoding='utf-8')
            for pattern, label in verify_patterns:
                matches = pattern.findall(content)
                if matches:
                    issues_found += len(matches)
                    rel_path = filepath.relative_to(STAGING_DIR)
                    print(f"ISSUE in {rel_path}: {label} -> {matches[:5]}")
        except Exception as e:
            print(f"ERROR reading {filepath}: {e}")
    
    if issues_found == 0:
        print("✓ No sensitive patterns found in verification scan")
    else:
        print(f"⚠ {issues_found} potential issues found")
    
    return 0 if issues_found == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
