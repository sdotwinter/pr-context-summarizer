def build_checklist(files):
    checks = []
    names = [f['file'].lower() for f in files]

    if any('test' in n for n in names):
        checks.append('Verify updated tests still reflect expected behavior.')
    else:
        checks.append('Confirm test coverage exists for touched critical paths.')

    if any('config' in n or '.env' in n for n in names):
        checks.append('Double-check environment/config changes for backward compatibility.')

    if any('migration' in n or 'schema' in n for n in names):
        checks.append('Review migration rollback strategy and data safety checks.')

    if any('auth' in n or 'permission' in n for n in names):
        checks.append('Perform security review for auth/permission logic changes.')

    if not checks:
        checks.append('Validate general correctness and naming consistency.')

    return checks
