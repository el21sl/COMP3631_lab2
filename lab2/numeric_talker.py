import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int8


class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.publisher = self.create_publisher(Int8, 'numeric_chatter', 10)
        timer_in_seconds = 0.1
        self.timer = self.create_timer(timer_in_seconds, self.talker_callback)
        self.num_counter = 0

    def talker_callback(self):
        # 8 bit numeric counter, reset at 128
        msg_nc = Int8()
        msg_nc.data = self.num_counter
        self.publisher.publish(msg_nc)
        self.get_logger().info(f'Publishing: {msg_nc.data}')
        self.num_counter += 1
        if self.num_counter == 128: 
           self.num_counter = 0

def main(args=None):
    rclpy.init(args=args)

    talker = Talker()
    rclpy.spin(talker)


if __name__ == '__main__':
    main()


