import json
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        valid = isinstance(data, dict) and data.get('deny') == ['*'] and data.get('approvalRequired') is True and isinstance(data.get('mcpServers'), dict)
    except (OSError, ValueError, UnicodeError):
        valid = False
    print(json.dumps({'policy_metadata_valid': valid, 'runtime_enforcement_verified': False}))
    return 0 if valid else 1


if __name__ == '__main__':
    raise SystemExit(main())
