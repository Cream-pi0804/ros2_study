import rclpy
from rclpy.node import Node

class PersonNode(Node):
    def __init__(self,name_value:str,age_value:int,node_name:str) ->None:
        super().__init__(node_name)
        self.name = name_value
        self.age = age_value

    def eat(self,food_name:str):
        self.get_logger().info(f"{self.name},{self.age}岁，喜欢{food_name}")
        
def main():
    rclpy.init()
    node = PersonNode('zhang',18,'ros')
    node.eat('yuxiangros')
    rclpy.spin(node)#运行节点
    rclpy.shutdown()

