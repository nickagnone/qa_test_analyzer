
import os
import xmlrpc.client


TESTLINK_URL = "http://localhost:8090/lib/api/xmlrpc/v1/xmlrpc.php"

TEST_PLAN_ID = 2
BUILD_ID = 1


def get_test_results():

    api_key = os.environ.get("TESTLINK_API_KEY")

    if not api_key:
        raise ValueError("TESTLINK_API_KEY environment variable is not set.")

    server = xmlrpc.client.ServerProxy(TESTLINK_URL)

    assigned_cases = server.tl.getTestCasesForTestPlan({
        "devKey": api_key,
        "testplanid": TEST_PLAN_ID
    })

    test_results = []

    status_mapping = {
        "p": "PASS",
        "f": "FAIL",
        "b": "BLOCKED",
        "n": "UNKNOWN"
    }

    for case_versions in assigned_cases.values():

        for case in case_versions:

            testcase_id = int(case["tcase_id"])

            execution = server.tl.getLastExecutionResult({
                "devKey": api_key,
                "testplanid": TEST_PLAN_ID,
                "testcaseid": testcase_id,
                "buildid": BUILD_ID
            })

            if execution:
                latest_execution = execution[0]
                status_code = latest_execution.get("status", "n")
                duration = latest_execution.get("execution_duration", "")
            else:
                status_code = "n"
                duration = ""

            test_results.append({
                "id": case["full_external_id"],
                "name": case["tcase_name"],
                "module": "SauceDemo",
                "priority": case.get("execution_type", "Not specified"),
                "severity": "Not specified",
                "status": status_mapping.get(status_code, "UNKNOWN"),
                "duration": duration
            })

    return test_results
