from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
def generate_launch_description():
    t1 = Node(package="turtlesim",
              executable="turtlesim_node",
              ros_arguments=["--remap","__ns:=/t2"],
              parameters=[{"background_r":255,"background_g":0,"background_b":0}],
              name="t1")
    t2 = Node(package="turtlesim",
              executable="turtlesim_node",
            #   parameters=["/home/ni/ws02_tools/src/cpp01_launch/config/t3.yaml"],
              parameters=[os.path.join(get_package_share_directory("cpp01_launch"),"config","t3.yaml")],
              name="t3")
    return LaunchDescription([t1,t2])