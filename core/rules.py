def check_violations(results):
    # если есть Person, но нет Hardhat или Safety Vest → нарушение

    boxes = results[0].boxes
    names = results[0].names

    detected = [names[int(cls)] for cls in boxes.cls]

    violations = []

    if "Person" in detected:
        if "NO-Hardhat" in detected:
            violations.append("NO_HARDHAT")

        if "NO-Safety Vest" in detected:
            violations.append("NO_VEST")

    return violations