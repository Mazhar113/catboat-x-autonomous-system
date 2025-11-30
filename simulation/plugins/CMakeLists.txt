cmake_minimum_required(VERSION 3.5)
project(catboat_thruster_plugin)

find_package(gazebo REQUIRED)
find_package(roscpp REQUIRED)
find_package(geometry_msgs REQUIRED)

include_directories(${GAZEBO_INCLUDE_DIRS} ${catkin_INCLUDE_DIRS})
link_directories(${GAZEBO_LIBRARY_DIRS})

add_library(CatboatThrusterPlugin SHARED CatboatThrusterPlugin.cpp)
target_link_libraries(CatboatThrusterPlugin ${GAZEBO_LIBRARIES} ${catkin_LIBRARIES})
