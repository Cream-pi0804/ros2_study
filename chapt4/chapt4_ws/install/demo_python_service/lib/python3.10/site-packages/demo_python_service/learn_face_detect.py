import face_recognition
import cv2 
from ament_index_python.packages import get_package_share_directory #获取功能包
import os
def main():
    #获取真实路径
    default_image_path = os.path.join(get_package_share_directory('demo_python_service')+'/resource/canvas.jpg')
    print(f"图片真实路径：{default_image_path}")
    image = cv2.imread(default_image_path)
    face_locations = face_recognition.face_locations(image,number_of_times_to_upsample= 1, model= 'hog')
    #绘制边框
    for top,right,bottom,left in face_locations:
        cv2.rectangle(image,(left,top),(right,bottom),(255,0,0),4)
    cv2.imshow('Face Detecte Result',image)
    cv2.waitKey(0)