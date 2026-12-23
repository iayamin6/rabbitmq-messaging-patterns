
import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost")
)

channel = connection.channel()

# Declare the same durable queue
channel.queue_declare(queue="hello", durable=True)

def callback(ch, method, properties, body):
    print("Received message:", body.decode())

    # Acknowledge successful processing
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue="hello",
    on_message_callback=callback
)

print("Waiting for messages... Press CTRL+C to exit.")

channel.start_consuming()
