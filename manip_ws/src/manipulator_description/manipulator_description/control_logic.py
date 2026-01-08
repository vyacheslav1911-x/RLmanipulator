import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState


class Commander(Node):
    def __init__(self):
        super().__init__('commander_publisher')
        self.publisher_ = self.create_publisher(JointState, 'joint_states',10)
        timer_period = 0.05
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0
    def timer_callback(self):
        msg = JointState()
        msg.name = ['hip', 'shoulder', 'elbow']

        msg.position = [(100+self.i),1.57, 1.57]
        msg.velocity =[(100+self.i), 1.0, 1.0 ]
        msg.effort = [(100+self.i), 30, 30]
        
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published JointState: {msg.position}")
        self.i += 1
def main():
    rclpy.init()
    node = Commander()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
