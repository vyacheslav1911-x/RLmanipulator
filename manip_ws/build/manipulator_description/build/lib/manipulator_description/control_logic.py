import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math # Added for smoother movement

class Commander(Node):
    def __init__(self):
        super().__init__('commander_publisher')
        # Correct topic: 'joint_states'
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        timer_period = 0.05 # Faster update for smoother animation
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0.0

    def timer_callback(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['hip', 'shoulder', 'elbow']

        # Use math.sin to keep movement within URDF limits (-1.57 to 1.57)
        hip_pos = math.sin(self.i)       # Swings left and right
        shoulder_pos = math.sin(self.i) * 0.5  # Subtle tilt
        elbow_pos = math.cos(self.i) * 0.8     # Bending movement
        
        msg.position = [hip_pos, shoulder_pos, elbow_pos]
        
        self.publisher_.publish(msg)
        self.i += 0.05 # Increment time/step