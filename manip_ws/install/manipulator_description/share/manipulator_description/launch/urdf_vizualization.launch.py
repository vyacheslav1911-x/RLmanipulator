import os
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node
def generate_launch_description():
    package_name = 'manipulator_description'
    pkg_share = get_package_share_directory(package_name)
    urdf_file = os.path.join(pkg_share, 'urdf', 'arm.urdf')
    try:
        with open(urdf_file, 'r') as infp:
            robot_desc = infp.read()
    except Exception as e:
        print(f"Error reading URDF file at {urdf_file}: {e}")
        robot_desc = ""
    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc}]),
        Node (
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen'
        ),
        Node (
            package='manipulator_description',
            executable='commander',
            name='commander_'
        )
  ])