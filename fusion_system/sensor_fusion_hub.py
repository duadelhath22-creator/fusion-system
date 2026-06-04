import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class SensorFusionHub(Node):
    def __init__(self):
        super().__init__('sensor_fusion_hub')
        # Dual subscriptions:
        self.tilt_sub_ = self.create_subscription(
            Float32, '/sensor/imu_tilt', self.tilt_callback, 10)
        self.prox_sub_ = self.create_subscription(
            Float32, '/sensor/lidar_proximity', self.prox_callback, 10)
        
        # Initialize state variables
        self.current_tilt = 0.0
        self.current_proximity = 2.0
        self.get_logger().info("Sensor Fusion Hub Node Started.")

    def tilt_callback(self, msg):
        self.current_tilt = msg.data
        self.fuse_data()

    def prox_callback(self, msg):
        self.current_proximity = msg.data
        self.fuse_data()

    def fuse_data(self):
        # Safety Decision Logic based on combined data
        if self.current_tilt > 30.0 and self.current_proximity < 0.4:
            self.get_logger().fatal(f"💥 DANGER: High Tilt ({self.current_tilt:.1f}°) AND Obstacle ({self.current_proximity:.2f}m)!")
        elif self.current_tilt > 30.0:
            self.get_logger().warn(f"⚠️ HAZARD: High Tilt Angle detected: {self.current_tilt:.1f}°")
        elif self.current_proximity < 0.4:
            self.get_logger().warn(f"🚧 HAZARD: Obstacle detected: {self.current_proximity:.2f}m")
        else:
            self.get_logger().info(f"⚙️ Status OK | Tilt: {self.current_tilt:.1f}° | Proximity: {self.current_proximity:.2f}m")

def main(args=None):
    rclpy.init(args=args)
    node = SensorFusionHub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
