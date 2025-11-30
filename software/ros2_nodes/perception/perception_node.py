#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, PointField
from std_msgs.msg import String
import json
import numpy as np
from sklearn.cluster import DBSCAN
import struct

def read_points(pc2):
    # Minimal PointCloud2 reader for float32 XYZ (no colors)
    fmt = '<fff'  # little-endian floats x,y,z
    point_step = struct.calcsize(fmt)
    count = int(len(pc2.data) / point_step) if point_step>0 else 0
    pts = []
    for i in range(count):
        start = i * point_step
        x, y, z = struct.unpack_from(fmt, pc2.data, start)
        pts.append((x, y, z))
    return np.array(pts, dtype=np.float32)

class PerceptionNode(Node):
    def __init__(self):
        super().__init__('perception_node')
        self.sub_pc = self.create_subscription(PointCloud2, '/points_raw', self.pc_cb, 10)
        self.pub = self.create_publisher(String, 'obstacle_list', 10)
        self.get_logger().info('Perception node started and subscribing to /points_raw')

    def pc_cb(self, msg: PointCloud2):
        try:
            pts = read_points(msg)
            if pts.shape[0] == 0:
                obstacles = []
            else:
                # Only use XY for clustering
                xy = pts[:, :2]
                # DBSCAN clustering (meters)
                clustering = DBSCAN(eps=2.0, min_samples=5).fit(xy)
                labels = clustering.labels_
                obstacles = []
                for lab in set(labels):
                    if lab == -1:
                        continue
                    mask = labels == lab
                    cluster_pts = xy[mask]
                    cx = float(cluster_pts[:,0].mean())
                    cy = float(cluster_pts[:,1].mean())
                    r = float(np.sqrt(((cluster_pts - np.array([cx,cy]))**2).sum(axis=1)).max())
                    obstacles.append({"id": int(lab), "x": cx, "y": cy, "radius": r, "count": int(mask.sum())})
            out = String()
            out.data = json.dumps(obstacles)
            self.pub.publish(out)
            self.get_logger().debug('Published obstacle list with %d obstacles' % len(obstacles))
        except Exception as e:
            self.get_logger().error('Perception processing error: %s' % str(e))

def main(args=None):
    rclpy.init(args=args)
    node = PerceptionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
