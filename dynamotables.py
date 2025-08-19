import boto3
from botocore.exceptions import ClientError

# Initialize DynamoDB resource
dynamodb = boto3.resource('dynamodb')

def create_tenants_table():
    try:
        table = dynamodb.create_table(
            TableName='tenants',
            KeySchema=[
                {
                    'AttributeName': 'tenant_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'tenant_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'industry',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'name',
                    'AttributeType': 'S'
                }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            },
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'industry-index',
                    'KeySchema': [
                        {
                            'AttributeName': 'industry',
                            'KeyType': 'HASH'  # Partition key
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                },
                {
                    'IndexName': 'name-index',
                    'KeySchema': [
                        {
                            'AttributeName': 'name',
                            'KeyType': 'HASH'  # Partition key
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ]
        )

        # Wait for the table to be created
        table.meta.client.get_waiter('table_exists').wait(TableName='tenants')
        print("Table 'tenants' created successfully!")
    except ClientError as e:
        print(f"Error creating 'tenants' table: {e}")

def create_content_history_table():
    try:
        table = dynamodb.create_table(
            TableName='content_history',
            KeySchema=[
                {
                    'AttributeName': 'tenant_id',
                    'KeyType': 'HASH'  # Partition key
                },
                {
                    'AttributeName': 'content_id',
                    'KeyType': 'RANGE'  # Sort key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'tenant_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'content_id',
                    'AttributeType': 'S'
                }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )

        # Wait for the table to be created
        table.meta.client.get_waiter('table_exists').wait(TableName='content_history')
        print("Table 'content_history' created successfully!")
    except ClientError as e:
        print(f"Error creating 'content_history' table: {e}")

def create_posting_schedule_table():
    try:
        table = dynamodb.create_table(
            TableName='posting_schedule',
            KeySchema=[
                {
                    'AttributeName': 'tenant_id',
                    'KeyType': 'HASH'  # Partition key
                },
                {
                    'AttributeName': 'schedule_time',
                    'KeyType': 'RANGE'  # Sort key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'tenant_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'schedule_time',
                    'AttributeType': 'S'
                }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )

        # Wait for the table to be created
        table.meta.client.get_waiter('table_exists').wait(TableName='posting_schedule')
        print("Table 'posting_schedule' created successfully!")
    except ClientError as e:
        print(f"Error creating 'posting_schedule' table: {e}")

def create_assets_table():
    try:
        table = dynamodb.create_table(
            TableName='assets',
            KeySchema=[
                {
                    'AttributeName': 'tenant_id',
                    'KeyType': 'HASH'  # Partition key
                },
                {
                    'AttributeName': 'asset_id',
                    'KeyType': 'RANGE'  # Sort key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'tenant_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'asset_id',
                    'AttributeType': 'S'
                }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )

        # Wait for the table to be created
        table.meta.client.get_waiter('table_exists').wait(TableName='assets')
        print("Table 'assets' created successfully!")
    except ClientError as e:
        print(f"Error creating 'assets' table: {e}")

def list_tables():
    try:
        tables = dynamodb.tables.all()
        if not tables:
            print("No tables found.")
        else:
            print("Tables in DynamoDB:")
            for table in tables:
                print(table.name)
    except ClientError as e:
        print(f"Error listing tables: {e}")

# Create the tables
create_tenants_table()
create_content_history_table()
create_posting_schedule_table()
create_assets_table()

# List the tables
list_tables()
