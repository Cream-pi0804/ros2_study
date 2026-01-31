#include "rclcpp/rclcpp.hpp"

class person_node : public rclcpp ::Node
{
private:
    std::string name_;
    int age_; /* data */
public:
    person_node(const std::string &node_name, const std::string &name, const int &age)
        : Node(node_name)
    {
        this->name_ = name;
        this->age_ = age;
    };
    void eat(const std::string &food_name)
    {
        RCLCPP_INFO(this->get_logger(),"我是%s，%d岁，爱吃%s", this->name_.c_str(),
                    this->age_, food_name.c_str());
    };
};
int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<person_node>("person_node","szhang",18);
    node->eat("fish");
    RCLCPP_INFO(node->get_logger(), "hello,cpp");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}