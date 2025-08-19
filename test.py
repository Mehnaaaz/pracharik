import boto3
from botocore.exceptions import ClientError

# Initialize the DynamoDB resource
dynamodb = boto3.resource('dynamodb')

def list_tables():
    try:
        # List all tables in DynamoDB
        tables = dynamodb.tables.all()
        if not tables:
            print("No tables found.")
        else:
            print("Tables in DynamoDB:")
            for table in tables:
                print(table.name)
    except ClientError as e:
        print(f"Error retrieving tables: {e}")

# Call the function to list tables
list_tables()
