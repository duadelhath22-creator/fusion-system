import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class ImuSensorNode(Node):
    def __init__(self):
        super().__init__('imu_sensor')
        self.publisher_ = self.create_publisher(Float32, '/sensor/imu_tilt', 10)
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info("IMU Sensor Node Started.")

    def timer_callback(self):
        msg = Float32()
        msg.data = random.uniform(0.0, 45.0)  # Simulate pitch tilt angle in degrees
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published Tilt: {msg.data:.1f}°")

def main(args=None):
    rclpy.init(args=args)
    node = ImuSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
