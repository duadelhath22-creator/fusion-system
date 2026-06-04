import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class LidarSensorNode(Node):
    def __init__(self):
        super().__init__('lidar_sensor')
        self.publisher_ = self.create_publisher(Float32, '/sensor/lidar_proximity', 10)
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info("Lidar Proximity Node Started.")

    def timer_callback(self):
        msg = Float32()
        msg.data = random.uniform(0.1, 2.0)  # Simulate distance range in meters
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published Proximity: {msg.data:.2f} m")

def main(args=None):
    rclpy.init(args=args)
    node = LidarSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
