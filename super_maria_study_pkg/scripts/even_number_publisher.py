#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__("even_pub")
        self.declare_parameter("publish_frequency", 8.0)
        self.declare_parameter("overflow_threshold", 80)
        self.declare_parameter("even_topic", "even_numbers")
        self.declare_parameter("overflow_topic", "overflow")

        self.freq = float(self.get_parameter("publish_frequency").value)
        self.threshold = int(self.get_parameter("overflow_threshold").value)
        self.even_topic = str(self.get_parameter("even_topic").value)
        self.overflow_topic = str(self.get_parameter("overflow_topic").value)

        self.even_publisher = self.create_publisher(Int32, self.even_topic, 10)
        self.overflow_publisher = self.create_publisher(Int32, self.overflow_topic, 10)
        self.counter = 0
        self.timer = self.create_timer(1.0 / self.freq, self.timer_callback)
        self.get_logger().info(f"Узел {self.get_name()} запущен: freq={self.freq} Гц, порог={self.threshold}, топик={self.even_topic}")

    def timer_callback(self):
        if self.counter >= self.threshold:
            overflow_msg = Int32()
            overflow_msg.data = self.counter
            self.overflow_publisher.publish(overflow_msg)
            self.get_logger().warn(f"Переполнение! Отправлено {self.counter} в {self.overflow_topic}")
            self.counter = 0
        msg = Int32()
        msg.data = self.counter
        self.even_publisher.publish(msg)
        self.get_logger().info(f"[{self.even_topic}] Опубликовано: {msg.data}")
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
