#!/usr/bin/env python3
# -*- coding: utf-8 -*-
 
import sys
import os
import time
import rospy
import random #随机
from gazebo_msgs.srv import SpawnModel, DeleteModel
from gazebo_msgs.msg import ModelState
from geometry_msgs.msg import Pose, Point, Quaternion
 
def load_model(model_path):
    with open(model_path, 'r') as model_file:
        model_xml = model_file.read()
    return model_xml
 
def spawn_model(model_name, model_xml, pose, reference_frame="world"):
    rospy.wait_for_service('/gazebo/spawn_sdf_model')
    try:
        spawn_model_prox = rospy.ServiceProxy('/gazebo/spawn_sdf_model', SpawnModel)
        spawn_model_prox(model_name, model_xml, "", pose, reference_frame)
        rospy.loginfo("Model {} spawned successfully".format(model_name))
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: {}".format(e))
 
def delete_model(model_name):
    rospy.wait_for_service('/gazebo/delete_model')
    try:
        delete_model_prox = rospy.ServiceProxy('/gazebo/delete_model', DeleteModel)
        delete_model_prox(model_name)
        rospy.loginfo("Model {} deleted successfully".format(model_name))
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: {}".format(e))
 
if __name__ == "__main__":
    rospy.init_node('spawn_random_models_node')

    # 模型名称和路径配置
model_configs = [
        {"name_prefix": "fruit", "variants": ["1", "2", "3"], "path_template": "/home/exiang/.gazebo/models/fruit{}_board/model.sdf"},
        {"name_prefix": "vage", "variants": ["1", "2", "3"], "path_template": "/home/exiang/.gazebo/models/vage{}_board/model.sdf"},
        {"name_prefix": "dessert", "variants": ["1", "2", "3"], "path_template": "/home/exiang/.gazebo/models/dessert{}_board/model.sdf"}
        # {"name_prefix": "stop", "variants": [""], "path_template": "/home/lut_108/.gazebo/models/stop_board/model.sdf"}  # 单独处理stop_board
    ]

        # 加载所有模型变体
models = []
for config in model_configs:
        for variant in config["variants"]:
            model_path = config["path_template"].format(variant)
            model_name = f"{config['name_prefix']}{variant}_board"  # 例如: fruit1_board
            models.append({
                "name": model_name,
                "model_xml": load_model(model_path),
                "category": config["name_prefix"]  # 用于分类（fruit/vage/dessert/stop）
            })

    # 房间范围和生成规则配置
rooms = [
        {"name": "A", "x_range": (2.30, 2.80), "y_range":(-2.47, -1.97)},
        {"name": "B", "x_range": (0.75, 1.25), "y_range": (-1.75, -1.25)},
        {"name": "C", "x_range": (0.75, 1.25), "y_range": (-3.23, -2.73)},
    ]

    # 确保模型类型不会重复
available_models = models.copy()

for room in rooms:
        # 随机选择未使用的模型
        selected_model = random.choice(available_models)
        available_models.remove(selected_model)  # 移除已使用的模型

        # 随机生成模型位置
        pose = Pose()
        pose.position = Point(
            x=random.uniform(*room["x_range"]),
            y=random.uniform(*room["y_range"]),
            z=0
        )
        pose.orientation = Quaternion(x=0, y=0, z=0, w=1)

        # 生成模型
        spawn_model(selected_model["name"], selected_model["model_xml"], pose)
        rospy.loginfo(f"Spawned {selected_model['name']} in room {room['name']} at {pose.position}")
