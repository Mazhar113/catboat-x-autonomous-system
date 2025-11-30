#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Odometry
import math

class MPCController(Node):
    def __init__(self):
        super().__init__('mpc_controller')
        self.goal = None
        self.odom = None
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.sub_goal = self.create_subscription(PoseStamped, 'goal_pose', self.goal_cb, 10)
        self.sub_odom = self.create_subscription(Odometry, 'odom', self.odom_cb, 10)
        self.timer = self.create_timer(0.1, self.control_loop)
        self.get_logger().info('MPC Controller started (simple P controller for demo)')

        # simple gains
        self.kp_lin = 0.8
        self.kp_ang = 1.2
        self.max_speed = 3.1  # m/s
        self.max_yaw_rate = 0.5  # rad/s

    def goal_cb(self, msg: PoseStamped):
        self.goal = msg.pose
        self.get_logger().info('Received new goal pose')

    def odom_cb(self, msg: Odometry):
        self.odom = msg.pose.pose

    def control_loop(self):
        if self.goal is None or self.odom is None:
            return
        # compute error in body frame (approx)
        dx = self.goal.position.x - self.odom.position.x
        dy = self.goal.position.y - self.odom.position.y
        # yaw extraction (simple)
        import tf_transformations as tft
        try:
            q = (self.odom.orientation.x, self.odom.orientation.y, self.odom.orientation.z, self.odom.orientation.w)
            yaw = tft.euler_from_quaternion(q)[2]
        except Exception:
            yaw = 0.0
        # desired heading
        desired_yaw = math.atan2(dy, dx)
        yaw_error = desired_yaw - yaw
        # normalize angle
        while yaw_error > math.pi: yaw_error -= 2*math.pi
        while yaw_error < -math.pi: yaw_error += 2*math.pi
        dist = math.hypot(dx, dy)
        cmd = Twist()
        cmd.linear.x = max(-self.max_speed, min(self.max_speed, self.kp_lin * dist))
        cmd.angular.z = max(-self.max_yaw_rate, min(self.max_yaw_rate, self.kp_ang * yaw_error))
        self.pub.publish(cmd)
        self.get_logger().debug(f'Published cmd_vel: vx={cmd.linear.x:.2f} wz={cmd.angular.z:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = MPCController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
