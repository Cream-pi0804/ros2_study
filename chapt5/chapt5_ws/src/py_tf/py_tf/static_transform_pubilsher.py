import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster
import sys
from geometry_msgs.msg import TransformStamped
import math
class TFStaticBroadcaster(Node):
    def __init__(self,node_name,argv):
        super().__init__(node_name)
        self.broadcaster = StaticTransformBroadcaster(self)
        self.get_logger().info(f'{node_name},启动')
        self.pub_static_tf(argv)
    def pub_static_tf(self,argv):
        ts = TransformStamped()
        ts.header.stamp = self.get_clock().now().to_msg()
        ts.header.frame_id = argv[7]
        ts.child_frame_id = argv[8]
        ts.transform.translation.x = float(argv[1])
        ts.transform.translation.y = float(argv[2])
        ts.transform.translation.z = float(argv[3])
        q = self.rpy2quaternion(float(argv[4]),float(argv[5]),float(argv[6]))
        ts.transform.rotation.w = q[0]
        ts.transform.rotation.x = q[1]
        ts.transform.rotation.y = q[2]
        ts.transform.rotation.z = q[3]
        self.broadcaster.sendTransform(ts)
    def rpy2quaternion(self,roll, pitch, yaw):
        x=math.sin(roll/2)*math.cos(pitch/2)*math.cos(yaw/2)-math.cos(roll/2)*math.sin(pitch/2)*math.sin(yaw/2)
        y=math.cos(roll/2)*math.sin(pitch/2)*math.cos(yaw/2)+math.sin(roll/2)*math.cos(pitch/2)*math.sin(yaw/2)
        z=math.cos(roll/2)*math.cos(pitch/2)*math.sin(yaw/2)-math.sin(roll/2)*math.sin(pitch/2)*math.cos(yaw/2)
        w=math.cos(roll/2)*math.cos(pitch/2)*math.cos(yaw/2)+math.sin(roll/2)*math.sin(pitch/2)*math.sin(yaw/2)
        return [w, x, y, z ]
def main():
    if len(sys.argv)!= 9:
        rclpy.get_logger("rclcpp").error("传入参数不合法")
        return 
    rclpy.init()
    node=TFStaticBroadcaster('tf1_static',sys.argv)
    rclpy.spin(node)
    rclpy.shutdown()