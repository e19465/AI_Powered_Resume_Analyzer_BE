NewsLetterSubscribeView_class_documentation = """
📬 Newsletter Subscription API

This API endpoint handles newsletter subscriptions by allowing users to register their email addresses.

---
🎯 Purpose:
- Enable users to subscribe to the newsletter
- Handle duplicate subscriptions gracefully
- Validate email input

---
🔑 Key Features:
- Email validation
- Duplicate subscription checking
- Success/error response handling

---
🔐 Authentication:
- No authentication required (public endpoint)
    """


NewsLetterSubscribeView_post_documentation = """
📩 Newsletter Subscription Endpoint

This endpoint allows users to subscribe to the newsletter by submitting their email address.

---
🔐 Authentication: Not required  
📥 Method: POST  
📤 Payload:
    {
        "email": "user@example.com"
    }
📋 Responses:
    - ✅ 200 OK: Already subscribed or successfully subscribed
    - ❌ 400 Bad Request: Missing or invalid email
    - ⚠️ 500 Internal Server Error: Unexpected error during processing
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
