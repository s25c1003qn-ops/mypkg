import sys
import rclpy
from rclpy.node import Node
from person_msgs.srv import GetTime


class Listener(Node):

    def __init__(self):
        super().__init__("listener")
        self.client = self.create_client(GetTime, "query")
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("待機中")

    def send_request(self, fmt):
        req = GetTime.Request()
        req.format = fmt
        self.future = self.client.call_async(req)

def main():
    rclpy.init()
    node = Listener()
    fmt = sys.argv[1] if len(sys.argv) > 1 else ""
    node.send_request(fmt)

    while rclpy.ok():
        rclpy.spin_once(node)
        if node.future.done():
            try:
                response = node.future.result()
            except Exception as e:
                node.get_logger().info("呼び出し失敗 %r" % (e,))
            else:
                node.get_logger().info("Listen: %s" % response.current_time)
            break

    node.destroy_node()
    rclpy.shutdown()
