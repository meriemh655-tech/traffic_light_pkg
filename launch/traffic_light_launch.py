from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Lance les deux nœuds du Traffic Light Simulator
    dans deux processus séparés.
    """
    return LaunchDescription([
        Node(
            package='traffic_light_pkg',
            executable='light_publisher',
            name='light_publisher',
            output='screen',
        ),
        Node(
            package='traffic_light_pkg',
            executable='light_display',
            name='light_display',
            output='screen',
        ),
    ])
