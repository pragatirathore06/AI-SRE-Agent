def generate_remediation(issues):

    actions = []

    for issue in issues:

        if issue == "Memory Exhaustion":
            actions.append({
                "issue": issue,
                "action": "Increase pod memory limits"
            })

        elif issue == "Pod Crash":
            actions.append({
                "issue": issue,
                "action": "Restart deployment"
            })

        elif issue == "Database Connectivity":
            actions.append({
                "issue": issue,
                "action": "Check database service and restart connection pool"
            })

    return actions