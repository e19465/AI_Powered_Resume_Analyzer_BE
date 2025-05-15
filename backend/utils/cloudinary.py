from urllib.parse import urlparse
import uuid
import cloudinary
import cloudinary.uploader
import cloudinary.api
from django.conf import settings
##############################################################################################


# Configure Cloudinary
def configure_cloudinary():
    cloudinary.config( 
        cloud_name = settings.CLOUDINARY_CLOUD_NAME,
        api_key = settings.CLOUDINARY_API_KEY,
        api_secret = settings.CLOUDINARY_API_SECRET,
        secure=True
    )

def upload_file(file, folder_name):
    try:
        configure_cloudinary()
        upload_result = cloudinary.uploader.upload(
            file=file,
            resource_type="auto",
            folder=folder_name,
            public_id=str(uuid.uuid4())
        )
        return upload_result['secure_url']
    except Exception as e:
        print(f"Error uploading file to Cloudinary: {e}")
        raise e



def delete_multiple_files_by_urls(urls, folder_name):
    configure_cloudinary()
    try:
        # Extract public IDs from URLs
        public_ids = []
        for url in urls:
            parsed_url = urlparse(url)
            # Extract the public ID from the URL path (assumes URL format: /v{version}/{folder_name}/{public_id}.ext)
            path_segments = parsed_url.path.split('/')
            # The public_id is the second last segment (before file extension)
            public_id_with_extension = path_segments[-1]
            public_uuid = public_id_with_extension.split('.')[0]  # Remove the file extension
            # public_id = f"{folder_name}/{public_uuid}"
            public_id = public_uuid
            public_ids.append(public_id)
        print("Public IDs: ", public_ids)
        # Delete all files in a single API call
        response = cloudinary.api.delete_resources(public_ids, resource_type="raw")
        print("Response: ", response)
        return True

    except Exception as e:
        print(f"Error deleting files: {e}")

