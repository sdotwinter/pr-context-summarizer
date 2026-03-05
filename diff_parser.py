from pathlib import Path

def parse_diff(path: Path):
    text = path.read_text(encoding='utf-8', errors='ignore')
    files = []
    current = None
    for line in text.splitlines():
        if line.startswith('diff --git '):
            if current:
                files.append(current)
            parts = line.split(' ')
            file_path = parts[-1].replace('b/', '') if parts else 'unknown'
            current = {'file': file_path, 'adds': 0, 'dels': 0, 'hunks': 0}
            continue
        if current is None:
            continue
        if line.startswith('@@'):
            current['hunks'] += 1
        elif line.startswith('+') and not line.startswith('+++'):
            current['adds'] += 1
        elif line.startswith('-') and not line.startswith('---'):
            current['dels'] += 1
    if current:
        files.append(current)
    return files
