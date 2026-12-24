import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def yaw_to_quaternion(yaw: float):
    return (0.0, 0.0, math.sin(yaw / 2.0), math.cos(yaw / 2.0))


class ParamReader(Node):
    def __init__(self):
        super().__init__('gezgin_node')
        self.declare_parameter('waypoints', [0.0, 0.0, 0.0])


def main(args=None):
    rclpy.init(args=args)
    param_node = ParamReader()
    raw = param_node.get_parameter('waypoints').value

    flat = [float(x) for x in raw]
    waypoints = [flat[i:i + 3] for i in range(0, len(flat) - 2, 3)]

    navigator = BasicNavigator()
    navigator.waitUntilNav2Active()

    for idx, (x, y, yaw) in enumerate(waypoints, start=1):
        qx, qy, qz, qw = yaw_to_quaternion(yaw)
        goal = PoseStamped()
        goal.header.frame_id = 'map'
        goal.header.stamp = navigator.get_clock().now().to_msg()
        goal.pose.position.x = x
        goal.pose.position.y = y
        goal.pose.orientation.x = qx
        goal.pose.orientation.y = qy
        goal.pose.orientation.z = qz
        goal.pose.orientation.w = qw

        param_node.get_logger().info(f'[{idx}/{len(waypoints)}] Hedefe gidiliyor: ({x}, {y}, yaw={yaw})')
        navigator.goToPose(goal)

        while not navigator.isTaskComplete():
            rclpy.spin_once(param_node, timeout_sec=0.2)

        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            param_node.get_logger().info(f'[{idx}] Basarili: noktaya varildi.')
        elif result == TaskResult.CANCELED:
            param_node.get_logger().warn(f'[{idx}] Iptal edildi.')
        else:
            param_node.get_logger().error(f'[{idx}] Basarisiz oldu.')

    param_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
