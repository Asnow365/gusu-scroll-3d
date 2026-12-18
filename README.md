# 姑苏繁华图 · 三维长卷

[**下载全卷三维模型**](https://raw.githubusercontent.com/Asnow365/gusu-scroll-3d/main/model/Gusu.glb)　·　[观看 24 秒昼夜展示片](https://raw.githubusercontent.com/Asnow365/gusu-scroll-3d/main/media/Gusu.mp4)　·　[展开三万像素长图](https://raw.githubusercontent.com/Asnow365/gusu-scroll-3d/main/media/Gusu-30K.jpg)　·　[下载完整工程](https://github.com/Asnow365/gusu-scroll-3d/archive/refs/heads/main.zip)

沿着清代徐扬《姑苏繁华图》的展卷方向，从右端灵岩山脚出发。木渎的戏台临水而立，长堤横过湖面。再往左，船只渐密，城墙转折，过阊门，沿山塘街抵达虎丘。

<a href="media/River.webp"><img width="100%" src="media/River.webp" alt="水市日景，沿护城河望向石拱桥，帆船和篷船在水面轻摇"></a>

### 月上阊门

<a href="media/City.webp"><img width="100%" src="media/City.webp" alt="月光映过城墙和石桥，临水商铺与城楼亮灯"></a>

## 沿卷游览

整座场景装在一个 [Gusu.glb](model/Gusu.glb) 中。相机从灵岩山一侧连续行至虎丘，全程两分钟。浏览时可随时中断巡游，转向、俯身看桥或抬高视角。上方两张动图和展示片均从本工程的三维几何渲染。

下载并解压工程，用支持 WebGL 2 的浏览器打开 `index.html`，选择 `model/Gusu.glb`。也可以在工程目录启动本地服务，浏览器会自动载入模型。

```sh
python3 -m http.server 3000 --bind 127.0.0.1
```

[从卷首巡游](http://127.0.0.1:3000/#tour)　·　[从水市自由取景](http://127.0.0.1:3000/)

- 横向拖动或用左右键沿卷移动。上下拖动调俯仰，右键拖动环绕，滚轮或双指捏合缩放。
- 空格启停巡游，N 切换昼夜，R 回到水市，H 隐藏或恢复界面。底部地名可以直接移动到对应位置。
- 在 Blender 中导入 glTF 2.0，设为每秒 24 帧，画幅 13∶6，选择「自灵岩至虎丘」为活动相机，播放第 0 至 2880 帧。

## 从山寺到灯市

[![灵岩山寺与山下田圃](media/Lingyan.jpg)](media/Lingyan.jpg)

[![木渎戏台与水边人家](media/Mudu.jpg)](media/Mudu.jpg)

[![七孔长堤与远岸村舍](media/Causeway.jpg)](media/Causeway.jpg)

[![城墙下的水市和三孔桥](media/Port.jpg)](media/Port.jpg)

[![阊门、瓮城与街市](media/Changmen.jpg)](media/Changmen.jpg)

[![日落山塘与画舫](media/Shantang.jpg)](media/Shantang.jpg)

[![月下城门和两岸灯火](media/Lanterns.jpg)](media/Lanterns.jpg)

[![虎丘斜塔与水边寺院](media/Huqiu.jpg)](media/Huqiu.jpg)

## 原画与重建范围

徐扬于乾隆二十四年（1759）绘制此卷，原名《盛世滋生图》，现藏辽宁省博物馆。模型参照[全卷图像](https://commons.wikimedia.org/wiki/File:Prosperous_Suzhou.jpg)、[水运局部](https://commons.wikimedia.org/wiki/File:Xu_Yang_-_Commerce_on_the_water.jpg)、[阊门街市局部](https://commons.wikimedia.org/wiki/File:Xu_Yang_-_Changmen_street_in_Suzhou.jpg)及[展览说明](https://www.info.gov.hk/gia/general/200909/24/P200909240131.htm)。

原画采用散点透视。这里按画面横向位置布置地标，在统一岸线两侧接合山势、街道、庭院和桥梁。河道的连续走向、纵深、建筑背面和受遮挡的景物由建模时推定，街巷、人物和舟船采用程序化造型。昼夜与灯火为创作性演绎。整卷范围与地标次序可对照原画，建筑数量、面貌和地理尺度有差异。

模型包含 1,682,371 个三角面、一个场景根节点和 211 艘可独立编辑的船。船体随波起伏并小幅偏转，岸上市民及船工保持造型姿势。GLB 保存顶点色、船体动作和相机。实时水纹、倒影、远山、雾与灯光由网页和离线渲染器绘制，在通用模型查看器中的明暗和水面效果会有所不同。

## 复现与验证

预制模型、影片、动图及长图都可以直接下载。重新生成需要 Python 3.12、GNU Make、支持 C++17 的 g++、带 libx264 的 FFmpeg 和下列 Python 依赖。已在 Linux 上验证。

```sh
python3 -m pip install -r requirements.txt
make model
make check
make plates loops movie
```

- `src/ground.py` 定义贯通全卷的两岸曲线。`src/world.py` 在同一坐标系中生成各处景物，`src/export.py` 将全卷写入单个 GLB。
- `make check` 在一个摆动周期内取样 32 次，检查船体水平轮廓、河岸和码头采样点。此项检查未覆盖所有桅杆、人物和建筑构件。
- `make verify` 使用 Blender 4.3 验证导入后的面数、船只数量、运动周期及相机起止位置。`sha256sum -c SHA256SUMS` 可核对下载的原始交付文件。
- `src/canal.cpp` 与 `src/show.py` 输出 30,720 × 1,920 正交长图和八个透视机位。`src/music.py` 合成弦音、笛声、钟声与流水。展示片为 1440 × 624、24 帧每秒、H.264 和 AAC 立体声。
