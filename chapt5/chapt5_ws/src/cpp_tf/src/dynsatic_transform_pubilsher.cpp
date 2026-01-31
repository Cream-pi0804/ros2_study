#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/transform_broadcaster.h"
#include "tf2/LinearMath/Quaternion.h"
#include "turtlesim/msg/pose.hpp"
class TFDynaBroadcaster : public rclcpp::Node
{
private:
    std::shared_ptr<tf2_ros::TransformBroadcaster> broadcaster_;
    rclcpp::Subscription<turtlesim::msg::Pose>::SharedPtr pose_sub_;
    void pub_tf(const turtlesim::msg::Pose & pose)
    {
        geometry_msgs::msg::TransformStamped transform;
        transform.header.stamp = this->now();
        transform.header.frame_id = "world";
        transform.child_frame_id = "turtle1";
        transform.transform.translation.x = pose.x;
        transform.transform.translation.y = pose.y;
        transform.transform.translation.z = 0;
        tf2::Quaternion qtn;
        qtn.setRPY(0, 0, pose.theta);
        transform.transform.rotation.x = qtn.x();
        transform.transform.rotation.y = qtn.y();
        transform.transform.rotation.z = qtn.z();
        transform.transform.rotation.w = qtn.w();
        broadcaster_->sendTransform(transform);
    }

public:
    explicit TFDynaBroadcaster(const std::string &node_name /* args */) : Node(node_name)
    {
        // 1.创建广播对象
        broadcaster_ = std::make_shared<tf2_ros::TransformBroadcaster>(this);
        // 2 订阅乌龟
        pose_sub_ = this->create_subscription<turtlesim::msg::Pose>("/turtle1/pose",10,
        std::bind(&TFDynaBroadcaster::pub_tf,this,std::placeholders::_1));
    
        // 3回调中发布
    }
};
int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<TFDynaBroadcaster>("tf1_Dyna");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
};