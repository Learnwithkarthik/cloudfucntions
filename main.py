import functions_framework
from google.cloud import storage
from google.api_core.exceptions import PreconditionFailed


@functions_framework.cloud_event
def copy_file(cloud_event):

    data = cloud_event.data

    source = data['bucket']
    name = data['name']
    generation = int(data['generation'])

    destination = "destination-bucket-09"

    # Process only the configured source bucket
    if source != "source-bucket-09":
        print("Skipping unexpected source bucket")
        return

    client = storage.Client()

    source_bucket = client.bucket(source)
    destination_bucket = client.bucket(destination)

    blob = source_bucket.blob(
        name,
        generation=generation
    )

    try:
        source_bucket.copy_blob(
            blob,
            destination_bucket,
            new_name=name,
            preserve_acl=False,
            source_generation=generation,
            if_generation_match=0
        )

    except PreconditionFailed:
        print(f"File already exists: {name}", flush=True)
        return

    print(f"Source bucket: {source}", flush=True)
    print(f"File name: {name}", flush=True)
    print(f"Destination bucket: {destination}", flush=True)
    print("File copied successfully!", flush=True)
