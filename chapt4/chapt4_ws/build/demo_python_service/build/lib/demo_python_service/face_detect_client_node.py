import rclpy
from rclpy.node import Node
from chapt4_interfaces.srv import FaceDetector
import face_recognition
import cv2
from ament_index_python.packages import get_package_share_directory
import os
from cv_bridge import CvBridge
import time
from rcl_interfaces.srv import SetParameters 
from rcl_interfaces.msg import Parameter,ParameterValue,ParameterType
class FaceDetectClientNode(Node):
    def __init__(self):
        super().__init__('face_detect_client_node')
        self.bridge = CvBridge()
        self.default_image_path = os.path.join(get_package_share_directory('demo_python_service')+'/resource/duoren.jpg')
        self.get_logger().info(f"客户端已上线")
        self.client = self.create_client(FaceDetector,'face_detect')
        self.image = cv2.imread(self.default_image_path)

    def call_set_parameters(self,parameters):
        update_param = self.create_client(SetParameters,'/face_detect_node/set_parameters')
        while self.client.wait_for_service(timeout_sec=1) is False:
            self.get_logger().info(f"等待参数服务上线")
        resquest = SetParameters.Request()
        resquest.parameters = parameters
        future =update_param.call_async(resquest)
        rclpy.spin_until_future_complete(self,future)
        response = future.result()
        return response
    def update_detect_model(self,model='hog'):
        param = Parameter()
        param.name ='model'
        param_value = ParameterValue()
        param_value.string_value = model
        param_value.type = ParameterType.PARAMETER_STRING
        param.value = param_value
        response = self.call_set_parameters([param])
        for result in response.results:
            self.get_logger().info(f"{result.successful},{result.reason}")

    def send_request(self):
        #看服务端是否上线
        while self.client.wait_for_service(timeout_sec=1) is False:
            self.get_logger().info(f"等待服务上线")
        #构建resquest
        resquest = FaceDetector.Request()
        resquest.image = self.bridge.cv2_to_imgmsg(self.image)
        #发送
        future = self.client.call_async(resquest)
        # while not future.done():
        #     time.sleep(1.0)
        rclpy.spin_until_future_complete(self,future)
        response = future.result()
        self.get_logger().info(f"接收到图像，共检测到{response.number}张人脸，耗时{response.use_time}s，")
        self.show_response(response)

    def show_response(self,response):
        for i in range(response.number):
            top = response.top[i]
            right = response.right[i]
            bottom = response.bottom[i]
            left = response.left[i]
            self.get_logger().info(f"{top},{bottom},{left},{right}")
            cv2.rectangle(self.image,(left,top),(right,bottom),(255,0,0),4)
        # cv2.imshow('Face Detecte Result',self.image)
        # cv2.waitKey(0)
        
def main():
    rclpy.init()
    node = FaceDetectClientNode()
    node.update_detect_model('hog')
    node.send_request()
    node.update_detect_model('cnn')
    node.send_request()
    rclpy.spin(node)
    rclpy.shutdown()