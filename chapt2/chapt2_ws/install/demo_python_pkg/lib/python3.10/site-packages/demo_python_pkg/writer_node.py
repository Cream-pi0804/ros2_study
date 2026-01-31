from demo_python_pkg.person_node import PersonNode

class WriterNode(PersonNode):
    def __init__(self,name:str,age:int ,book:str) ->None:
        super().__init__(name,age)
        self.book =book


def main():
    node = WriterNode('张',18,'资本')
    node.eat('红烧肉')
