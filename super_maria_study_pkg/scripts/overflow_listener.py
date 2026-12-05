#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class OverflowListener(Node):
    def __init__(self):
        super().__init__("overflow_listener")
        self.declare_parameter("overflow_topic", "overflow")
        self.overflow_topic = str(self.get_parameter("overflow_topic").value)

        self.subscription = self.create_subscription(Int32, self.overflow_topic, self.listener_callback, 10)
        self.get_logger().info(f"Узел {self.get_name()} слушает топик {self.overflow_topic}...")

    def listener_callback(self, msg):
        self.get_logger().warn(f"!!! ПЕРЕПОЛНЕНИЕ ({self.overflow_topic}) !!! Получено: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = OverflowListener()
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
