# Simple ROS2 launch file (example)
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='ros2pkg', executable='perception_node.py', name='perception_node', output='screen'),
        Node(package='ros2pkg', executable='controller_node.py', name='controller_node', output='screen'),
    ])
