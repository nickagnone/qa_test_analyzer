import test_case_data as td

def count_statuses():

    # Create a dictionary containing four empty lists.
    # Each key represents a possible test status.
    # Each list will store the IDs of tests with that status.

    status_groups = {
        "PASS": [],
        "FAIL": [],
        "SKIP": [],
        "UNKNOWN": []
    }

    # Loop through every test record in our imported test data.
    for test in td.test_results:

        status = test["status"]

        if status not in status_groups:
            destination = "UNKNOWN"
        else:
            destination = status

        status_groups[destination].append(test["id"])

    # Return the completed dictionary after every test has been processed.
    return status_groups

def calculate_metrics():

    status_groups = count_statuses()

    passed_count = len(status_groups["PASS"])
    failed_count = len(status_groups["FAIL"])
    skipped_count = len(status_groups["SKIP"])
    unknown_count = len(status_groups["UNKNOWN"])

    total_tests = passed_count + failed_count + skipped_count + unknown_count

    if total_tests == 0:
        pass_rate = 0
        fail_rate = 0

    else:
        pass_rate = round((passed_count / total_tests) * 100, 2)
        fail_rate = round((failed_count / total_tests) * 100, 2)

    metrics = {}

    metrics['passed_count'] = passed_count
    metrics['failed_count'] = failed_count
    metrics['skipped_count'] = skipped_count
    metrics['unknown_count'] = unknown_count
    metrics["pass_rate"] = f"{pass_rate}%"
    metrics['fail_rate'] = f"{fail_rate}%"

    return metrics

print(calculate_metrics())