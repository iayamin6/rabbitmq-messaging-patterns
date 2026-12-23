
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="ack.demo",
    durable=True
)

def callback(ch, method, properties, body):
    message = body.decode()
    print("Received:", message)

    if message == "Job 2":
        print("Job failed! Sending NACK...")
        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )
    else:
        print("Job successful! Sending ACK...")
        ch.basic_ack(
            delivery_tag=method.delivery_tag
        )

channel.basic_consume(
    queue="ack.demo",
    on_message_callback=callback,
    auto_ack=False
)

print("Waiting for jobs...")
channel.start_consuming()
