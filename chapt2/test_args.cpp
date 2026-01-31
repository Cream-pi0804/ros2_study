#include "iostream"
int main(int argc, char **argv)
{
    std::cout << "参数数量=" << argc << std::endl;
    std::cout << "程序名字=" << argv[0] << std::endl;
    std::string arg = argv[1];
    if (arg == "--help")
    {
        std::cout << "帮助" << std::endl;
    }
    return 0;
}