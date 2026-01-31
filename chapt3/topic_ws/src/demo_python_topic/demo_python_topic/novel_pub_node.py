import rclpy
from rclpy.node import Node
import requests
from example_interfaces.msg import String
from queue import Queue
class NovelpubNode(Node):
    def __init__(self,node_name):
        super().__init__(node_name)
        self.novel_queue= Queue()
        self.get_logger().info(f'{node_name},启动')
        self.novel_publisher = self.create_publisher(String,'novel',100)
        self.create_timer(5,self.timer_callback)
        
    def download(self,url):
        response =requests.get(url)
        response.encoding ='utf-8'
        text = response.text
        self.get_logger().info(f'下载{url},{len(text)}')
        for line in text.splitlines():
            self.novel_queue.put(line)
            
    def timer_callback(self):
        if self.novel_queue.qsize()>0:
            line = self.novel_queue.get()
            msg = String()
            msg.data = line
            self.novel_publisher.publish(msg)
            self.get_logger().info(f'发布了：{msg}')
def main():
    rclpy.init()
    node=NovelpubNode('novel_pub')
    node.download('http://127.0.0.1:8000/topic_ws/novel1.txt')
    rclpy.spin(node)
    rclpy.shutdown()