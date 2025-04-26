GroupResultsByAnalysisView_documentation = """
🔍 Resume Analysis API Endpoint
==============================

📝 Overview
----------
API endpoint for analyzing resumes against a given job description.

This view accepts a job description text and one or more resume files (PDF or DOCX format)
uploaded by the user.

⚙️ Process Flow
--------------
1. 💾 Saves the job description to the database.
2. ☁️ Uploads resumes to a cloud storage (e.g., Cloudinary).
3. 📄 Extracts text from each resume.
4. 🤖 Compares each resume with the job description using an AI-powered analyzer.
5. 📊 Stores analysis results in the database, including:
   - Compatibility score
   - Strengths
   - Suggested improvements
   - Best match flag
6. ✅ Returns analysis results with best-matching resume ID.

📋 Request Details
----------------
Expected POST data:
    - job_description: string
    - resumes: list of file objects (multipart/form-data)

🔐 Authentication
---------------
    The user must be authenticated.
"""



analizer_documentation = """
🔄 POST Request Handler
=====================

📥 Request Data
-------------
    - job_description (str): The job description text provided by the user.
    - resumes (List[File]): A list of resume files to be analyzed.

📤 Response Details
----------------
Status Codes:
    ✅ 200 OK: Successfully processed
        Returns JSON object containing:
        - results: Analysis data list with:
            • resume_id (int)
            • score (float)
            • strengths (list)
            • improvements (list)
        - best_match: Highest scoring resume_id
    
    ❌ 400 Bad Request: 
        - Missing job description or resumes
        - No valid resumes processed
    
    ⚠️ 500 Internal Server Error: 
        - Unexpected processing errors

📋 Example Response
----------------
{
    "results": [
        {
            "resume_id": 1,
            "score": 85.6,
            "strengths": ["Relevant experience", "Strong skill match"],
            "improvements": ["Add more keywords from job description"]
        },
        ...
    ],
    "best_match": 1
}
"""



GroupResultsByAnalysisView_documentation = """
## Group Results by Analysis UUID
**View to group and display analysis results by their associated analysis UUID.**

This endpoint aggregates the analysis results, grouping them by the unique `analysis` UUID field. 
For each analysis group, it provides detailed information such as:

- **Job description** used for the analysis.
- **Analysis results** for each resume analyzed.
- **Resume count**: Total number of resumes in the group.
- **Average score**: Average score across all resumes in the group.

### Response Format
The response will contain a list of objects, each representing a group of results. Each group will contain:
- `analysis_uuid`: The unique UUID for the analysis.
- `job_description`: The serialized job description details used for comparison.
- `analysis_results`: The list of individual analysis results with their respective resumes, strengths, weaknesses, etc.
- `resume_count`: The total number of resumes in the group.
- `avg_score`: The average score of the group based on all analyzed resumes.

---
### Example Response:
```json
[
    {
    "analysis_uuid": "some-uuid-1",
    "job_description": {
        "id": 1,
        "user": 1,
        "text": "Job description text here",
        "uploaded_at": "2025-04-25T12:00:00Z"
    },
    "analysis_results": [
        {
        "id": 1,
        "resume": 1,
        "job_description": 1,
        "score": 95.5,
        "strengths": {"skills": ["Python", "Django"]},
        "improvements": {"skills": ["React"]},
        "analysis_date": "2025-04-25T12:00:00Z",
        "is_best_match": true,
        "resume_details": {
            "id": 1,
            "user": 1,
            "file": "https://cloudinary.com/file/url",
            "original_filename": "resume.pdf",
            "uploaded_at": "2025-04-25T11:00:00Z"
        }
        }
    ],
    "resume_count": 1,
    "avg_score": 92.3
    }
]
```

### Permissions:
- The user must be authenticated to access this endpoint.

### Error Handling:
- **400 Bad Request**: If there is an error during the processing of the analysis results.
- **500 Internal Server Error**: If there is an unexpected error in the processing of the data.

### Parameters:
- None (GET method)

---
"""



group_results_by_analysis_documentation = """
**Group the analysis results by the analysis UUID and return detailed information for each group.**

This method will aggregate the analysis results based on their associated `analysis` UUID field. For each 
group, the method will retrieve the related job description, serialize the analysis results, and include 
detailed information about the resumes associated with each result.

### Steps:
1. **Aggregate Results**: Count the resumes and calculate the average score for each analysis UUID.
2. **Retrieve Associated Job Description**: For each analysis group, fetch the job description used for the analysis.
3. **Serialize Data**: Serialize the analysis results and the related resume data.
4. **Send Grouped Results**: Return the results grouped by analysis UUID.

---
:param request: The HTTP request object.
:param args: Additional positional arguments for the view.
:param kwargs: Additional keyword arguments for the view.
:return: A Response object containing the grouped analysis results.
"""



DeleteAllAnalysisResultsView_documentation = """
🧹 DeleteAllAnalysisResultsView
-----------------------------------
API View to delete all analysis results, related resumes, job descriptions,
and associated files (e.g., resume uploads) for the authenticated user.

Features:
- Deletes all AnalysisResult objects linked to the user's resumes.
- Deletes all related Resume objects.
- Deletes all related JobDescription objects.
- Deletes resume files from external storage (e.g., Cloudinary).
- Ensures atomicity using transaction management.

Permissions:
- Requires authenticated user (request.user).

HTTP Method:
- DELETE
"""



delete_all_analysis_results_documentation = """
🛠️ Handle DELETE Request
---------------------------
Deletes all analysis results and related data for the authenticated user.

Workflow:
1. Fetch all AnalysisResult objects related to user's resumes.
2. If no results found, raise NotFound.
3. Collect Resume and JobDescription IDs.
4. Collect file URLs for external deletion (e.g., Cloudinary).
5. Use transaction.atomic() to:
    - Delete AnalysisResult objects.
    - Delete associated Resume objects.
    - Delete associated JobDescription objects.
6. Delete resume files from cloud storage after database deletion.
7. Return a success response.

Parameters:
- request (HttpRequest): The HTTP request object containing user data.
- *args: Additional positional arguments.
- **kwargs: Additional keyword arguments.

Returns:
- ApiResponse.success(): A standardized success response with status 200.

Raises:
- NotFound: If no analysis results are found for the user.
- ValidationError: If an unexpected error occurs during deletion.
"""



DeleteAnalysisGroupView_documentation = """
🧹 DeleteAnalysisGroupView
-----------------------------------
API View to delete a specific group of analysis results, along with related resumes, 
job descriptions, and uploaded files, identified by an `analysis_uuid`.

Features:
- Validates the provided UUID.
- Ensures the analysis group belongs to the authenticated user.
- Deletes AnalysisResults, Resumes, and JobDescriptions associated with the UUID.
- Deletes uploaded resume files from external storage (e.g., Cloudinary).
- Ensures transactional integrity.

Permissions:
- Requires authenticated user (request.user).
- User must own the analysis group.

HTTP Method:
- DELETE
"""



delete_analysis_group_documentation = """
🛠️ Handle DELETE Request
---------------------------
Deletes a specific group of analysis results and all associated data 
for the authenticated user based on a provided `analysis_uuid`.

Workflow:
1. Validate `analysis_uuid` format.
2. Fetch AnalysisResult entries related to the UUID.
3. Confirm ownership by the user.
4. Collect associated Resume and JobDescription IDs.
5. Gather resume file URLs for external deletion.
6. Perform all deletions inside a transaction:
    - Delete AnalysisResult entries.
    - Delete Resume entries.
    - Delete JobDescription entries.
7. Delete uploaded resume files from cloud storage.
8. Return a success response.

Parameters:
- request (HttpRequest): The HTTP request object containing user data.
- analysis_uuid (str): UUID string identifying the analysis group.
- *args: Additional positional arguments.
- **kwargs: Additional keyword arguments.

Returns:
- ApiResponse.success(): A standardized success response with status 204.

Raises:
- BadRequest: If the provided UUID is invalid.
- NotFound: If no analysis results are found for the UUID.
- PermissionDenied: If the analysis group does not belong to the user.
- ValidationError: If an unexpected error occurs during deletion.
"""


DeleteSingleAnalysisResultView_documentation = """
🗑️ DeleteSingleAnalysisResultView
----------------------------------------
API View to delete a **single analysis result** along with its related resume, 
job description, and uploaded file.

Features:
- Verifies user ownership of the analysis result.
- Deletes the AnalysisResult, Resume, and JobDescription objects.
- Deletes the uploaded resume file from external storage (e.g., Cloudinary).
- Ensures atomic transactions to maintain data integrity.

Permissions:
- Requires authenticated user (request.user).
- User must own the resume linked to the analysis result.

HTTP Method:
- DELETE
"""

delete_single_analysis_result_documentation = """
🛠️ Handle DELETE Request
----------------------------
Deletes a **single analysis result** identified by `analysis_result_id`, 
including its associated resume and job description.

Workflow:
1. Fetch the AnalysisResult by ID.
2. Confirm that the authenticated user owns the associated resume.
3. Collect the resume file URL for later deletion.
4. Delete the AnalysisResult, Resume, and JobDescription inside a transaction.
5. Delete the uploaded resume file from external storage.
6. Return a success response.

Parameters:
- request (HttpRequest): The HTTP request object containing user information.
- analysis_result_id (str or int): ID of the AnalysisResult to delete.
- *args: Additional positional arguments.
- **kwargs: Additional keyword arguments.

Returns:
- ApiResponse.success(): A standardized success response with status 204.

Raises:
- NotFound: If the AnalysisResult does not exist.
- PermissionDenied: If the analysis result does not belong to the user.
- ValidationError: If an unexpected error occurs during deletion.
"""