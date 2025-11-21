import json
import boto3

rekognition = boto3.client('rekognition')
dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

TABLE_NAME = "ImageModerationResults"
SNS_TOPIC_ARN = "arn:aws:sns:YOUR_ARN_HERE"

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    image_name = event['Records'][0]['s3']['object']['key']

    response = rekognition.detect_moderation_labels(
        Image={'S3Object': {'Bucket': bucket, 'Name': image_name}},
        MinConfidence=60
    )

    labels = response['ModerationLabels']
    flagged = len(labels) > 0

    table = dynamodb.Table(TABLE_NAME)
    table.put_item(Item={
        'imageName': image_name,
        'flagged': flagged,
        'labels': json.dumps(labels)
    })

    if flagged:
        message = f"⚠ Warning: Offensive content detected in {image_name}\nLabels: {labels}"
        sns.publish(TopicArn=SNS_TOPIC_ARN, Message=message, Subject="Image Moderation Alert")

    return {"status": "completed", "flagged": flagged, "labels": labels}
