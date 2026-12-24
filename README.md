# mypkg

[![test](https://github.com/s25c1003qn-ops/mypkg/actions/workflows/test.yml/badge.svg)](https://github.com/s25c1003qn-ops/mypkg/actions/workflows/test.yml)

ROS 2のサービス通信を用いて現在時刻を取得・表示するパッケージです。

## 概要
* **talker（サーバー）**: クライアントからのリクエストに応じて現在の日時、または時刻のみを返します。
* **listener（クライアント）**: `talker` にリクエストを送り、取得した現在時刻を表示します。

## 必要な環境・依存パッケージ
* Ubuntu 24.04 LTS
* python 3.12
* ROS 2 Jazzy
* [person_msgs](https://github.com)（独自サービス型 `GetTime.srv` を定義したパッケージ）

## インストールとビルド
ROS 2のワークスペース（`~/ros2_ws/src`）に本リポジトリと `person_msgs` をクローンしてビルドします。

```bash
cd ~/ros2_ws/src
git clone https://github.com
git clone https://github.com
cd ~/ros2_ws
colcon build
source ~/.bashrc
```

## 実行方法
2つのターミナルを開いてそれぞれ実行します。

### 1. サーバー（talker）の起動
```bash
ros2 run mypkg talker
```

### 2. クライアント（listener）の実行
* **日時（年-月-日 時:分:秒）を取得する場合**
  ```bash
  ros2 run mypkg listener
  ```
* **時刻（時:分:秒）のみを取得する場合**
  ```bash
  ros2 run mypkg listener time
  ```

## 著作権とLICENSE
* このソフトウェアパッケージは，3条項BSDライセンスの下，再頒布および使用が許可されます．
- このパッケージのコードは、下記のスライド（CC BY-SA 4.0 by Taro Suzuki）のものを、
  本人の許可を得て自身の著作としたものです。
    - https://github.com/tarolab-cit/lectures/tree/main/robosys2026
* © 2026 Toshiaki Abe
