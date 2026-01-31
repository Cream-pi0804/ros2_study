from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
from launch.actions import ExecuteProcess
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
def generate_launch_description():
    # t1 = Node(package="turtlesim",
    #           executable="turtlesim_node",
    #           ros_arguments=["--remap","__ns:=/t2"],
    #           parameters=[{"background_r":255,"background_g":0,"background_b":0}],
    #           name="t1")
    # t2 = Node(package="turtlesim",
    #           executable="turtlesim_node",
    #         #   parameters=["/home/ni/ws02_tools/src/cpp01_launch/config/t3.yaml"],
    #           parameters=[os.path.join(get_package_share_directory("cpp01_launch"),"config","t3.yaml")],
    #           name="t3")
    bg_r = DeclareLaunchArgument("bg_r",default_value="255")
    bg_g = DeclareLaunchArgument("bg_g",default_value="255")
    bg_b = DeclareLaunchArgument("bg_b",default_value="255")
    turtle = Node(
        package="turtlesim",
        executable="turtlesim_node",
        parameters=[{"background_r":LaunchConfiguration("bg_r"),
                     "background_g":LaunchConfiguration("bg_g"),
                     "background_b":LaunchConfiguration("bg_b")}]
    )
    return LaunchDescription([bg_r,bg_g,bg_b,turtle])