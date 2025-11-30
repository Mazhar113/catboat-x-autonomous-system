#!/usr/bin/env python3
# Telemetry bridge: subscribes to ROS2 topics and forwards messages over WebSocket (SocketIO)
import threading, json, time
from flask import Flask, send_from_directory
from flask_socketio import SocketIO, emit
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from nav_msgs.msg import Odometry

app = Flask(__name__, static_folder='web_static')
socketio = SocketIO(app, cors_allowed_origins='*', async_mode='eventlet')

class RosBridgeNode(Node):
    def __init__(self):
        super().__init__('telemetry_bridge_node')
        self.sub_obs = self.create_subscription(String, 'obstacle_list', self.obs_cb, 10)
        self.sub_odom = self.create_subscription(Odometry, 'odom', self.odom_cb, 10)
        self.get_logger().info('Telemetry bridge ROS node started')

    def obs_cb(self, msg):
        try:
            data = json.loads(msg.data) if msg.data else []
        except Exception:
            data = msg.data
        socketio.emit('obstacle_list', data)
    def odom_cb(self, msg):
        # simplified odom
        payload = {
            'x': msg.pose.pose.position.x,
            'y': msg.pose.pose.position.y,
            'z': msg.pose.pose.position.z,
        }
        socketio.emit('odom', payload)

ros_thread = None
ros_node = None

def start_ros():
    global ros_node, ros_thread
    rclpy.init()
    ros_node = RosBridgeNode()
    try:
        rclpy.spin(ros_node)
    except Exception:
        pass
    finally:
        ros_node.destroy_node()
        rclpy.shutdown()

@app.route('/')
def index():
    return send_from_directory('web_static', 'index.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

if __name__ == '__main__':
    # Start ROS in separate thread so SocketIO can run the webserver
    ros_thread = threading.Thread(target=start_ros, daemon=True)
    ros_thread.start()
    # Serve static web_static (built React) and socketio on 0.0.0.0:5000
    socketio.run(app, host='0.0.0.0', port=5000)
