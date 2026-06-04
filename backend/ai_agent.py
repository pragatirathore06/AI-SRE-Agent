def generate_recommendations(issues):

    recommendations = []

    for issue in issues:

        if issue == "Memory Exhaustion":
            recommendations.append({
                "issue": issue,
                "recommendation": "Increase memory allocation and investigate memory leaks"
            })

        elif issue == "Pod Crash":
            recommendations.append({
                "issue": issue,
                "recommendation": "Inspect application startup logs and verify configuration"
            })

        elif issue == "Database Connectivity":
            recommendations.append({
                "issue": issue,
                "recommendation": "Verify database availability, credentials, and network connectivity"
            })

    return recommendations