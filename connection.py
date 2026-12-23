
import pika

def get_connection():
    credentials = pika.PlainCredentials("guest", "guest")

    parameters = pika.ConnectionParameters(
        host="localhost",
        port=5672,
        virtual_host="media_app",
        credentials=credentials
    )

    return pika.BlockingConnection(parameters)
