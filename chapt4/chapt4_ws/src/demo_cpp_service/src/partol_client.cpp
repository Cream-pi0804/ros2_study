#include "rclcpp/rclcpp.hpp"
#include "chapt4_interfaces/srv/partol.hpp"
#include <chrono>
#include <ctime>
#include "rcl_interfaces/msg/parameter.hpp"
#include "rcl_interfaces/msg/parameter_value.hpp"
#include "rcl_interfaces/msg/parameter_type.hpp"
#include "rcl_interfaces/srv/set_parameters.hpp"

using SetP = rcl_interfaces::srv::SetParameters;
using Partol = chapt4_interfaces::srv::Partol;
using namespace std::chrono_literals;
class PartolClient : public rclcpp::Node
{
private:
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Client<Partol>::SharedPtr partol_client_;

public:
    PartolClient() : Node("turtle")
    {
        srand(time(NULL));
        partol_client_ = this->create_client<Partol>("partol");
        timer_ = this->create_wall_timer(10s, [&]() -> void
                                         {
                                             while (!this->partol_client_->wait_for_service(1s))
                                             {
                                                 if (!rclcpp::ok())
                                                 {
                                                     /* code */ RCLCPP_ERROR(this->get_logger(), "等待服务上线过程");
                                                     return;
                                                 }
                                                 RCLCPP_INFO(this->get_logger(), "等待服务");
                                             }
                                            auto request = std::make_shared<Partol::Request>();
                                            request->target_x = rand() % 15;
                                            request->target_y = rand() % 15;
                                            RCLCPP_INFO(this->get_logger(), "准备好目标点%f，%f",request->target_x,request->target_y); 
                                            this->partol_client_->async_send_request(request,[&]
                                                (rclcpp::Client<Partol>::SharedFuture result_future)->void{
                                                auto response = result_future.get();
                                                if(response->result==Partol::Response::FAIL){
                                                    RCLCPP_INFO(this->get_logger(), "请求失败"); 
                                                }
                                                if(response->result==Partol::Response::SUCCESS){
                                                    RCLCPP_INFO(this->get_logger(), "请求成功"); 
                                                }

                                            }); });
    }
    SetP::Response::SharedPtr call_set_parameters(rcl_interfaces::msg::Parameter &param)
    {
        auto param_client_ = this->create_client<SetP>("/turtle_control/set_parameters");
        while (!this->partol_client_->wait_for_service(1s))
        {
            if (!rclcpp::ok())
            {
                /* code */ RCLCPP_ERROR(this->get_logger(), "等待服务上线过程");
                return nullptr;
            }
            RCLCPP_INFO(this->get_logger(), "等待服务");
        }
        auto request = std::make_shared<SetP::Request>();
        request->parameters.push_back(param);
        auto furture = param_client_->async_send_request(request);
        rclcpp::spin_until_future_complete(this->get_node_base_interface(), furture);
        auto response = furture.get();
        return response;
    }
    void update_seiver_para_k(double k)
    {
        auto param = rcl_interfaces::msg::Parameter();
        param.name = "k";
        auto param_value = rcl_interfaces::msg::ParameterValue();
        param_value.type = rcl_interfaces::msg::ParameterType::PARAMETER_DOUBLE;
        param_value.double_value = k;
        param.value = param_value;
        auto response = this->call_set_parameters(param);
        if (response==NULL)
        {
            RCLCPP_INFO(this->get_logger(), "fail");
            return;
        }
        for (auto result:response->results)
        {
            if (result.successful==false)
            {
                RCLCPP_INFO(this->get_logger(), "fail");
            }else
            {
                RCLCPP_INFO(this->get_logger(), "success");
            }
            
        }
        
        
    }
};
int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<PartolClient>();
    node->update_seiver_para_k(3);
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
};