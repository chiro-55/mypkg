import rclpy                     #ROS 2のクライアントのためのライブラリ
from rclpy.node import Node      #ノードを実装するためのNodeクラス（クラスは第10回で）
from std_msgs.msg import Int16   #通信の型（16ビットの符号付き整数）


class Talker(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("talker") #Nodeのオブジェクトとしての初期化
        self.pub = self.create_publisher(Int16, "countup", 10)
        self.create_timer(0.5, self.cb)
        self.n = 0

    def cb(self):                #タイマーで定期的に呼ばれるコールバック関数
        msg = Int16()            #メッセージの「オブジェクト」
        msg.data = self.n        #msgの持つdataにnを入れる
        self.pub.publish(msg)    #pubの持つpublishでメッセージ送信（パブリッシュ）
        self.n += 1


def main():
    rclpy.init()
    node = Talker()             #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)            #実行（無限ループ。タイマーや送受信を処理し続ける）

