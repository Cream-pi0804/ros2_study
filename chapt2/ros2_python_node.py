import rclpy
from rclpy.node import Node

def main():
    rclpy.init()#初始化
    node=Node('python_node')
    node.get_logger().info('hello')
    node.get_logger().warn('hello')
    rclpy.spin(node)#运行节点
    rclpy.shutdown()
if __name__=='__main__':
    main()
