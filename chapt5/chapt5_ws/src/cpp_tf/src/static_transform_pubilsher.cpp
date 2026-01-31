#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/static_transform_broadcaster.h"
#include "tf2/LinearMath/Quaternion.h"
class TFStaticBroadcaster : public rclcpp::Node
{
private:
    std::shared_ptr<tf2_ros::StaticTransformBroadcaster> broadcaster_;
    void pub_static_tf(char *argv[])
    {
        geometry_msgs::msg::TransformStamped transform;
        transform.header.stamp = this->now();
        transform.header.frame_id = argv[7];
        transform.child_frame_id = argv[8];
        transform.transform.translation.x = atof(argv[1]);
        transform.transform.translation.y = atof(argv[2]);
        transform.transform.translation.z = atof(argv[3]);
        tf2::Quaternion qtn;
        qtn.setRPY(atof(argv[4]), atof(argv[5]), atof(argv[6]));
        transform.transform.rotation.x = qtn.x();
        transform.transform.rotation.y = qtn.y();
        transform.transform.rotation.z = qtn.z();
        transform.transform.rotation.w = qtn.w();
        broadcaster_->sendTransform(transform);
    }

public:
    explicit TFStaticBroadcaster(char *argv[], const std::string &node_name /* args */) : Node(node_name)
    {
        // 1.创建广播对象
        broadcaster_ = std::make_shared<tf2_ros::StaticTransformBroadcaster>(this);
        // 2 组织发布数据
        pub_static_tf(argv);
    }
};
int main(int argc, char *argv[])
{
    if (argc != 9)
    {
        RCLCPP_ERROR(rclcpp::get_logger("rclcpp"), "传入参数不合法");
        return 1;
    }
    rclcpp::init(argc, argv);
    auto node = std::make_shared<TFStaticBroadcaster>(argv, "tf1_static");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
};