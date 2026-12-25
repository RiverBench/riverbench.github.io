# Generates redirects for links without a version, for example:
# /documentation/using/ -> /v/dev/documentation/using/
# Existing files are never overwritten.
#
# Usage: gen_redirects.py <gh-pages directory>

import sys
from pathlib import Path

TARGET_VERSION = 'v/dev'
TEMPLATE = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Redirecting</title>
    <noscript>
        <meta http-equiv="refresh" content="1; url={href}" />
    </noscript>
    <script>
        window.location.replace(
            "{href}" + window.location.search + window.location.hash
        );
    </script>
</head>
<body>
Redirecting to <a href="{href}">{href}</a>...
</body>
</html>
'''


def main(root: Path):
    source = root / TARGET_VERSION
    if not source.is_dir():
        sys.exit(f'{source} does not exist')
    count = 0
    for page in sorted(source.rglob('index.html')):
        rel = page.parent.relative_to(source)
        target = root / rel / 'index.html'
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEMPLATE.format(href=f'/{TARGET_VERSION}/{rel.as_posix()}/'), encoding='utf-8')
        count += 1
    print(f'Added {count} redirects')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
