NewsLetterSendSubscribeLinkView_class_documentation = """
📬 Newsletter Subscription Link Sender View

This API view handles requests to initiate newsletter subscriptions.

🔐 It ensures that:
- The provided email is valid.
- A unique, secure token is generated and stored.
- The user is either newly subscribed or their token is refreshed if unverified.
- A confirmation link is sent to their email for verification.

🔓 Accessible by unauthenticated users (`AllowAny`).

Use this endpoint when a user submits their email to subscribe and must confirm via email.
"""


NewsLetterSendSubscribeLinkView_post_documentation = """
📨 Send Newsletter Subscription Link

Handles the subscription flow:

- ✅ Validates the provided email.
- 🆕 Generates a new UUID token.
- 🔄 Checks if the email is already registered:
    - If verified → returns success (already subscribed).
    - If unverified → updates token.
    - If new → creates a subscription record.
- 📧 Sends an email with a secure subscription link.

---
**Request Body (JSON):**
```json
{
    "email": "user@example.com"
}
```

**Response:**
- 200 OK: Email sent or already subscribed.
- 400 Bad Request: Missing or invalid email.
- 500 SomethingWentWrong: Any internal error.

**Raises:**
- `BadRequest`: If email is missing or invalid.
- `SomethingWentWrong`: For other unexpected errors.
"""








NewsLetterSubscribeView_class_documentation = """
✅ Newsletter Subscription Confirmation View

This view finalizes the subscription process for users who have received
a subscription confirmation email.

🔓 Publicly accessible — no authentication required.

🔍 Key Responsibilities:
- Verifies the provided email and token.
- Confirms whether the user is already subscribed.
- Marks the user's newsletter subscription as verified if the token is valid.
- Returns meaningful success or error responses accordingly.

Ideal usage: When a user clicks the "Subscribe" link from their inbox to confirm their subscription.
"""


NewsLetterSubscribeView_post_documentation = """
📩 POST: Confirm Newsletter Subscription

Accepts email and token from the user to confirm their newsletter subscription.

🔐 Validates:
- Required `email` and `token` fields.
- Token format (UUID).
- Existence of the subscription record.
- Token match with the stored record.

✅ On Success:
- Marks the `is_email_verified` flag as `True`.

❌ On Failure:
- Returns appropriate error messages (e.g., missing fields, invalid token).

Returns:
    200 OK: If the subscription is successfully verified.
    400 Bad Request: If validation fails or token/email mismatch occurs.
"""








NewsLetterGetAllView_class_documentation = """
🗂️ Newsletter Admin View — Get All Subscriptions

This view allows **admin users** to retrieve a list of all newsletter subscriptions.

---
🔐 Authentication: Required  
👤 Permissions: Admin only  
📥 Method: GET  
📋 Responses:
    - ✅ 200 OK: Successfully retrieved newsletter subscriptions
    - 🚫 403 Forbidden: User is not an admin
    - ⚠️ 500 Internal Server Error: Unexpected error during processing
"""


NewsLetterGetAllView_get_documentation = """
🔍 Retrieve All Newsletter Subscriptions (Admin Only)

This endpoint checks if the authenticated user has admin privileges.
If yes, it fetches all newsletter subscription records from the database,
serializes them, and returns them in the response.

---
✅ Success Response:
  {
      "message": "Newsletter subscriptions fetched successfully",
      "data": [...list of subscribed emails...],
      "status_code": 200
  }

❌ Error Responses:
  - 403: If the user is not an admin
  - 500: If an unexpected exception occurs
"""







NewsLetterSendUnsubscribeLinkView_class_documentation = """"
"""


NewsLetterSendUnsubscribeLinkView_post_documentation = """
"""








NewsLetterUnsubscribeView_class_documentation = """
❌ Newsletter Unsubscribe View

This view allows users to unsubscribe from the newsletter using a unique token
that was likely emailed to them during subscription.

---
🔐 Authentication: Not required  
📥 Method: DELETE  
📤 Payload:
    {
        "token": "<unique-token-string>"
    }
📋 Responses:
    - ✅ 200 OK: Successfully unsubscribed
    - ❌ 400 Bad Request: Token missing
    - 🔍 404 Not Found: Token does not match any subscription
    - ⚠️ 500 Internal Server Error: Unexpected error
"""


NewsLetterUnsubscribeView_delete_documentation = """
🔓 Unsubscribe a user from the newsletter using a token.

This endpoint accepts a `token` in the request body, finds the matching
newsletter subscription, and deletes it.

- 🔐 Authentication: Not required
- 📥 Method: DELETE
- 📤 Payload:
    {
        "token": "<unique-token-string>"
    }

---
✅ Success Response:
{
    "message": "Newsletter unsubscribed successfully",
    "status_code": 200
}

❌ Error Responses:
- 400: If the token is missing
- 404: If the subscription is not found
- 500: On unexpected server errors
"""
