
import json
import uuid
import boto3

# Initialize AWS clients
polly = boto3.client("polly")
s3 = boto3.client("s3")

BUCKET_NAME = "tts-bucket27"


def lambda_handler(event, context):

    # Get text from the incoming event
    text = event.get("text", "Hello from AWS Polly")

    # Convert text into speech
    response = polly.synthesize_speech(
        Text=text,
        OutputFormat="mp3",
        VoiceId="Joanna"
    )

    # Read generated audio
    audio = response["AudioStream"].read()

    # Generate a unique filename
    file_name = f"speech-{uuid.uuid4()}.mp3"

    # Upload audio to S3
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=audio,
        ContentType="audio/mpeg"
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Audio generated successfully",
            "file": file_name,
            "bucket": BUCKET_NAME
        })
    }
