import datetime
import rclpy                     #ROS 2のクライアントのためのライブラリ
from rclpy.node import Node      #ノードを実装するためのNodeクラス（クラスは第10回で）
from person_msgs.srv import GetTime   #通信の型（16ビットの符号付き整数）

class Talker(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("talker") #Nodeのオブジェクトとしての初期化
        self.srv = self.create_service(GetTime, "query", self.cb)

    def cb(self, request, response):             #変更: コールバックをメソッドに（classの中に書く）
            now = datetime.datetime.now()
            if request.format == "time":
                response.current_time = now.strftime("%H:%M:%S")
            else:
                response.current_time = now.strftime("%Y-%m-%d %H:%M:%S")
            return response

def main():
    rclpy.init()              #変更: ここで初期化
    node = Talker()           #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)          #あとは__init__が呼ばれてすべてが動き出す
