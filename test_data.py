
test_results = [
    {
        "id": "TC001",
        "name": "Login",
        "module": "Authentication",
        "priority": "High",
        "severity": "High",
        "preconditions": ["User account exists", "Login page is accessible"],
        "test_data": {"username": "valid_user", "password": "valid_password"},
        "steps": [
            {"step": 1, "action": "Navigate to the login page", "expected": "Login page is displayed"},
            {"step": 2, "action": "Enter valid username and password", "expected": "Credentials are accepted"},
            {"step": 3, "action": "Click Login", "expected": "User is redirected to the dashboard"}
        ],
        "status": "PASS",
        "duration": 2.4,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC002",
        "name": "Logout",
        "module": "Authentication",
        "priority": "High",
        "severity": "High",
        "preconditions": ["User is logged in"],
        "test_data": {},
        "steps": [
            {"step": 1, "action": "Click the Logout button", "expected": "User session is terminated"},
            {"step": 2, "action": "Attempt to access the dashboard", "expected": "User is redirected to the login page"}
        ],
        "status": "PASS",
        "duration": 1.2,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC003",
        "name": "Password Reset",
        "module": "Authentication",
        "priority": "High",
        "severity": "High",
        "preconditions": ["User account exists", "Password reset functionality is enabled"],
        "test_data": {"email": "registered_user@example.com"},
        "steps": [
            {"step": 1, "action": "Navigate to Forgot Password", "expected": "Password reset form is displayed"},
            {"step": 2, "action": "Enter registered email address", "expected": "Email is accepted"},
            {"step": 3, "action": "Submit the reset request", "expected": "Password reset confirmation is displayed"},
            {"step": 4, "action": "Follow reset link and enter a new password", "expected": "Password is successfully updated"},
            {"step": 5, "action": "Log in using the new password", "expected": "User successfully logs in"}
        ],
        "status": "FAIL",
        "duration": 4.8,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC004",
        "name": "Checkout",
        "module": "Payments",
        "priority": "High",
        "severity": "Critical",
        "preconditions": ["User is logged in", "Shopping cart contains an item", "Payment method is available"],
        "test_data": {"product_id": "PROD001", "payment_method": "valid_test_card"},
        "steps": [
            {"step": 1, "action": "Navigate to the shopping cart", "expected": "Selected items are displayed"},
            {"step": 2, "action": "Proceed to checkout", "expected": "Checkout form is displayed"},
            {"step": 3, "action": "Enter valid shipping and payment details", "expected": "Details are accepted"},
            {"step": 4, "action": "Submit the order", "expected": "Order is successfully processed"},
            {"step": 5, "action": "Verify order confirmation", "expected": "Order number and confirmation are displayed"}
        ],
        "status": "FAIL",
        "duration": 8.1,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC005",
        "name": "Payment Validation",
        "module": "Payments",
        "priority": "High",
        "severity": "High",
        "preconditions": ["Checkout form is accessible"],
        "test_data": {"payment_method": "valid_test_card"},
        "steps": [
            {"step": 1, "action": "Enter valid payment information", "expected": "Payment details are accepted"},
            {"step": 2, "action": "Submit payment validation", "expected": "Payment method is successfully validated"},
            {"step": 3, "action": "Verify payment confirmation", "expected": "Validation success is displayed"}
        ],
        "status": "PASS",
        "duration": 3.2,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC006",
        "name": "Refund",
        "module": "Payments",
        "priority": "Medium",
        "severity": "High",
        "preconditions": ["A completed order exists", "Refund functionality is available"],
        "test_data": {"order_id": "ORD001"},
        "steps": [
            {"step": 1, "action": "Navigate to order history", "expected": "Completed orders are displayed"},
            {"step": 2, "action": "Select an eligible order", "expected": "Order details are displayed"},
            {"step": 3, "action": "Request a refund", "expected": "Refund request is accepted"},
            {"step": 4, "action": "Verify refund status", "expected": "Refund status is updated"}
        ],
        "status": "SKIP",
        "duration": 0,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC007",
        "name": "Inventory Search",
        "module": "Inventory",
        "priority": "Medium",
        "severity": "Medium",
        "preconditions": ["Inventory records exist", "Inventory search is accessible"],
        "test_data": {"search_term": "PROD001"},
        "steps": [
            {"step": 1, "action": "Navigate to inventory search", "expected": "Search interface is displayed"},
            {"step": 2, "action": "Enter a valid product identifier", "expected": "Search term is accepted"},
            {"step": 3, "action": "Execute the search", "expected": "Matching inventory records are displayed"},
            {"step": 4, "action": "Verify product details", "expected": "Displayed product information is accurate"}
        ],
        "status": "PASS",
        "duration": 1.8,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC008",
        "name": "Inventory Update",
        "module": "Inventory",
        "priority": "High",
        "severity": "High",
        "preconditions": ["User has inventory update permissions", "Product exists"],
        "test_data": {"product_id": "PROD001", "updated_quantity": 25},
        "steps": [
            {"step": 1, "action": "Navigate to inventory management", "expected": "Inventory records are displayed"},
            {"step": 2, "action": "Select an existing product", "expected": "Product details are displayed"},
            {"step": 3, "action": "Update inventory quantity to 25", "expected": "New quantity is accepted"},
            {"step": 4, "action": "Save the changes", "expected": "Update confirmation is displayed"},
            {"step": 5, "action": "Retrieve the product again", "expected": "Quantity reflects the updated value"}
        ],
        "status": "FAIL",
        "duration": 5.6,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC009",
        "name": "User Profile",
        "module": "User Management",
        "priority": "Medium",
        "severity": "Medium",
        "preconditions": ["User is logged in"],
        "test_data": {},
        "steps": [
            {"step": 1, "action": "Navigate to the user profile", "expected": "Profile page is displayed"},
            {"step": 2, "action": "Review profile information", "expected": "User details are displayed accurately"},
            {"step": 3, "action": "Verify account information", "expected": "Information matches the user's account"}
        ],
        "status": "PASS",
        "duration": 2.1,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC010",
        "name": "Profile Update",
        "module": "User Management",
        "priority": "Medium",
        "severity": "Medium",
        "preconditions": ["User is logged in", "Profile editing is enabled"],
        "test_data": {"display_name": "QA Test User"},
        "steps": [
            {"step": 1, "action": "Navigate to profile settings", "expected": "Profile editing interface is displayed"},
            {"step": 2, "action": "Update display name", "expected": "New display name is accepted"},
            {"step": 3, "action": "Save profile changes", "expected": "Update confirmation is displayed"},
            {"step": 4, "action": "Refresh the profile page", "expected": "Updated display name persists"}
        ],
        "status": "PASS",
        "duration": 3.4,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    },
    {
        "id": "TC011",
        "name": "API Authentication",
        "module": "Authentication",
        "priority": "High",
        "severity": "Critical",
        "preconditions": ["API endpoint is accessible", "Valid credentials are available"],
        "test_data": {"username": "api_test_user", "password": "valid_test_password"},
        "steps": [
            {"step": 1, "action": "Submit authentication request with valid credentials", "expected": "Request is accepted"},
            {"step": 2, "action": "Inspect the API response", "expected": "Successful HTTP status is returned"},
            {"step": 3, "action": "Verify authentication token", "expected": "Valid access token is generated"},
            {"step": 4, "action": "Access a protected endpoint using the token", "expected": "Authorized response is returned"}
        ],
        "status": "BLOCKED",
        "duration": 0,
        "environment": "QA",
        "automation_status": "Manual",
        "defect_id": None,
        "execution_notes": None
    }
]
