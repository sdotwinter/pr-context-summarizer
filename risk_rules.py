def detect_risks(files):
    risks = []
    for f in files:
        name = f['file'].lower()
        churn = f['adds'] + f['dels']

        if churn > 300:
            risks.append({'severity': 'high', 'message': f"Large churn in {f['file']} ({churn} lines)."})
        if 'auth' in name or 'permission' in name:
            risks.append({'severity': 'high', 'message': f"Security-sensitive file changed: {f['file']}"})
        if 'config' in name:
            risks.append({'severity': 'medium', 'message': f"Config-related file changed: {f['file']}"})
        if 'migration' in name:
            risks.append({'severity': 'high', 'message': f"Migration-related file changed: {f['file']}"})

    if not risks:
        risks.append({'severity': 'low', 'message': 'No obvious high-risk patterns detected.'})
    return risks
