# Goofish - Json

### 介绍
本项目基于 火山软件开发平台 [64位] 开发。

### 描述
使用 Reqable [黄鸟] 重定向，获取 咸鱼 搜索时的 信息内容，提取商品 标题/价格/id 给 ai 来快速分析。

##### 注意：咸鱼有反爬机制，所以获取信息后，在咸鱼中会被拒绝。

### 使用教程
1. 将 [reqable.config](reqable-rewrites.config) 导入于 Reqable 中的 "工具" > "重写"
2. [搜索商品](https://goofish.com/)
3. 打开 [Goofish.exe](Goofish.exe) 后 "刷新搜索页"
4. 暂停 Reqable 的 "重写" 功能

### 重复使用
1. [搜索商品](https://goofish.com/)
2. 开启 Reqable 的 "重写" 功能
3. 刷新搜索页

### 使用完成
1. 输出一个类似于 [OPPO Reno9 Pro+ [1].json](OPPO%20Reno9%20Pro%2B%20%5B1%5D.json) 的文件
2. 对商品提出要求，列如 [ai-table.txt](ai-table.txt)
3. 把要求和商品信息发送给 ai 来分析

### 开源来源
https://gitee.com/newNP/goofish_-json/
https://github.com/NirvanaTec/Goofish_Json/