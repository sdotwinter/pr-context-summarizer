def summarize(files):
    total_files = len(files)
    total_adds = sum(f['adds'] for f in files)
    total_dels = sum(f['dels'] for f in files)
    hot_files = sorted(files, key=lambda x: x['adds'] + x['dels'], reverse=True)[:5]

    lines = [
        f"Changed files: {total_files}",
        f"Lines added: {total_adds}",
        f"Lines removed: {total_dels}",
        "Top changed files:",
    ]
    for f in hot_files:
        lines.append(f"- {f['file']} (+{f['adds']} -{f['dels']})")
    return '\n'.join(lines)
