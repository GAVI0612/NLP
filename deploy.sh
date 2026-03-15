#!/bin/bash
# AWS Elastic Beanstalk Deployment Script

echo "Setting up AWS Elastic Beanstalk deployment..."

# Check if AWS CLI is installed
if ! command -v aws &> /dev/null; then
    echo "AWS CLI not found. Please install it first."
    exit 1
fi

# Check if EB CLI is installed
if ! command -v eb &> /dev/null; then
    echo "EB CLI not found. Installing..."
    pip install awsebcli
fi

# Initialize EB if not already done
if [ ! -d ".elasticbeanstalk" ]; then
    echo "Initializing Elastic Beanstalk..."
    eb init healthcare-ner-app --platform python-3.9 --region us-east-1
fi

# Create environment if it doesn't exist
if ! eb list | grep -q healthcare-ner-env; then
    echo "Creating environment..."
    eb create healthcare-ner-env
fi

# Deploy
echo "Deploying application..."
eb deploy

echo "Deployment complete! Check your Elastic Beanstalk console for the URL."