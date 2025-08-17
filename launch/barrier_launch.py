from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='barrier_control',
            executable='barrier_service',
            output='screen'
        )
    ])
