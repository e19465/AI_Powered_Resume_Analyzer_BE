import boto3
from botocore.exceptions import ClientError
from django.conf import settings
from urllib.parse import urlparse
from io import BytesIO
##############################################################################################


"""
1. Uploads a file to AWS S3 and returns the URL
"""
def upload_to_aws(file_object, file_name, folder_name):
    """
    Uploads a file to AWS S3 and returns the URL
    """

    main_folder_name = settings.MAIN_PROJECT_BUCKET_FOLDER_NAME
    bucket_name = settings.BUCKET_NAME

    s3 = boto3.client(
        "s3",
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        region_name=settings.AWS_DEFAULT_REGION
    )

    try:
        # Construct the full S3 object key
        s3_key = f"{main_folder_name}/{folder_name}/{file_name}"
        
        # Save current position of the original file
        current_pos = file_object.tell()
        file_object.seek(0)  # Go to beginning

        # Make a safe copy to avoid affecting original file
        file_copy = BytesIO(file_object.read())

        # Reset original file position to original location
        file_object.seek(current_pos)

        # Upload from the copy
        s3.upload_fileobj(file_copy, bucket_name, s3_key)

        # Construct the public URL
        object_url = f"{settings.AWS_URL}{s3_key}"
        return object_url

    except ClientError as e:
        print(f"[AWS S3 Upload Error]: {e}")
        return None



"""
2. Deletes multiple files from AWS S3
"""
def delete_multiple_files_from_aws(urls):
    """
    Deletes multiple files from AWS S3 by their URLs
    """

    bucket_name = settings.BUCKET_NAME
    s3 = boto3.client(
        "s3",
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        region_name=settings.AWS_DEFAULT_REGION
    )

    try:
        # Prepare list of keys to delete
        objects_to_delete = {
            'Objects': [
                {'Key': urlparse(url).path.lstrip('/')}
                for url in urls
            ]
        }

        # Call delete_objects
        response = s3.delete_objects(Bucket=bucket_name, Delete=objects_to_delete)

        deleted = response.get("Deleted", [])
        errors = response.get("Errors", [])

        return {
            "deleted": [obj["Key"] for obj in deleted],
            "errors": errors
        }

    except ClientError as e:
        print(f"[S3 Bulk Delete Error]: {e}")
        return {"deleted": [], "errors": [str(e)]}