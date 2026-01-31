import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
import sys
from geometry_msgs.msg import PointStamped
import math
class TFPointBroadcaster(Node):
    def __init__(self,node_name):
        super().__init__(node_name)
        self.broadcaster = self.create_publisher(PointStamped,"point1",10)
        self.timer = self.create_timer(1.0,self.pub_tf)
        self.get_logger().info(f'{node_name},启动')
        self.x= 0.0
    def pub_tf(self):
        ts = PointStamped()
        ts.header.stamp = self.get_clock().now().to_msg()
        ts.header.frame_id = "laser_link"
        self.x+=0.1
        ts.point.x = self.x
        ts.point.y = 0.0
        ts.point.z = 0.0
        self.broadcaster.publish(ts)
def main():

    rclpy.init()
    node=TFPointBroadcaster('tf1_point')
    rclpy.spin(node)
    rclpy.shutdown()