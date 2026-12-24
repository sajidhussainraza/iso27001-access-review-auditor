"""Access review audit for ISO/IEC 27001:2022 A.5.15/A.5.18/A.8.2."""

def audit_account(a, stale_days=90, privileged_stale_days=30):
    issues, score = [], 0
    days = a.get("last_login_days_ago")
    privileged = bool(a.get("privileged"))
    enabled = a.get("enabled", True)
    if enabled and days is not None and days > stale_days:
        issues.append("stale_account"); score += 30
    if enabled and privileged and days is not None and days > privileged_stale_days:
        issues.append("dormant_privileged_access"); score += 40
    if enabled and not str(a.get("manager", "")).strip():
        issues.append("orphan_account"); score += 25
    if a.get("review_decision") == "pending":
        issues.append("review_pending"); score += 15
    if privileged and not enabled:
        issues.append("disabled_privileged_account"); score += 10
    if "dormant_privileged_access" in issues or "orphan_account" in issues:
        action = "revoke_or_justify"
    elif issues:
        action = "review"
    else:
        action = "keep"
    return {"username": a.get("username", ""), "privileged": privileged,
            "enabled": enabled, "last_login_days_ago": days,
            "issues": issues, "risk_score": min(score, 100),
            "recommended_action": action}

def analyze(data):
    accounts = data.get("accounts", []) if isinstance(data, dict) else data
    stale = data.get("stale_days", 90) if isinstance(data, dict) else 90
    pstale = data.get("privileged_stale_days", 30) if isinstance(data, dict) else 30
    audited = sorted((audit_account(a, stale, pstale) for a in accounts),
                     key=lambda x: -x["risk_score"])
    def has(issue):
        return [a["username"] for a in audited if issue in a["issues"]]
    return {
        "total_accounts": len(audited),
        "flagged": sum(1 for a in audited if a["issues"]),
        "clean": sum(1 for a in audited if not a["issues"]),
        "stale_accounts": has("stale_account"),
        "dormant_privileged": has("dormant_privileged_access"),
        "orphan_accounts": has("orphan_account"),
        "review_pending": has("review_pending"),
        "revoke_or_justify": [a["username"] for a in audited if a["recommended_action"] == "revoke_or_justify"],
        "accounts": audited,
    }
