#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/buffer.h"
#include "tf2_ros/transform_listener.h"
#include "tf2/LinearMath/Quaternion.h"
#include "turtlesim/msg/pose.hpp"
#include "geometry_msgs/msg/point_stamped.hpp"
#include <chrono>
using namespace std::chrono_literals;
class TFListener : public rclcpp::Node
{
private:
    std::unique_ptr<tf2_ros::Buffer> buffer_;
    std::shared_ptr<tf2_ros::TransformListener> listener_;
    rclcpp::TimerBase::SharedPtr timer_;
    void on_time()
    {
        try
        {
            auto transformStamped = buffer_->lookupTransform("camera", "leaser", tf2::TimePointZero);
            RCLCPP_INFO(rclcpp::get_logger("rclcpp"), "转换结果");
            RCLCPP_INFO(this->get_logger(), "父类坐标系：%s", transformStamped.header.frame_id.c_str());
            RCLCPP_INFO(this->get_logger(), "子类坐标系：%s", transformStamped.child_frame_id.c_str());
            RCLCPP_INFO(this->get_logger(), "坐标：%.2f，%.2f，%.2f", transformStamped.transform.translation.x,
                        transformStamped.transform.translation.y,
                        transformStamped.transform.translation.z);
        }
        catch (const tf2::LookupException &e)
        {
            RCLCPP_INFO(this->get_logger(), "变换异常：%s", e.what());
        }
    }

public:
    explicit TFListener(const std::string &node_name /* args */) : Node(node_name)
    {
        buffer_ = std::make_unique<tf2_ros::Buffer>(this->get_clock());
        timer_ = this->create_wall_timer(1000ms, std::bind(&TFListener::on_time, this));
        listener_ = std::make_shared<tf2_ros::TransformListener>(*buffer_, this);
        RCLCPP_INFO(this->get_logger(), "TF Listener started");
    }
};
int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<TFListener>("tf1_listener");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
};