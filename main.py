def count_statuses(test_results):

    status_groups = {
        "PASS": [],
        "FAIL": [],
        "SKIP": [],
        "UNKNOWN": []
    }

    for test in test_results:

        status = test["status"]

        if status not in status_groups:
            destination = "UNKNOWN"
        else:
            destination = status

        status_groups[destination].append(test["id"])

    return status_groups


def calculate_metrics(test_results):

    status_groups = count_statuses(test_results)

    passed_count = len(status_groups["PASS"])
    failed_count = len(status_groups["FAIL"])
    skipped_count = len(status_groups["SKIP"])
    unknown_count = len(status_groups["UNKNOWN"])

    total_tests = (
        passed_count +
        failed_count +
        skipped_count +
        unknown_count
    )

    if total_tests == 0:
        pass_rate = 0
        fail_rate = 0
    else:
        pass_rate = round((passed_count / total_tests) * 100, 2)
        fail_rate = round((failed_count / total_tests) * 100, 2)

    metrics = {
        "passed_count": passed_count,
        "failed_count": failed_count,
        "skipped_count": skipped_count,
        "unknown_count": unknown_count,
        "pass_rate": f"{pass_rate}%",
        "fail_rate": f"{fail_rate}%"
    }

    return metrics
