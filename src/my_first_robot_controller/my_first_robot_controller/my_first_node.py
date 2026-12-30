#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

class MyNode(Node):

    def __init__(self):
        self.i = 0
        super().__init__("first_node")
        self.create_timer(1.0 , self.timer_callback)
        
    def timer_callback(self):    
        self.i= self.i + 1
        self.get_logger().info(f"Hello from ROS2 nodesss {self.i}")
        

def main(args=None):

        rclpy.init(args=args)

        node = MyNode()
        rclpy.spin(node)
        rclpy.shutdown()

if __name__ == '__main__':
    main()