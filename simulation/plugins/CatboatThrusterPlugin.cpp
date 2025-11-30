#include <gazebo/gazebo.hh>
#include <gazebo/physics/physics.hh>
#include <gazebo/common/common.hh>
#include <gazebo/transport/transport.hh>
#include <ros/ros.h>
#include <geometry_msgs/Twist.h>

namespace gazebo
{
  class CatboatThrusterPlugin : public ModelPlugin
  {
  public:
    CatboatThrusterPlugin() : ModelPlugin() {}
    virtual void Load(physics::ModelPtr _model, sdf::ElementPtr _sdf)
    {
      model = _model;
      if (!ros::isInitialized())
      {
        int argc = 0;
        ros::init(argc, nullptr, "catboat_thruster_plugin_node");
      }
      this->rosNode.reset(new ros::NodeHandle("catboat_thruster_plugin"));
      this->sub = this->rosNode->subscribe("/cmd_vel", 1, &CatboatThrusterPlugin::OnCmdVel, this);
      gzdbg << "CatboatThrusterPlugin loaded" << std::endl;
    }

    void OnCmdVel(const geometry_msgs::Twist::ConstPtr &msg)
    {
      // Convert cmd_vel to forces/torques and apply to model links.
      double fx = msg->linear.x * 100.0; // placeholder mapping
      model->GetLink()->AddForce(math::Vector3(fx, 0, 0));
    }

  private:
    physics::ModelPtr model;
    std::unique_ptr<ros::NodeHandle> rosNode;
    ros::Subscriber sub;
  };

  GZ_REGISTER_MODEL_PLUGIN(CatboatThrusterPlugin)
}
