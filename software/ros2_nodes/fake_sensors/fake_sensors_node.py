#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, PointField, Image
from nav_msgs.msg import Odometry
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Header
import numpy as np
import struct, time
from math import sin, cos

def create_pointcloud2(points, frame_id='map'):
    # points: list of (x,y,z)
    header = Header()
    header.stamp = rclpy.time.Time().to_msg()
    header.frame_id = frame_id
    fields = [
        PointField(name='x', offset=0, datatype=PointField.FLOAT32, count=1),
        PointField(name='y', offset=4, datatype=PointField.FLOAT32, count=1),
        PointField(name='z', offset=8, datatype=PointField.FLOAT32, count=1),
    ]
    fmt = 'fff'  # 3 floats
    data = b''.join([struct.pack(fmt, *p) for p in points])
    pc2 = PointCloud2()
    pc2.header = header
    pc2.height = 1
    pc2.width = len(points)
    pc2.fields = fields
    pc2.is_bigendian = False
    pc2.point_step = struct.calcsize(fmt)
    pc2.row_step = pc2.point_step * pc2.width
    pc2.is_dense = True
    pc2.data = data
    return pc2

class FakeSensors(Node):
    def __init__(self):
        super().__init__('fake_sensors_node')
        self.pc_pub = self.create_publisher(PointCloud2, '/points_raw', 10)
        self.odom_pub = self.create_publisher(Odometry, '/odom', 10)
        self.img_pub = self.create_publisher(Image, '/camera/image_raw', 10)
        self.goal_pub = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.timer = self.create_timer(0.2, self.timer_cb)  # 5 Hz
        self.t0 = time.time()
        self.get_logger().info('Fake sensors node started: publishing pointcloud, odom, image, goal')

    def timer_cb(self):
        t = time.time() - self.t0
        # create simple circular-motion odometry
        odom = Odometry()
        odom.header.stamp = self.get_clock().now().to_msg()
        odom.header.frame_id = 'map'
        odom.child_frame_id = 'base_link'
        odom.pose.pose.position.x = 5.0 * cos(0.1 * t)
        odom.pose.pose.position.y = 5.0 * sin(0.1 * t)
        odom.pose.pose.position.z = 0.0
        # quaternion (no roll/pitch)
        import tf_transformations as tft
        q = tft.quaternion_from_euler(0, 0, 0.1 * t)
        odom.pose.pose.orientation.x = q[0]
        odom.pose.pose.orientation.y = q[1]
        odom.pose.pose.orientation.z = q[2]
        odom.pose.pose.orientation.w = q[3]
        self.odom_pub.publish(odom)

        # generate simple pointcloud: ring of points around boat
        points = []
        for i in range(120):
            ang = i * 2.0 * 3.14159265 / 120.0 + 0.1 * t
            r = 10.0 + 0.5 * np.sin(3*ang + t)
            x = odom.pose.pose.position.x + r * cos(ang)
            y = odom.pose.pose.position.y + r * sin(ang)
            z = 0.0 + 0.2 * np.sin(5*ang + t)
            points.append((float(x), float(y), float(z)))
        pc2 = create_pointcloud2(points)
        self.pc_pub.publish(pc2)

        # publish a tiny fake image (grayscale)
        img = Image()
        img.header.stamp = self.get_clock().now().to_msg()
        img.header.frame_id = 'camera_link'
        img.height = 64
        img.width = 128
        img.encoding = 'mono8'
        img.is_bigendian = False
        img.step = img.width
        # create gradient image
        arr = bytearray([int((i % img.width) / img.width * 255) for i in range(img.height * img.width)])
        img.data = bytes(arr)
        self.img_pub.publish(img)

        # publish a fixed goal_pose 20m ahead
        goal = PoseStamped()
        goal.header.stamp = self.get_clock().now().to_msg()
        goal.header.frame_id = 'map'
        goal.pose.position.x = odom.pose.pose.position.x + 20.0 * cos(0.1 * t)
        goal.pose.position.y = odom.pose.pose.position.y + 20.0 * sin(0.1 * t)
        goal.pose.position.z = 0.0
        goal.pose.orientation = odom.pose.pose.orientation
        self.goal_pub.publish(goal)

def main(args=None):
    rclpy.init(args=args)
    node = FakeSensors()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
