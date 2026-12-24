# tb3_gezgin_py

ROS 2 Humble ve Nav2 (`nav2_simple_commander` / `BasicNavigator`) kullanılarak TurtleBot3 Burger için haritada 5 noktaya otonom gezinme paketi.

## Ekran Görüntüsü
![RViz2 ve 5 Nokta Çıktısı](rviz2.png)

## Paket Yapısı
- `tb3_gezgin_py/gezgin.py`: `waypoints.yaml` parametresindeki 5 hedefi sırayla Nav2'ye gönderen düğüm.
- `config/waypoints.yaml`: 5 noktalık koordinat ve `yaw` listesi.
- `maps/map.pgm`, `maps/map.yaml`: `turtlebot3_world` SLAM haritası.
- `rviz2.png`: Nav2 harita/rota ve 5/5 tamamlanma terminal çıktısı.

## Çalıştırma (3 Terminal)
1. **Gazebo:**
   ```bash
   source /opt/ros/humble/setup.bash
   export ROS_DOMAIN_ID=30
   export TURTLEBOT3_MODEL=burger
   ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
   
2. **Nav2 + RViz2:**
   ```bash
   source /opt/ros/humble/setup.bash
   export ROS_DOMAIN_ID=30
   export TURTLEBOT3_MODEL=burger
   ros2 launch turtlebot3_navigation2 navigation2.launch.py       use_sim_time:=True map:=$HOME/turtlebot3_ws/src/tb3_gezgin_py/maps/map.yaml

4. **Gezgin Düğümü:**
   ```bash
   source /opt/ros/humble/setup.bash
   export ROS_DOMAIN_ID=30
   export TURTLEBOT3_MODEL=burger
   export AMENT_PREFIX_PATH="$HOME/turtlebot3_ws/install/tb3_gezgin_py: $AMENT_PREFIX_PATH"
   export PYTHONPATH="$HOME/turtlebot3_ws/install/tb3_gezgin_py/lib/python3.10/site-packages:$PYTHONPATH"
   export PATH="$HOME/turtlebot3_ws/install/tb3_gezgin_py/lib/tb3_gezgin_py:$PATH"
   ros2 run tb3_gezgin_py gezgin --ros-args --params-file ~/turtlebot3_ws/src/tb3_gezgin_py/config/waypoints.yaml
   
## Not:
   Ders materyalindeki engel_kacin.py reaktif engel kaçınma örneğidir; bu pakette harita ve maliyet haritası (costmap) tabanlı 5 noktalı otonom gezinme uygulanmıştır.
