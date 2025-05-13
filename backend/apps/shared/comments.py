SendContactEmailView_class_documentation = """
📬 Contact Form Email View
-------------------------

Handles POST requests to send contact form submissions via email.

Permissions:
    - AllowAny: Endpoint is publicly accessible
    
Attributes:
    permission_classes (list): List containing AllowAny permission class
"""

SendContactEmailView_post_documentation = """
📨 Send Contact Form Email
------------------------

Processes contact form submission and sends an email notification.

Args:
    request (Request): The HTTP request object containing form data
    
Request Body:
    - client (str): Email address of the person submitting the form
    - reason (str): Subject/reason for contact
    - description (str): Detailed message from the contact form
    
Returns:
    ApiResponse: Success response if email is sent
    
Raises:
    BadRequest: If required fields are missing
    SomethingWentWrong: For other processing errors
"""
