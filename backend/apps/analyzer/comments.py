AnalyzeResumeView_documentation = """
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
📄 GroupResultsByAnalysisView
-----------------------------
API View to group Analysis Results by their associated Analysis UUIDs for the current user.

This endpoint retrieves all `AnalysisResult` entries linked to resumes belonging to the authenticated user,
groups them based on the `analysis` UUID, and returns:
- Total count of resumes analyzed per analysis
- Average score for each analysis group

🔗 Linked Models:
- Resume
- AnalysisResult

🚀 Features:
- Filters only the current user's data
- Aggregates results: counts and averages
- Provides clean, grouped output
"""

group_results_by_analysis_documentation = """
-----------------------------------
Retrieves grouped analysis results for the current authenticated user.

📥 Input:
- Authentication required.
- Optional query parameters: *(None for now)*

📤 Output:
- `analysis_uuid` (UUID): The unique ID of the analysis.
- `resume_count` (int): Number of resumes analyzed under this analysis.
- `avg_score` (float): Average score across all associated resumes.

🛠️ Process Flow:
1. Authenticate the user.
2. Filter all `AnalysisResult` entries linked to user's resumes.
3. Group results by `analysis` field.
4. Calculate:
    - Total number of resumes per analysis (resume_count)
    - Average score (avg_score)
5. Format and return the data in a grouped list format.

⚠️ Exceptions:
- If an unexpected error occurs during fetching or grouping, raises a ValidationError.

🧩 Example Success Response:
```json
{
    "success": true,
    "message": "Grouped results fetched successfully",
    "data": [
        {
            "analysis_uuid": "d0f5f5d8-7a8d-4a5b-8e9c-5cfc5a17a830",
            "resume_count": 5,
            "avg_score": 82.5
        },
        ...
    ]
}
```

🧩 Example Error Response:
```json
{
    "success": false,
    "error": "An error occurred while grouping results - [Error Details]",
    "data": null
}
```
"""








GetAnalysisByAnalysisUUIDView_documentation = """
📄 GetAnalysisByAnalysisUUIDView
---------------------------------
API View to retrieve **all analysis results** linked to a specific **Analysis UUID** for the current authenticated user.

This view fetches:
- All `AnalysisResult` entries for a given `analysis_uuid`.
- Related `Resume` details for each analysis result.
- The associated `JobDescription` once per analysis (shared across all results).

🔗 Linked Models:
- AnalysisResult
- Resume
- JobDescription

🚀 Features:
- Validates the given `analysis_uuid`.
- Secures data access: only user's resumes are considered.
- Combines resume details and job description into the final response.

"""

get_analysis_by_analysis_uuid_documentation = """
🛠️ Handle GET Request
---------------------------
Fetches all analysis results and related data for the given `analysis_uuid` that belongs to the authenticated user.

🎯 Inputs:
- `analysis_uuid` (path param): The UUID of the analysis.
- Authentication required (via `request.user`).

📤 Outputs:
- List of analysis results, each enriched with:
    - Resume details
    - Shared Job Description details

🛠️ Process Flow:
1. Validate that the `analysis_uuid` is a valid UUID.
2. Filter `AnalysisResult` records by UUID and user's resumes.
3. Fetch the associated `JobDescription`.
4. Fetch and embed `Resume` details into each analysis result.
5. Attach the common `JobDescription` to each result.
6. Return all enriched results.

⚠️ Exceptions:
- `BadRequest`: If the analysis UUID is invalid.
- `NotFound`: If no analysis results are found for the given UUID.
- `ValidationError`: For any unexpected error during the process.

🧩 Example Success Response:
```json
{
    "success": true,
    "message": "Analysis results fetched successfully",
    "data": [
        {
            "id": 101,
            "resume": 55,
            "job_description": {...},
            "score": 85.5,
            "strengths": "...",
            "improvements": "...",
            "analysis_date": "2024-08-28T12:00:00Z",
            "is_best_match": true,
            "analysis": "d0f5f5d8-7a8d-4a5b-8e9c-5cfc5a17a830",
            "resume_details": {
                "id": 55,
                "user": 1,
                "file": "resume.pdf",
                "original_filename": "Resume2024.pdf",
                "uploaded_at": "2024-08-28T10:00:00Z"
            }
        },
        ...
    ]
}
```

🧩 Example Error Response:
```json
{
    "success": false,
    "error": "Invalid Analysis ID",
    "data": null
}
```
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








GetRecentAnalysisResultsView_class_documentation = """
🎯 API View: GetRecentAnalysisResultsView

This API endpoint retrieves the **most recent analysis results** associated
with the authenticated user’s resumes. It returns grouped data by analysis UUID,
showing each analysis' resume match details and scores.

---
🔍 **Key Features**:
- Fetches results using optimized ORM methods: `select_related`, `only`, and prefetching.
- Avoids N+1 query problems by batch fetching related titles.
- Groups results by analysis UUID.
- Supports limiting results via query parameter.

🔒 **Permissions**: Authenticated user only

📦 **Returns**: JSON response containing recent analysis metadata and resume scores.
"""

GetRecentAnalysisResultsView_get_documentation = """
📥 GET: Retrieve recent analysis results for a user

---
🔧 **Query Parameters**:
- `limit` (int, optional): Number of analysis groups to retrieve (default: 5)

---
🔁 **Flow**:
1. Parse and validate `limit` from query params.
2. Filter `AnalysisResult` records by the current user.
3. Efficiently fetch only required fields with related `resume` and `job_description`.
4. Get all `analysis` UUIDs from the results.
5. Fetch `AnalysisTitles` in one batch query.
6. Group results by analysis UUID.
7. Format the final response with resume details and scores.

---
📤 **Returns**:
A structured JSON response with the following format:

```json
{
    "message": "Recent analysis results fetched successfully",
    "data": [
    {
        "id": "analysis_result_id",
        "analysis": "analysis_uuid",
        "title": "Analysis Title",
        "analysis_date": "YYYY-MM-DD",
        "resumes": [
        {
            "id": resume_id,
            "original_filename": "resume.pdf",
            "file": "http://url/to/file.pdf",
            "score": 85,
            "is_best_match": true
        }
        ]
    },
    ...
    ]
}
```

---
❌ **Raises**:
- `SomethingWentWrong: 500`: If an unexpected error occurs during processing.
"""
