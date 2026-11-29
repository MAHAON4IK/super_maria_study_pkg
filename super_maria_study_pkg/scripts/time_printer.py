#!/usr/bin/env python3
import time
import rclpy
from rclpy.node import Node

def main(args=None):
    rclpy.init(args=args)
    node = Node("time_printer")
    def timer_callback():
        node.get_logger().info(f"Текущее время: {time.strftime('%H:%M:%S')}")
    node.create_timer(5.0, timer_callback)
    node.get_logger().info("Узел time_printer запущен!")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
