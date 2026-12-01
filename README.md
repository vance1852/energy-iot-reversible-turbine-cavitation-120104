# 可逆泵轮的空化与含气区间复测

fixtures/program.txt 保存工位规程。fixtures/records.json 保存与之对应的合成设备能力及记录。

## 交换约定

head 用虚拟米，rate 用合成流量每拍，budget 为剩余模拟体积。position 是实方向；pressure 的 diffSign 给压力确认。view 给实际观测腔，null 表明未证。airFront 给旧气团可能的累计体积界，testTicks 为可用于探查的控台窗口。

## 读取资料

fixtures/wire.json 含两次 TCP 连接的分片，十六进制内容拼接后为 UTF-8 的换行分隔 JSON。测试只用回环地址重新传送字节。channel 标明记录种类，session 是来源局部键，record 为原记录。分片边界没有消息含义。

使用 Python 3.11.2 和标准库。运行 python3 -m unittest discover 核对输入及回环通信，运行 python3 read_input.py 查看输入摘要。读取入口也接受同结构资料目录。manifest.json 保存规程和记录原件的 SHA-256。
