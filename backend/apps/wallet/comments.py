CreatePlanView_class_documentation = """
📘 CreatePlanView

Admin-only API view for creating a new subscription plan.

🔐 Permissions: Restricted to admin users (`IsAdminUser`)

Provides the ability to define and save new plans into the system.
"""

CreatePlanView_post_documentation =     """
📝 POST - Create a new plan

Creates a new subscription plan using the provided data.

✅ **Permissions**: Admin users only.
📥 **Input**: JSON body with plan details.
📦 **Returns**: The created plan serialized.

---
🛠️ Processing Steps:
1. Initializes `PlanSerializer` with incoming request data.
2. Validates the data using `.is_valid()`:
    - If valid: saves the plan instance and returns success response.
    - If invalid: raises a `BadRequest` with validation errors.
3. Handles unexpected errors and raises a `SomethingWentWrong` exception.

---
💥 Possible Exceptions:
- `BadRequest`: if the input data is invalid.
- `SomethingWentWrong`: for all other unexpected issues during creation.

---
📘 Example Request Body:
{
    "name": "Pro Plan",
    "price": 29.99,
    "description": "Advanced features for professionals",
    ...
}

📘 Example Response (201):
{
    "message": "Plan created successfully",
    "data": {
        "id": 3,
        "name": "Pro Plan",
        "price": 29.99,
        ...
    },
    "status_code": 201
}
"""







ListPlansView_class_documentation = """
📘 ListPlansView

Admin-only API view to retrieve all available subscription plans.

🔐 Permissions: Requires admin access (`IsAdminUser`)

Used to list every plan in the system, typically for administrative interfaces
or internal management tools.
"""

ListPlansView_get_documentation =     """
🔍 GET plans

Fetches a list of all subscription plans available in the system.

✅ **Permissions**: Only accessible by admin users.
📦 **Returns**: A list of serialized `Plan` objects.

---
🛠️ Processing Steps:
1. Queries the `Plan` model to retrieve all plan records.
2. Serializes the results using `PlanSerializer`.
3. Wraps and returns the serialized data using `ApiResponse.success()`.

---
💥 Possible Exceptions:
- If any unexpected error occurs during query or serialization,
    a `SomethingWentWrong` exception is raised and logged.

---
📘 Example Response:
{
    "message": "Plans fetched successfully",
    "data": [
        {
            "id": 1,
            "name": "Basic Plan",
            "price": 9.99,
            ...
        },
        ...
    ],
    "status_code": 200
}
"""








GetSinglePlanView_class_documentation = """
📘 GetSinglePlanView

Admin-only API view for retrieving a specific subscription plan by its ID.

🔐 Permissions: Restricted to admin users (`IsAdminUser`)
"""

GetSinglePlanView_get_documentation =     """
🔍 GET - Get a single plan

Retrieves details of a single subscription plan based on the given `plan_id`.

✅ **Permissions**: Admin users only.
🆔 **Path Parameter**: `plan_id` (int) – ID of the plan to retrieve.
📦 **Returns**: Serialized plan data in the response.

---
🛠️ Processing Steps:
1. Attempts to fetch the plan from the database using the provided `plan_id`.
2. Serializes the plan using `PlanSerializer`.
3. Returns a success response with the serialized data.
4. If no plan is found with the given ID, raises a `NotFound` exception.
5. Any other exceptions are caught and a `SomethingWentWrong` exception is raised.

---
💥 Possible Exceptions:
- `NotFound`: if the plan with the specified ID does not exist.
- `SomethingWentWrong`: for unexpected internal errors.

---
📘 Example Path:
/plans/5/

📘 Example Response (200):
{
    "message": "Plan fetched successfully",
    "data": {
        "id": 5,
        "name": "Premium Plan",
        "price": 49.99,
        ...
    },
    "status_code": 200
}
"""








UpdatePlanView_class_documentation = """
📘 UpdatePlanView

Admin-only API view for updating an existing subscription plan by its ID.

🔐 Permissions: Restricted to admin users (`IsAdminUser`)
"""

UpdatePlanView_put_documentation =     """
🔧 PUT - Update a plan

Updates the details of an existing subscription plan.

✅ **Permissions**: Admin users only.
🆔 **Path Parameter**: `plan_id` (int) – ID of the plan to update.
📨 **Request Body**: JSON object with updated plan fields (e.g., name, price, duration, etc.)
📦 **Returns**: Serialized updated plan data in the response.

---
🛠️ Processing Steps:
1. Fetches the plan by `plan_id` from the database.
2. Initializes `PlanSerializer` with the existing instance and new data.
3. Validates and saves the updated plan if the data is valid.
4. Returns a success response with the updated plan data.
5. If validation fails, raises a `BadRequest` with error details.
6. Any unexpected error results in a `SomethingWentWrong` exception.

---
💥 Possible Exceptions:
- `Plan.DoesNotExist`: if the specified plan is not found (you may want to explicitly catch this).
- `BadRequest`: if provided data is invalid.
- `SomethingWentWrong`: for all other exceptions.

---
🧪 Example Request Body:
{
    "name": "Pro Plan",
    "price": 29.99,
    "duration_days": 30
}

📘 Example Response (200):
{
    "message": "Plan updated successfully",
    "data": {
        "id": 3,
        "name": "Pro Plan",
        "price": 29.99,
        ...
    },
    "status_code": 200
}
"""








DeletePlanView_class_documentation = """
📘 DeletePlanView

Admin-only API view for deleting a subscription plan by its ID.

🔐 Permissions: Restricted to admin users (`IsAdminUser`)
"""

DeletePlanView_delete_documentation =     """
🗑️ DELETE - Delete a plan

Permanently deletes a subscription plan from the system.

✅ **Permissions**: Admin users only.
🆔 **Path Parameter**: `plan_id` (int) – ID of the plan to delete.
📦 **Returns**: Success response with HTTP 204 status if deletion is successful.

---
🛠️ Processing Steps:
1. Attempts to retrieve the plan using the provided `plan_id`.
2. If found, deletes the plan from the database.
3. Returns a success response with no content (204 status code).
4. If the plan is not found, raises a `NotFound` exception.
5. Any unexpected error results in a `SomethingWentWrong` exception.

---
💥 Possible Exceptions:
- `Plan.DoesNotExist`: Raised when the specified plan ID is not present in the database.
- `SomethingWentWrong`: Generic catch-all for unexpected errors.

---
📘 Example Response (204 No Content):
{
    "message": "Plan deleted successfully",
    "status_code": 204
}
"""








AvailabeCreditsAnalysisCountView_class_documentation = """
📘 AvailabeCreditsAnalysisCountView

Returns a summary of a user's available analysis credits and resume usage.

🔐 Permissions: Assumes the user is authenticated.
"""

AvailabeCreditsAnalysisCountView_get_documentation =     """
📊 GET  -  Available Credits and Analysis Count

Retrieves the number of available credits, total resumes uploaded,
and the cost per resume analysis for the authenticated user.

---
🛠️ Processing Steps:
1. Retrieves the current authenticated user from the request.
2. Fetches the user's credit account (`CreditAccount`) to determine available credits.
3. Counts how many resumes the user has uploaded.
4. Gets the system-wide price per resume analysis from Django settings.
5. Combines all this information into a structured response and returns it.

---
✅ Response Format:
```json
{
    "available_credits": 45,
    "resume_count": 3,
    "price_per_resume": 10
}
```

---
💥 Possible Exceptions:
- `CreditAccount.DoesNotExist`: Raised if the user does not have a credit account.
- `SomethingWentWrong`: Catch-all for any unexpected issues (e.g. DB errors).

📌 Note:
- The endpoint assumes `request.user` is authenticated and associated with a `CreditAccount`.
- The `PRICE_PER_RESUME` is pulled from the Django project's settings.

📦 Returns:
- HTTP 200: On successful data retrieval.
- HTTP 404: If credit account is not found.
- HTTP 500: For all other unexpected errors.
"""








GetUserPlanView_class_documentation = """
📘 GetUserPlanView

A Django REST Framework API view that handles retrieving the currently 
authenticated user's subscription or plan details.

▶️ Endpoint Type: `GET`
🔐 Requires Authentication: Yes

This view fetches the user's associated `UserPlanProfile` record, 
serializes it using `UserPlanProfileSerializer`, and returns the data 
in a standardized API response format.

Suitable for use in dashboards or account settings where a user 
needs to view their current plan or usage limits.
"""

GetUserPlanView_get_documentation = """
📄 **GET Method: Retrieve User Plan**

---

🎯 **Purpose**
-------------------------
This method handles the HTTP `GET` request to retrieve the **subscription or usage plan** associated with the currently authenticated user.

---

⚙️ **Execution Flow**
-------------------------

1. ✅ **Authenticate User**  
    - The method assumes the user is authenticated (`request.user`).
    - If authentication is not enforced globally, make sure a permission class like `IsAuthenticated` is applied.

2. 🔍 **Query User Plan Profile**  
    - Uses `UserPlanProfile.objects.get(user=user)` to look up the user's associated plan.
    - Assumes a **one-to-one** relationship between `User` and `UserPlanProfile`.
    - Raises `UserPlanProfile.DoesNotExist` if no plan profile is found for the user.

3. 🧪 **Serialize the Plan Data**  
    - Uses `UserPlanProfileSerializer` to convert the model instance into JSON-serializable data.

4. 📤 **Return Successful Response**  
    - Returns the serialized data wrapped in a standardized success response via `ApiResponse.success()`.

---

❗ **Error Handling**
-------------------------

- **UserPlanProfile.DoesNotExist**
    - Triggered if the user has no associated plan.
    - Returns a 404 `NotFound` error with a descriptive message.

- **General Exception**
    - Captures all other unexpected errors.
    - Logs the exception to the console.
    - Raises a custom `SomethingWentWrong` exception with a user-friendly message.

---

🧾 **Returns**
-------------------------
- `200 OK`: JSON response with user’s plan data if found.
- `404 Not Found`: If no user plan exists.
- `500 Internal Server Error`: For any unhandled exceptions.

---

🧪 **Assumptions**
-------------------------
- The user is authenticated.
- `UserPlanProfile` is linked directly to the user via a one-to-one or foreign key.
- `ApiResponse.success` and `SomethingWentWrong` are custom utility classes used for unified API response formatting and error messaging.

---

🛡️ **Security Note**
-------------------------
- This endpoint should always be protected using authentication middleware.
- Ensure sensitive plan information is not exposed unnecessarily in the serializer.

"""








