import logging
import os

import azure.functions as func
from azure.communication.email import EmailClient

app = func.FunctionApp()


@app.function_name(name="DailyBulkEmail")
@app.schedule(
    schedule="0 */2 * * * *",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=True
)
def daily_bulk_email(timer: func.TimerRequest):

    logging.info("========================================")
    logging.info("Azure Function Started")
    logging.info("========================================")

    try:

        connection_string = os.getenv("ACS_CONNECTION_STRING")
        sender = os.getenv("SENDER_EMAIL")
        recipient = os.getenv("TEST_RECIPIENT")

        if not connection_string:
            raise Exception("ACS_CONNECTION_STRING not found.")

        if not sender:
            raise Exception("SENDER_EMAIL not found.")

        if not recipient:
            raise Exception("TEST_RECIPIENT not found.")

        client = EmailClient.from_connection_string(connection_string)

        message = {

            "senderAddress": sender,

            "recipients": {
                "to": [
                    {
                        "address": recipient
                    }
                ]
            },

            "content": {

                "subject": "Azure Function Test Email",

                "plainText": "Congratulations!\n\nThis email has been sent using Azure Functions and Azure Communication Services.",

                "html": """
                <html>
                    <body>
                        <h2>Azure Functions</h2>

                        <p>This email has been sent using:</p>

                        <ul>
                            <li>Azure Functions</li>
                            <li>Azure Communication Services</li>
                            <li>Python</li>
                        </ul>

                        <p><b>Everything is working correctly.</b></p>

                    </body>
                </html>
                """
            }

        }

        logging.info("Sending Email...")

        poller = client.begin_send(message)

        result = poller.result()

        logging.info(result)

        logging.info("Email sent successfully.")

    except Exception as ex:

        logging.error("Failed to send email")

        logging.exception(ex)