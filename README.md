# new-race
## 环境搭建

### 【1】仿真功能包创建，⾸先创建⼀个⼯作空间⽂件夹

```
sudo mkdir gazebo_test_ws
```

### 【2】将src文件放在 gazebo_test_ws 文件夹下

```
cd gazebo_test_ws
catkin_make
source devel/setup.bash
```

### 【3】将model文件夹放在.gazebo 文件夹下

由于.gazebo文件夹在ubuntu中属于隐藏文件，所以我们先要打开显示隐藏的文件夹
<img width="4464" height="2438" alt="d6239b0e5d2012e2d8657acee7ff6302" src="https://github.com/user-attachments/assets/d751df99-9ec5-4801-a06f-9c1d677f97b3" />
将model文件夹放到.gazebo文件夹下面
<img width="2340" height="1162" alt="cc117fb81a5cd88c1237567fe93f4cbd" src="https://github.com/user-attachments/assets/4af13063-dd28-4330-ad80-6e64fafb56fc" />

## 环境运行

### 【1】启动仿真环境

```
roslaunch gazebo_pkg race.launch
```

### 【2】随机生成三个识别板

```
cd gazebo_test_ws/src/gazebo_pkg/script
python3 random_model_for_room.py
```

请注意不要修改random_model_for_room.py中的内容！！在测评时，我会重新上传这个文件以防止部分同学通过修改随机生成识别板的文件来偷懒。

