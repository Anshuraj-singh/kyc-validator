import re
from datetime import datetime

def validate_fields(fields):
    score = 0
    checks = []

    # Example: Name
    if fields.get("name") and re.match(r"^[A-Za-z ]+$", fields["name"]):
        score += 10
        checks.append({"field":"name","status":"pass"})
    else:
        checks.append({"field":"name","status":"fail"})

    # Example: DOB
    try:
        dob = datetime.strptime(fields.get("dob",""), "%Y-%m-%d")
        age = (datetime.now() - dob).days // 365
        if age >= 18:
            score += 10
            checks.append({"field":"dob","status":"pass"})
        else:
            checks.append({"field":"dob","status":"fail","reason":"underage"})
    except:
        checks.append({"field":"dob","status":"fail","reason":"invalid format"})

    verdict = "Pass" if score >= 15 else "Manual Review"
    return {"verdict": verdict, "score": score, "checks": checks}
