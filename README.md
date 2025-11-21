🚨 AI-Based Image Moderation System (AWS Serverless)

This project automatically detects offensive images using AWS Rekognition and stores moderation results in DynamoDB, while sending alerts via SNS.

📌 Features

🧠 Detects nudity, weapons, violence, drugs, etc.

📦 Event-driven serverless architecture using S3 + Lambda

📊 Stores analysis results in DynamoDB

📧 Sends alerts for offensive content via SNS email/SMS

⚡ No servers — fully managed and scalable

🏗 Architecture
User Uploads Image → S3 → Lambda → Rekognition → DynamoDB → SNS Alert


(Add your architecture diagram here if you make one.)

🔧 AWS Services Used
AWS Service	Purpose
S3	Store uploaded images
Lambda	Backend logic
Rekognition	Moderation AI
DynamoDB	Store results
SNS	Send email alerts
IAM	Access control
🧪 Testing Instructions

Upload an image to the S3 bucket.

Wait for Lambda to trigger.

Check:

DynamoDB for stored result.

SNS for alert email.

Lambda logs in CloudWatch.