#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/transform_broadcaster.h"
#include "tf2/LinearMath/Quaternion.h"
#include "turtlesim/msg/pose.hpp"
#include "geometry_msgs/msg/point_stamped.hpp"
#include <chrono>
using namespace std::chrono_literals;
class TFPointBroadcaster : public rclcpp::Node
{
private:
    double x = 0;
    std::shared_ptr<tf2_ros::TransformBroadcaster> broadcaster_;
    rclcpp::Publisher<geometry_msgs::msg::PointStamped>::SharedPtr point_sub_;
    rclcpp::TimerBase::SharedPtr timer_;
    void sub_tf()
    {
        geometry_msgs::msg::PointStamped transform;
        transform.header.stamp = this->now();
        transform.header.frame_id = "laser_link";
        x += 0.1;
        transform.point.x = x;
        transform.point.y = 0;
        transform.point.z = 0;
        point_sub_->publish(transform);
    }

public:
    explicit TFPointBroadcaster(const std::string &node_name /* args */) : Node(node_name)
    {
        point_sub_ = this->create_publisher<geometry_msgs::msg::PointStamped>("point1", 10);
        timer_ = this->create_wall_timer(1000ms, std::bind(&TFPointBroadcaster::sub_tf, this));
        RCLCPP_INFO(this->get_logger(), "TF Point Broadcaster started");
    }
};
int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<TFPointBroadcaster>("tf1_Point");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
};