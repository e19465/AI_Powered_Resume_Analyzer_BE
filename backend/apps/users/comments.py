viewset_documentation = """
👤 Custom User ViewSet

This viewset extends the base `UserViewSet` to include a comprehensive suite of 
user-related operations typically needed in an authentication and user management system.

📦 Features Included:
- 🔍 **Self Profile Access (`me`)**: Allows authenticated users to view, update, or delete their own profile.
- ✅ **Account Activation**: Endpoint to activate a user account after registration.
- 🔁 **Resend Activation Email**: Useful for users who didn’t receive the first activation email.
- 🔑 **Password Management**:
    - Set a new password while logged in.
    - Request a password reset.
    - Confirm password reset via token.
- 🧾 **Username Management**:
    - Set a new username.
    - Request a username reset.
    - Confirm username reset via token.

📚 Documentation Integration:
All actions are documented using `drf-spectacular` with `@extend_schema`, ensuring detailed OpenAPI docs.

🔐 Permissions:
These views are protected by authentication and authorization logic defined in the base `UserViewSet`.

✅ Ideal For:
- User-centric APIs
- Modern authentication flows (JWT-based)
- Applications requiring flexible user self-service endpoints
"""

me_documentation = """
### `GET /users/me/`  
**Retrieve your own user profile.**  
Returns the currently authenticated user's data.

### `PUT /users/me/`  
**Fully update your own user profile.**  
You must provide all required fields.

### `PATCH /users/me/`  
**Partially update your profile.**  
Only the fields provided will be updated.

### `DELETE /users/me/`  
**Delete your own account.**  
This action is irreversible and will remove your account permanently.
"""

activation_documentation = """
### `POST /users/activation/`  
**Activate your user account using an activation token.**

#### Request Body:
- `uid` (str): User ID encoded in base64
- `token` (str): Activation token sent to user's email

#### Response:
- `204 No Content` on success
- `400 Bad Request` if invalid token or uid
"""

resend_activation_documentation = """
### `POST /users/resend_activation/`  
**Request a new account activation email.**

#### Request Body:
- `email` (str): Registered email address

#### Response:
- `204 No Content` if email is valid
- `400 Bad Request` if email is not registered
"""

set_password_documentation = """
### `POST /users/set_password/`  
**Change your password while logged in.**

#### Request Body:
- `current_password` (str): Your current password
- `new_password` (str): New password to set

#### Response:
- `204 No Content` on success
- `400 Bad Request` if the current password is incorrect or new password is invalid
"""

reset_password_documentation = """
### `POST /users/reset_password/`  
**Request a password reset email.**

#### Request Body:
- `email` (str): Registered email address

#### Response:
- `204 No Content` if email is sent
- `400 Bad Request` if email is not valid or not found
"""

reset_password_confirm_documentation = """
### `POST /users/reset_password_confirm/`  
**Confirm a new password using reset token.**

#### Request Body:
- `uid` (str): Base64 encoded user ID
- `token` (str): Password reset token
- `new_password` (str): New password to set

#### Response:
- `204 No Content` on success
- `400 Bad Request` if token is invalid or expired
"""

set_username_documentation = """
### `POST /users/set_username/`  
**Change your username while logged in.**

#### Request Body:
- `current_password` (str): Your current password
- `new_{username_field}` (str): New username (field depends on project config)

#### Response:
- `204 No Content` on success
- `400 Bad Request` if current password is incorrect or username is invalid
"""

reset_username_documentation = """
### `POST /users/reset_username/`  
**Request a reset email to change your username.**

#### Request Body:
- `email` (str): Registered email address

#### Response:
- `204 No Content` if email is valid
- `400 Bad Request` if email is invalid or not registered
"""

reset_username_confirm_documentation = """
### `POST /users/reset_username_confirm/`  
**Confirm new username using reset token.**

#### Request Body:
- `uid` (str): Base64 encoded user ID
- `token` (str): Reset token
- `new_{username_field}` (str): New username to be set

#### Response:
- `204 No Content` on success
- `400 Bad Request` if token is invalid or expired
"""

