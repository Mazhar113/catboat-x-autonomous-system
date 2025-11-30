#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')
        self.sub = self.create_subscription(String, 'obstacle_list', self.obs_cb, 10)
        self.get_logger().info('Controller node started')

    def obs_cb(self, msg):
        self.get_logger().info(f'Received obstacles: {msg.data}')
        # placeholder: implement MPC or DWA control here

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
