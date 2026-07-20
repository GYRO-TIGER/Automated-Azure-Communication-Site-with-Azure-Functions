# ACS Bulk Email Azure Function

A Python-based Azure Function that sends automated bulk emails using Azure Communication Services (ACS). The function is triggered on a schedule to send test emails at regular intervals.

## Features

- **Scheduled Execution**: Runs automatically every 2 hours using a timer trigger
- **Azure Communication Services Integration**: Sends emails via ACS Email Service
- **HTML & Plain Text Support**: Emails include both HTML and plain text content
- **Error Handling**: Comprehensive logging and exception handling
- **Environment Configuration**: Secure configuration via environment variables

## Prerequisites

- Python 3.11+
- Azure CLI
- Azure Functions Core Tools
- An Azure Communication Services resource with email capability
- A verified sender email address in your ACS resource

## Project Structure

```
ACSBulkEmail/
├── function_app.py          # Main function logic
├── host.json               # Azure Functions host configuration
├── local.settings.json     # Local development settings
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup Instructions

### 1. Install Dependencies

Install required Python packages:

```bash
cd ACSBulkEmail
python -m pip install -r requirements.txt
```

### 2. Configure Environment Variables

Update `local.settings.json` with your values:

```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "your_storage_connection_string",
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "ACS_CONNECTION_STRING": "your_acs_connection_string",
    "SENDER_EMAIL": "your-verified-sender@domain.com",
    "TEST_RECIPIENT": "test-recipient@domain.com"
  }
}
```

**Required Environment Variables:**
- `ACS_CONNECTION_STRING`: Connection string to your Azure Communication Services resource
- `SENDER_EMAIL`: Verified sender email address in ACS
- `TEST_RECIPIENT`: Email address to send test emails to
- `AzureWebJobsStorage`: Azure Storage connection string

### 3. Run Locally

Start the Azure Functions host:

```bash
func host start
```

The function will execute automatically based on the schedule (every 2 hours).

## Function Details

### DailyBulkEmail Function

- **Trigger**: Timer (0 */2 * * * * - every 2 hours)
- **Runtime**: Cron expression format
- **Functionality**: 
  - Retrieves configuration from environment variables
  - Creates an email message with HTML and plain text content
  - Sends the email via Azure Communication Services
  - Logs all operations and errors

## Email Content

The function sends an email with:
- **Subject**: "Azure Function Test Email"
- **Plain Text**: Simple congratulatory message
- **HTML**: Formatted email with list of technologies used

## Logging

The function includes detailed logging at each step:
- Startup notification
- Configuration validation
- Email sending status
- Success/failure notifications
- Exception details on error

Check the Azure Functions logs during execution for detailed output.

## Deployment

To deploy to Azure:

1. Create a Function App in Azure:
   ```bash
   az functionapp create --resource-group <ResourceGroup> --consumption-plan-location <Region> --runtime python --runtime-version 3.11 --functions-version 4 --name <FunctionAppName>
   ```

2. Configure application settings:
   ```bash
   az functionapp config appsettings set --resource-group <ResourceGroup> --name <FunctionAppName> --settings ACS_CONNECTION_STRING="<value>" SENDER_EMAIL="<value>" TEST_RECIPIENT="<value>"
   ```

3. Deploy the code:
   ```bash
   func azure functionapp publish <FunctionAppName>
   ```

## Troubleshooting

- **"ACS_CONNECTION_STRING not found"**: Ensure the environment variable is set in `local.settings.json` or Azure Function App settings
- **"SENDER_EMAIL not found"**: Verify the sender email is configured
- **Email not sent**: Check that the sender email is verified in your ACS resource
- **Permission denied errors**: Ensure your Azure Storage connection string is valid

## Dependencies

- `azure-communication-email==1.1.0`: Azure Communication Services Email SDK
- `azure-core==1.41.0`: Azure Core library
- `azure-functions`: Azure Functions Python worker

See `requirements.txt` for complete dependency list.

## License

[Specify your license here]

## Support

For issues or questions, please refer to the [Azure Communication Services documentation](https://docs.microsoft.com/en-us/azure/communication-services/).


