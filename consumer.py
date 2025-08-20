#!/usr/bin/env python
# coding=utf-8
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='hello')


def callback(ch, method, properties, body):
    print(" [x] Received %r" % body)

# ПРАВИЛЬНО: все аргументы по имени
channel.basic_consume(queue='hello', on_message_callback=callback, auto_ack=True)

channel.start_consuming()
