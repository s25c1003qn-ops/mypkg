import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16

class Listener(Node):
    def __init__(self):
        super().__init__("Listener")
        self.sub = self.create_subscription(Int16, "countup", self.cb, 10)
        self.n = 0

    def cb(self, msg):
        self.get_logger().info("Listen: %d" % msg.data)

def main():
    rclpy.init()              #変更: ここで初期化
    node = Listener()           #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)
