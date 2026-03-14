#Imports
import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import xacro

def generate_launch_description():

    # 1. Specify the name of the package and the path to the xacro file
    pkg_name = 'wheelchair_description'
    file_subpath = 'urdf/wheelchair.urdf.xacro'

    # 2. Use xacro to process the file
    xacro_file = os.path.join(get_package_share_directory(pkg_name), file_subpath)
    robot_description_raw = xacro.process_file(xacro_file).toxml()

    # 3. Configure the Robot State Publisher node
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_raw}]
    )
    
    node_joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen'
    )

    # 4. Run the launch description
    return LaunchDescription([
        node_robot_state_publisher,
        node_joint_state_publisher_gui
    ])
