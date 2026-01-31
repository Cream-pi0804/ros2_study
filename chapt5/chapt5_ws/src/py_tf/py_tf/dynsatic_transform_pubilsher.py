import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math
from turtlesim.msg import Pose
class TFStaticBroadcaster(Node):
    def __init__(self,node_name):
        super().__init__(node_name)
        self.broadcaster = TransformBroadcaster(self)
        self.pose_subscription=self.create_subscription(Pose,"/turtle1/pose",self.pub_tf,10)
        self.get_logger().info(f'{node_name},启动')
    def pub_tf(self,pose):
        ts = TransformStamped()
        ts.header.stamp = self.get_clock().now().to_msg()
        ts.header.frame_id = "world"
        ts.child_frame_id = "turtle1"
        ts.transform.translation.x = pose.x
        ts.transform.translation.y = pose.y
        ts.transform.translation.z = 0.0
        q = self.rpy2quaternion(0,0,pose.theta)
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
    rclpy.init()
    node=TFStaticBroadcaster('tf1')
    rclpy.spin(node)
    rclpy.shutdown()