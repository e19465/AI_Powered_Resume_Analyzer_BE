PricingTierCreateAPIView_class_documentation = """
🧾 PricingTierCreateAPIView
===========================

📌 Purpose:
    Provides an admin-only endpoint to create new pricing tiers.

🔐 Permissions:
    - Only accessible by admin users (`IsAdminUser`)

📦 Features:
    - Accepts POST requests with pricing tier data
    - Validates input using `PricingTierSerializer`
    - Saves valid tiers to the database
    - Returns structured success and error responses
"""

PricingTierCreateAPIView_post_documentation = """
➕ POST: Create a New Pricing Tier
----------------------------------

🎯 Description:
    Accepts a JSON payload to create a new pricing tier. Validates
    the input with the serializer and persists the tier if valid.

📥 Expected Input (JSON):
    {
        "name": "Premium",
        "price": 29.99,
        "features": ["Feature A", "Feature B"]
    }

✅ Success Response:
    - Status: 201 Created
    - JSON:
      {
          "success": true,
          "message": "Pricing tier created successfully",
          "data": {
              "id": 1,
              "name": "Premium",
              "price": 29.99,
              ...
          }
      }

❌ Error Handling:
    - 400 Bad Request: If validation fails
    - 403 Forbidden: If user is not an admin
    - 500 Internal Server Error: Any unexpected exceptions

Args:
    request (Request): The HTTP request object.

Returns:
    Response: API response with success or error message.

Raises:
    PermissionDenied: If user lacks permission.
    BadRequest: If the serializer is invalid.
    SomethingWentWrong: For any unhandled exceptions.
"""








PricingTierListAPIView_class_documentation = """
📋 PricingTierListAPIView
==========================

📌 Purpose:
    Public API endpoint to retrieve a list of all available pricing tiers.

🔓 Permissions:
    - Accessible by any user (`AllowAny`), including unauthenticated users.

📦 Features:
    - Handles GET requests to fetch all pricing tier records.
    - Returns serialized data with a success message.
"""

PricingTierListAPIView_get_documentation = """
📥 GET: Retrieve All Pricing Tiers
-----------------------------------

🎯 Description:
    Fetches all pricing tiers from the database, serializes them,
    and returns the list in a standardized API response.

✅ Success Response:
    - Status: 200 OK
    - JSON:
      {
          "success": true,
          "message": "Pricing tiers fetched successfully",
          "data": [
              {
                  "id": 1,
                  "name": "Basic",
                  "price": 0.00,
                  ...
              },
              ...
          ]
      }

❌ Error Handling:
    - 500 Internal Server Error: If any unexpected exception occurs during the fetch or serialization process.

Args:
    request (Request): The HTTP request object.

Returns:
    Response: A success response containing a list of pricing tiers.

Raises:
    SomethingWentWrong: If an unhandled exception occurs during processing.
"""








PricingTierDetailAPIView_class_documentation = """
🔍 PricingTierDetailAPIView
============================

📌 Purpose:
    Public API endpoint to retrieve the details of a specific pricing tier by its ID.

🔓 Permissions:
    - Accessible by any user (`AllowAny`), including unauthenticated users.

📦 Features:
    - Handles GET requests to retrieve one pricing tier.
    - Returns serialized tier data if found, or 404 if not.

📍 Methods:
    - GET /api/pricing-tiers/<pricing_id>/
"""

PricingTierDetailAPIView_get_documentation = """
📥 GET: Retrieve a Specific Pricing Tier by ID
-----------------------------------------------

🎯 Description:
    Fetches the details of a pricing tier using the provided `pricing_id`.
    If found, the tier is serialized and returned in the response.

🆔 URL Parameter:
    - pricing_id (int): The ID of the pricing tier to retrieve.

✅ Success Response:
    - Status: 200 OK
    - JSON:
      {
          "success": true,
          "message": "Pricing tier fetched successfully",
          "data": {
              "id": 2,
              "name": "Pro",
              "price": 49.99,
              ...
          }
      }

❌ Error Handling:
    - 404 Not Found: If the pricing tier does not exist.
    - 500 Internal Server Error: For any other unexpected exceptions.

Args:
    request (Request): The HTTP request object.
    **kwargs (dict): URL keyword arguments, including 'pricing_id'.

Returns:
    Response: API response containing pricing tier details or error.

Raises:
    NotFound: If the pricing tier with the given ID does not exist.
    SomethingWentWrong: For any unhandled exceptions.
"""








PricingTierUpdateAPIView_class_documentation = """
✏️ PricingTierUpdateAPIView
============================

📌 Purpose:
    Provides an admin-only endpoint to update existing pricing tiers by their ID.

🔐 Permissions:
    - Only accessible by admin users (`IsAdminUser`).

📦 Features:
    - Handles PUT requests to update pricing tier data.
    - Validates and persists changes using the serializer.
"""



PricingTierUpdateAPIView_put_documentation = """
✏️ PUT: Update an Existing Pricing Tier by ID
----------------------------------------------

🎯 Description:
    Allows admins to update the details of a pricing tier using the provided `pricing_id`.
    Validates the incoming data and saves the changes to the database.

🆔 URL Parameter:
    - pricing_id (int): The ID of the pricing tier to update.

📥 Expected Input (JSON):
    {
        "name": "Updated Tier Name",
        "price": 39.99,
        "features": ["Updated Feature A", "Updated Feature B"]
    }

✅ Success Response:
    - Status: 200 OK
    - JSON:
      {
          "success": true,
          "message": "Pricing tier updated successfully",
          "data": {
              "id": 3,
              "name": "Updated Tier",
              ...
          }
      }

❌ Error Handling:
    - 404 Not Found: If the pricing tier with the given ID does not exist.
    - 400 Bad Request: If the input data fails validation.
    - 500 Internal Server Error: For any unhandled exceptions.

Args:
    request (Request): The HTTP request object containing update data.
    **kwargs (dict): URL keyword arguments, including 'pricing_id'.

Returns:
    Response: Structured API response indicating success or failure.

Raises:
    NotFound: If the pricing tier does not exist.
    BadRequest: If validation fails.
    SomethingWentWrong: For any unexpected exception.
"""








PricingTierDeleteAPIView_class_documentation = """
🗑️ PricingTierDeleteAPIView
=============================

📌 Purpose:
    Admin-only API view for deleting a specific pricing tier by its ID.

🔐 Permissions:
    - Restricted to users with admin privileges (`IsAdminUser`).

📦 Features:
    - Handles DELETE requests to remove pricing tier records from the database.
    - Provides appropriate success or error responses.
"""


PricingTierDeleteAPIView_delete_documentation = """
🗑️ DELETE: Remove a Pricing Tier by ID
---------------------------------------

🎯 Description:
    Deletes a pricing tier from the database based on the provided `pricing_id`.

🆔 URL Parameter:
    - pricing_id (int): The ID of the pricing tier to be deleted.

✅ Success Response:
    - Status: 204 No Content
    - JSON:
      {
          "success": true,
          "message": "Pricing tier deleted successfully",
          "data": null
      }

❌ Error Handling:
    - 404 Not Found: If the pricing tier does not exist.
    - 500 Internal Server Error: For any other unhandled exceptions.

Args:
    request (Request): The HTTP request object.
    **kwargs (dict): URL keyword arguments, including 'pricing_id'.

Returns:
    Response: API response indicating the result of the deletion operation.

Raises:
    NotFound: If the pricing tier with the specified ID does not exist.
    SomethingWentWrong: For any unhandled exception during processing.
"""
