"""
Approved product support documents for the simplified RAG practice.

These documents are intentionally small and stored in memory so you can focus on
the RAG workflow inside a Flask API.
"""

PRODUCT_DOCUMENTS = [
    {
        "id": "billing_refund_policy",
        "title": "Refund Policy",
        "category": "billing",
        "text": (
            "Customers may request a refund within 30 days of the original purchase. "
            "Refunds are not guaranteed after 30 days unless required by an active service agreement. "
            "Refund requests must include the account email, invoice number, and reason for cancellation."
        ),
        "tags": ["refund", "billing", "invoice", "cancellation", "purchase"],
    },
    {
        "id": "billing_plan_limits",
        "title": "Plan Limits Guide",
        "category": "billing",
        "text": (
            "The Starter plan includes up to 5 team members, 10 active projects, and 5 GB of file storage. "
            "The Growth plan includes up to 25 team members, 100 active projects, and 50 GB of file storage. "
            "Customers who need higher limits should contact sales about an Enterprise plan."
        ),
        "tags": ["plan", "limits", "starter", "growth", "enterprise", "storage", "projects"],
    },
    {
        "id": "account_password_reset",
        "title": "Customer Password Reset Steps",
        "category": "account",
        "text": (
            "Customers can reset their password from the sign-in page by selecting 'Forgot password'. "
            "A reset link will be sent to the account email address. The link expires after 20 minutes. "
            "If the link expires, the customer should request a new reset email."
        ),
        "tags": ["password", "reset", "login", "account", "email", "sign-in"],
    },
    {
        "id": "integrations_calendar_sync",
        "title": "Calendar Integration Setup",
        "category": "integrations",
        "text": (
            "Customers can connect their external calendar from Settings > Integrations > Calendar Sync. "
            "After selecting a calendar provider, the customer must approve account access and choose which "
            "project deadlines should sync. Calendar changes may take up to 15 minutes to appear."
        ),
        "tags": ["calendar", "integration", "sync", "settings", "provider", "deadlines"],
    },
    {
        "id": "troubleshooting_notifications",
        "title": "Notification Troubleshooting Guide",
        "category": "troubleshooting",
        "text": (
            "Customers who are not receiving notifications should first check notification preferences, "
            "then confirm that the account email is verified. If email notifications are missing, the customer "
            "should check spam filters and allowed sender settings."
        ),
        "tags": ["notifications", "email", "preferences", "verified", "spam", "troubleshooting"],
    },
    {
        "id": "security_mfa_setup",
        "title": "Multi-Factor Authentication Setup",
        "category": "security",
        "text": (
            "Customers can enable multi-factor authentication from Settings > Security. "
            "The platform supports authenticator apps for MFA. After setup, customers should save recovery codes "
            "in a secure location in case they lose access to their authentication device."
        ),
        "tags": ["mfa", "multi-factor", "authentication", "security", "recovery", "settings"],
    },
]
