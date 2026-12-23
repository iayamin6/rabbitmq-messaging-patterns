
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Declare a durable queue
channel.queue_declare(
    queue="reliability.demo",
    durable=True
)

# Enable publisher confirms
channel.confirm_delivery()

try:
    channel.basic_publish(
        exchange="",
        routing_key="reliability.demo",
        body="Important media processing job",
        properties=pika.BasicProperties(
            delivery_mode=2
        ),
        mandatory=True
    )

    print("Publisher confirm: Broker accepted the message!")

except pika.exceptions.UnroutableError:
    print("Message was not routed to a queue!")

except pika.exceptions.NackError:
    print("Broker negatively acknowledged the message!")

connection.close()
