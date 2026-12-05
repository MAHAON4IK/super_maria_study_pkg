#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__("even_pub")
        self.even_publisher = self.create_publisher(Int32, "even_numbers", 10)
        self.overflow_publisher = self.create_publisher(Int32, "overflow", 10)
        self.counter = 0
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info("Узел even_pub запущен (частота 10 Гц)!")

    def timer_callback(self):
        if self.counter >= 100:
            overflow_msg = Int32()
            overflow_msg.data = self.counter
            self.overflow_publisher.publish(overflow_msg)
            self.get_logger().warn(f"Переполнение! Отправлено {self.counter} в топик overflow")
            self.counter = 0
        msg = Int32()
        msg.data = self.counter
        self.even_publisher.publish(msg)
        self.get_logger().info(f"Опубликовано: {msg.data}")
        self.counter += 2

def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == "__main__":
    main()
