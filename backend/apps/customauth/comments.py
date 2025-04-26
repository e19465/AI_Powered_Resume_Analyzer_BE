
#! Class - CustomTokenObtainPairView

token_obtain_class_documentation = """
🔑 Custom Token Obtain Pair View

Extends the default `TokenObtainPairView` from `SimpleJWT` to enhance token 
management by setting the `access` and `refresh` tokens as HTTP-only cookies 
in the response. This provides better security for browser-based clients.

✅ Features:
- Uses a custom serializer to control token data.
- Sets secure cookies for access and refresh tokens.
"""

token_obtain_pair_post_documentation = """
🔁 POST Request Handler

Authenticates the user and returns JWT tokens. Additionally, sets the tokens
as cookies in the response for secure client-side storage.

Parameters:
- request: HTTP request containing user credentials
- *args, **kwargs: Additional arguments passed to the base method

Returns:
- response: HTTP response with tokens in the body and cookies
"""


#! Class - CustomTokenRefreshView

token_refresh_class_documentation = """
♻️ Custom Token Refresh View

This view overrides the default `TokenRefreshView` from `SimpleJWT` to:
- Automatically extract the refresh token from cookies (if not present in the request body).
- Set both the new access and refresh tokens as secure HTTP-only cookies.

🚀 Purpose:
Improve UX for browser-based applications by enabling silent refresh using cookies.
"""

token_refresh_post_documentation = """
🔁 POST Request Handler

- Retrieves the `refresh` token from the cookie if not present in the body.
- Calls the default refresh logic from `SimpleJWT`.
- Sets the new `access` and `refresh` tokens in HTTP-only cookies.

Parameters:
- request: Incoming HTTP request
- *args, **kwargs: Optional positional and keyword arguments

Returns:
- response: HTTP response containing refreshed tokens
"""


#! Class - CustomTokenVerifyView

token_verify_class_documentation = """
✅ Custom Token Verify View

This view extends `TokenVerifyView` from SimpleJWT and enhances it by:
- Automatically extracting the access token from secure cookies if it's not provided in the request body.
- Verifying the validity of the access token as per JWT standards.

📌 Use Case:
Ideal for web apps where tokens are stored in HTTP-only cookies instead of local storage.
"""

token_verify_post_documentation = """
✅ POST Request Handler

Steps:
1. 🧁 Tries to fetch the access token from cookies.
2. 🧾 If found, injects it into the request data under the `token` key.
3. 🛠️ Delegates the rest of the work to the base `TokenVerifyView`.

Parameters:
- request: DRF Request object.
- *args, **kwargs: Additional arguments passed to the method.

Returns:
- Response object from the parent view verifying token validity.
"""


#! Class - LogoutView

logout_class_documentation = """
🔓 Logout View

This view handles logging out a user by:
- Clearing the **access** and **refresh** JWT cookies.
- Returning a `204 No Content` response to confirm successful logout.

📌 Use Case:
This is useful in JWT cookie-based authentication systems where you want
to explicitly clear the tokens from the client without invalidating them server-side.
"""

logout_documentation = """
✅ POST Request Handler for Logout

Steps:
1. 🔄 Create an empty response with HTTP 204 status.
2. 🧼 Remove `access` and `refresh` cookies using `clear_cookie_response`.
3. 🔁 Return the response to signal logout completion.

Returns:
- Response object with status 204 (No Content) and cleared cookies.
"""


#! Class - CustomProviderAuthView

social_auth_documentation = """
🚀 Custom Social Authentication View

This view extends the default `ProviderAuthView` to enhance the social authentication
process by generating JWT tokens (access & refresh) for users authenticated via a 
social provider. It also sets these tokens securely in HTTP-only cookies.

✅ Enhancements:
- Generates new JWT tokens for authenticated users
- Adds user email and admin status to token payload
- Sets tokens as HTTP-only cookies to improve security
"""

social_auth_post_method_documentation = """
🔁 POST Request Handler

Handles the callback after a successful social authentication flow.
If a user is authenticated, generates JWT tokens and sets them in cookies.

Parameters:
- request: HTTP request object
- *args, **kwargs: Additional arguments from the parent view

Returns:
- response: Modified response containing JWT tokens and user info
"""