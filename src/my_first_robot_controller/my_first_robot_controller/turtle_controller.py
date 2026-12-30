
#!/usr/bin/env python3

import rclpy

from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
from turtlesim.srv import SetPen


class TurtleController(Node):

    def __init__(self):
        super().__init__("turtle_controller")

        self.current_quadrant = None

        self.cmd_vel_publisher = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10
        )
        self.pose_subscriber = self.create_subscription(
            Pose,
            "/turtle1/pose",
            self.pose_callback,
            10
        )
        # Create service client only once
        self.set_pen_client = self.create_client(
            SetPen, "/turtle1/set_pen"
        )

        self.get_logger().info(
            "Turtle Controller has been started"
        )

    def pose_callback(self, pose: Pose):

        cmd = Twist()

        # Movement control
        if (pose.x > 9.0 or pose.x < 2.0 or
                pose.y > 9.0 or pose.y < 2.0):

            cmd.linear.x = 1.0
            cmd.angular.z = 0.9

        else:
            cmd.linear.x = 5.0
            cmd.angular.z = 0.0

        self.cmd_vel_publisher.publish(cmd)

        # Identify current quadrant

        if pose.x >= 5.5 and pose.y >= 5.5:
            quadrant = "top_right"
            color = (255, 0, 0)
            name = "Red"

        elif pose.x < 5.5 and pose.y >= 5.5:
            quadrant = "top_left"
            color = (0, 255, 0)
            name = "Green"

        elif pose.x < 5.5 and pose.y < 5.5:
            quadrant = "bottom_left"
            color = (0, 0, 255)
            name = "Blue"

        else:
            quadrant = "bottom_right"
            color = (100, 100, 100)
            name = "Grey"

        # Change color only when quadrant changes

        if self.current_quadrant != quadrant:

            self.current_quadrant = quadrant

            self.get_logger().info(
                f"Entered {quadrant}: {name}"
            )

            self.call_set_pen_service(
                color[0], color[1], color[2], 3, 0
            )

    def call_set_pen_service(self, r, g, b, width, off):

        if not self.set_pen_client.wait_for_service(
            timeout_sec=1.0
        ):
            self.get_logger().warn(
                "SetPen service is not available"
            )
            return

        request = SetPen.Request()

        request.r = r
        request.g = g
        request.b = b
        request.width = width
        request.off = off

        future = self.set_pen_client.call_async(request)

        future.add_done_callback(self.callback_set_pen)

    def callback_set_pen(self, future):

        try:
            response = future.result()
            self.get_logger().info("Pen color changed successfully")

        except Exception as e:
            self.get_logger().error(
                f"Service call failed: {e}"
            )


def main(args=None):

    rclpy.init(args=args)

    node = TurtleController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
