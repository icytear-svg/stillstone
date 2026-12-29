# 《光与石》资料来源、改编与署名

[制作手记](FILM.zh-CN.md) · [代码与复现实验](../README.md)

这份清单对应 160 秒版《光与石 · 从奠基到夜幕》。工程史、可编辑几何、图像改编及取景观察分开列出。片中 2026 年的节点为主塔外部封顶。约 00:58 起的完整十八塔和后续飞行均为建成构想。独立制作，未获官方背书。

## 1　历史与建筑

圣家堂建造基金会 Fundació Junta Constructora del Temple Expiatori de la Sagrada Família

- [工程年表](https://sagradafamilia.org/en/history-of-the-temple) · 1882 年奠基，首任建筑师 Francisco de Paula del Villar。Antoni Gaudí 于 1883 年接手。1925 年 11 月 30 日圣巴尔纳伯钟塔落成，成为高迪生前唯一看到落成的钟塔。他于 1926 年 6 月 10 日去世。年表也用于核对 2010、2021、2023 及 2026 年节点。
- [2026 年 2 月 20 日主塔公告](https://sagradafamilia.org/en/-/una-creu-que-arriba-al-cel-de-barcelona) · 耶稣基督塔达到 172.5 米，塔内工程仍将继续。[十字架结构](https://blog.sagradafamilia.org/en/tower-jesus-christ-cross/) · [组装顺序](https://blog.sagradafamilia.org/en/phases-construction-jesus-tower/)
- [2026 年 9 月工程简报](https://sagradafamilia.org/en/-/la-sagrada-familia-avanca-en-la-darrera-fase-de-construccio-del-temple-projectat-per-antoni-gaudi) · 主塔祝福礼后，荣耀立面与圣母升天小堂继续施工。
- [2026 年 12 月 23 日工程公告](https://sagradafamilia.org/en/-/generalitat-ajuntament-arquebisbat-i-sagrada-familia-segellen-l-alianca-per-a-la-culminacio-del-temple?redirect=%2Fen%2F) · 12 月 17 日签署协作协议，荣耀立面主要入口、台阶等尚待落实。全片不推定整体竣工日期。
- [第 2 册 · 建造史](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_02_20260227_digital_AF.pdf/0d058812-40b3-3329-445e-6a8c9edd3315) · [第 5 册 · 地下圣堂、后殿及小堂](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_05_20260227_digital_AF.pdf/c340aa2a-6e6f-9a66-cee1-a85808d77c80)
- [第 6 册 · 诞生立面](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_06_20260227_digital_AF.pdf/df0f7f01-0ebc-3bae-02a2-2e591e41a2ed) · [第 8 册 · 荣耀立面](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_08_20260227_digital_AF.pdf/5b1ae4de-8917-2c03-b419-9d28450194c7)
- [第 9 册 · 中殿与内部](https://sagradafamilia.org/documents/20142/1693653/SF_Quadern_09_20260227_digital_AF.pdf/a9b9f210-e8d3-c516-b1a4-9932bcb4ec9d) · [第 10 册 · 钟塔、采光塔与祭衣间](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_10_20260227_digital_AF.pdf/b2061581-3ab8-b179-44b6-7825004f4162)

## 2　建造段的几何来源

特别致谢 **Krish Nerkar** 的 [Casa de Llum](https://sagrada.krish.sh/) · [项目](https://github.com/krishnerkar/sagrada-familia) · [Blender 场景索引](https://github.com/krishnerkar/sagrada-familia/tree/main/blender) · [静态研究文件和校验表](https://github.com/krishnerkar/sagrada-familia/releases/tag/blender-studies) · [上游完整署名](https://github.com/krishnerkar/sagrada-familia/blob/main/CREDITS.md)。

| 静态研究文件 | 选用的部分 |
| --- | --- |
| The_vaults.blend | 地下圣堂拱券、放射状小堂及支撑 |
| The_apse.blend | 后殿窗饰、木脚手架与扶壁 |
| The_bell_towers.blend | 诞生立面、四座钟塔及部分支架 |
| The_Passion_facade.blend | 施工用的支架和斜撑 |
| Open_to_the_sky.blend | 受难立面、柱列和窗饰 |
| Looking_up.blend | 圣坛区域构件、墙面与彩窗 |

选取静态几何，经过拆分、尺度配准、分期组装、材质替换和重新布光。本片独立设计运镜、吊装动作和两个段落之间的过渡。没有剪入上游成片、音轨或摄影机动画。本仓库不提供这些工程、网格或原项目渲染文件，代码许可不覆盖它们。

上游测绘包括 **9of9** 的 [Nativity Facade](https://sketchfab.com/3d-models/sagrada-familia-nativity-facade-3af286db94cf4caf81aa4d2b30728ab0) 和 [Interior](https://sketchfab.com/3d-models/63504a8567a64befa946f5bbc1c48578)，以及 [ICGC Territorial LiDAR](https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-elevations/Territorial-LiDAR)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。原项目进行了配准、切分、几何调整和裁切。详细分项见上游署名，原作者为其他镜头列出的演员、车辆、录音和贴图不等同于本片的素材表。

## 3　六条影像参考

以下时间点属于原参考片，只用来观察和对照空间、材质、光线与机位。成片没有使用这些影片的画面或声音，塔身石材和塔冠釉瓷为程序材质。

- [像素好奇心](https://space.bilibili.com/3546378118629779) · [我给 gpt 6.3 astra 发了一条提示词，让它制作一段历史准确的电影级延时影像，呈现著名的圣家堂长达144年的建造过程。](https://www.bilibili.com/video/BV1NQCyzbEKr/)  
  约 01:51、01:58 的薄暮剪影和拉远。片尾改写为持续 24 秒的独立飞行。
- [Real Engineering](https://www.youtube.com/@RealEngineering) · [Sagrada Familia - Full Documentary](https://www.youtube.com/watch?v=UiPJbxryrkU)  
  约 11:35 看石百叶，20:25 看石料与果实装饰，22:20 看余晖与彩窗。
- [Barcelona Walker](https://www.youtube.com/@BarcelonaWalker) · [Inside the Sagrada Família ｜ Complete Interior & Exterior Tour ｜ Barcelona Walking Tour 4K](https://www.youtube.com/watch?v=zABKHoLP2_4)  
  约 10:42 的铜绿，13:01 的树荫，14:10 的斜柱。只查到分镜预览和部分可播放片段，细节与下一组门廊资料交叉核对。
- [Mandarin Tech](https://www.youtube.com/@Mandarintechmido) · [Spain Finally Completes Sagrada Familia After 144 Years Of Impossible Construction](https://www.youtube.com/watch?v=RCKBcSnQ25I)  
  约 00:14 看星体，04:37 看三角窗，06:17 看十字架，09:59 看碎瓷。标题含完工说法，本片只参考外观。
- [The Silent Traveller](https://www.youtube.com/@TheSilentTraveller0) · [Inside the stunning Sagrada Familia - Barcelona ｜ Full Tour in 8K (exterior & interior)](https://www.youtube.com/watch?v=Zog4rk8kt8k)  
  约 00:39 看受难立面斜柱的整片亮面，05:54 和 06:23 看诞生立面的碎影、洞口与雕像。
- [8K Purity](https://www.youtube.com/@8KPurity) · [BARCELONA In 8K – Spanish Elegance ｜ OLED TEST HDR 60FPS 16K Dolby Vision™ ｜ 4K Video ULTRA HD](https://www.youtube.com/watch?v=8mIiMfHycqo)  
  约 00:20 看切角街区，03:48 看教堂与双园尺度，04:47 看水面，08:15、09:14 看蓝调和城市灯火。

## 4　航拍段的城市、地形与照明

飞行场景从既有巴塞罗那三维旅行工程发展而来。重建十二座使徒钟塔和六座中央塔的主体及顶饰，重做材质、两座公园的树木、门户、照明和相机轨迹。原工程中的部分城市和雕塑模型按航拍距离简化。

© OpenStreetMap contributors · ODbL 1.0  
[OSM 署名](<https://www.openstreetmap.org/copyright>)  
[ODbL 1.0](<https://opendatacommons.org/licenses/odbl/1-0/>)  
地物按局部坐标摆放。建筑高度、屋面及未标注的人行道和植被作了补绘。

Derivat de l’Ortofoto de Catalunya de l’Institut Cartogràfic i Geològic de Catalunya (ICGC), utilitzada sota una llicència CC BY 4.0. 航片经过裁切、重投影及调色，用于城市屋顶与地面。  
[ICGC](<https://www.icgc.cat/>)  
[许可条款](<https://creativecommons.org/licenses/by/4.0/>)

Mapzen Terrain Tiles. Europe terrain data produced using Copernicus data and information funded by the European Union — EU-DEM layers.  
[地形数据署名](<https://github.com/tilezen/joerd/blob/master/docs/attribution.md>)

Poly Haven · CC0 · HDRI lighting, reoriented and colour graded  
[evening road 01 puresky](<https://polyhaven.com/a/evening_road_01_puresky>)  
[rosendal park sunset puresky](<https://polyhaven.com/a/rosendal_park_sunset_puresky>)  
[qwantani dusk 2 puresky](<https://polyhaven.com/a/qwantani_dusk_2_puresky>)  
[license](<https://polyhaven.com/license>)

## 5　诞生立面 · 改编的雕塑及浮雕

下列原项目群像、浮雕与其渲染中的改编部分以 CC BY-SA 4.0 提供。照片经裁切、估深、着色或构图提取，几何按本片的镜头距离进行调整。原图许可分别列出。音轨与其他独立素材各自保留原有许可。  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

圣家群像 · 依据多角度照片重建。面部、动物、手势、遮挡及背面为推演。  
照片由 Txllxt TxllxT 摄于 2009 年，依据 CC BY-SA 4.0 使用。圣家群像的重建雕塑及其渲染沿用此许可。  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_-_La_Sagrada_Fam%C3%ADlia_-_Centrepiece_of_Nativity_Fa%C3%A7ade_-_Joyous_Angels%2C_Father_Joseph%2C_Mother_Mary%2C_Catalan_Donkey%2C_Child_Jesus_in_metal_Manger%2C_Nametag-_Jesus.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

Txllxt TxllxT · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_-_La_Sagrada_Fam%C3%ADlia_-_Centre_of_Nativity_Fa%C3%A7ade_-_Ox,_Father_Joseph,_Child_Jesus,_Mother_Mary,_Donkey.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

Ad Meskens · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_Sagrada_Familia_2019_19.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

Sagrada Familia, Nativity facade (1) (30931111520).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia%2C_Nativity_facade_(1)_(30931111520).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0>)

Sagrada Familia, Nativity facade (33) (31296650485).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia%2C_Nativity_facade_(33)_(31296650485).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0>)

Sagrada Familia, Nativity facade (7) (31133738972).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia%2C_Nativity_facade_(7)_(31133738972).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0>)

Sagrada Familia, Nativity facade (4) (31134078362).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia%2C_Nativity_facade_(4)_(31134078362).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0>)

Sagrada Familia, Nativity facade (21) (30489537433).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia%2C_Nativity_facade_(21)_(30489537433).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0>)

Anunciació i cor d’àngels  
Enfo · CC BY-SA 3.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:068_Sagrada_Fam%C3%ADlia,_fa%C3%A7ana_del_Naixement,_porta_de_la_Caritat,_Anunciaci%C3%B3_i_cor_d%27%C3%A0ngels.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/3.0/>)

Sagrada Família · Charity portal / references and credits  
Geometry of lower friezes. The derived relief data are distributed under CC BY-SA 4.0. Cropped, projectively rectified, desaturated, adapted to local relief and weathered with simulated sandstone.

Barcelona - La Sagrada Família - Nativity Façade - Three Kings & Turkeys below.jpg  
Txllxt TxllxT · 7 October 2009, 00:17:39  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0>)  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_-_La_Sagrada_Fam%C3%ADlia_-_Nativity_Fa%C3%A7ade_-_Three_Kings_%26_Turkeys_below.jpg>)

Barcelona - La Sagrada Família - Nativity Façade - Angel & Shepherd Boys, Dog, Shepherds - Below- Turkeys.jpg  
Txllxt TxllxT · 7 October 2009, 00:18:30  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0>)  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_-_La_Sagrada_Fam%C3%ADlia_-_Nativity_Fa%C3%A7ade_-_Angel_%26_Shepherd_Boys%2C_Dog%2C_Shepherds_-_Below-_Turkeys.jpg>)

## 6　门廊与生命树的造型观察

### 诞生立面 · 希望之门与信德之门

依照圣家堂官方手册第 7 页的两扇单叶铜门特写，分别塑造湿地长叶与花茎、野蔷薇和鸟。朝向建筑时，左边是希望之门，芦苇间有紫百合与白雏菊。右边是信德之门，野蔷薇围出椭圆形暗部，露出两只带有金色小喙的铜鸟。叶脉、弯曲的长茎与花冠都用三维曲面表现。门板尺度沿用漫游模型，花朵、鸟及把手的位置根据照片推演，未逐件测量。参考照片没有用作门板贴图。

圣家堂官方手册，第 6 册，第 7 页  
Nativity façade, cloister and portal of the Rosary · The doors on the Nativity façade  
[官方图册](<https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_06_20260227_digital_AF.pdf/df0f7f01-0ebc-3bae-02a2-2e591e41a2ed#page=7>)

同一立面仁爱之门的铜绿、叶脉及花瓣材质参考  
Barcelona Sagrada Familia Door of the Charity at the Nativity Facade.jpg  
Ad Meskens · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_Sagrada_Familia_Door_of_the_Charity_at_the_Nativity_Facade.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

### 诞生立面 · 仁爱之门与两侧门罩

对照整面立面的仰视照片、中央门柱两侧的近景及从檐底向上拍摄的细节，重新组织三座尖拱门罩的轮廓、檐下转折、孔洞和垂挂石饰。利用连续曲面、花瓣状垂叶、镂空卷草、珠饰和弧形线脚建立 84,604 个顶点、154,738 个三角面。原有群像、彩窗和门柱作为独立构件保留。以下照片用于观察外形和遮挡关系。缺乏现场测量和完整侧视，因此每一条沟槽、垂叶的数量、尺寸和檐下进深均为视觉推演。

整体仰视  
Sagrada Familia (July 2022) 14.jpg  
Maksim Sokolov (maxergon.com) · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia_(July_2022)_14.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

中央门柱、窗边珠串及群像底下的石饰  
Barcelona Sagrada Familia 2019 14.jpg  
Ad Meskens · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_Sagrada_Familia_2019_14.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

从门下仰望两个拱肩  
Sagrada Familia, Nativity facade (30) (31260307146).jpg  
Richard Mortel · CC BY 2.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Sagrada_Familia,_Nativity_facade_(30)_(31260307146).jpg>)  
[许可条款](<https://creativecommons.org/licenses/by/2.0/>)

垂叶分布与窗边卷草  
Gaudí Greatness (40031100).jpeg  
J Hammershaug · CC BY 3.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Gaud%C3%AD_Greatness_(40031100).jpeg>)  
[许可条款](<https://creativecommons.org/licenses/by/3.0/>)

### 诞生立面 · 生命树

Cristian Loayza，Sagrada Familia Nativity Façade Sculpture Detail，Pexels。  
[摄影作品](<https://www.pexels.com/photo/sagrada-familia-nativity-facade-sculpture-detail-35263493/>)  
Pexels License，[许可说明](<https://www.pexels.com/license/>)

建模依据为照片中的树冠轮廓、分枝、常绿釉叶和白鸽姿态。沿原门廊塔轴重建石胎树身、90 簇主枝、5,760 枚有折脊的枝叶和陶瓷鸽群。树上 14 只鸽子按照片的正面位置和角度布置，其余 6 只分列侧背面。红釉 τ 形十字前后配金色凸钉 X，顶端另有一只展翅白鸽。

侧背面造型和局部尺寸按原项目比例推定。模型采用独立生成的三维几何和顶点颜色，照片未作为贴图嵌入。

### 受难立面 · 外观结构参照

比对近地仰视与正面照片，按现有建筑尺度重绘六根斜柱、十八根骨廊柱、阶梯式檐口、拉丁文题铭、花饰与基督字母组合。十字架按实拍中的悬挑梁构图处理。基督、哀悼者与骷髅的形体来自对照片轮廓和明暗面的观察。建筑为程序建模，细节与遮挡区属近似，未进行现场测量。以下照片均仅作造型参照。

近地仰视、挑梁结构、十字架与哀悼者  
Passion Façade from Ground, Sagrada Família, Barcelona, 2023.jpg  
Julian Lupyan · CC0 1.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Passion_Fa%C3%A7ade_from_Ground%2C_Sagrada_Fam%C3%ADlia%2C_Barcelona%2C_2023.jpg>)  
[许可条款](<https://creativecommons.org/publicdomain/zero/1.0/>)

檐口题铭、斜柱、骨廊开间与上下层相对位置  
SF Pasión 2026.jpg  
Canaan · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:SF_Pasi%C3%B3n_2026.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

门廊正面比例、肋拱过渡与十字架位置  
SF Pasión 2021.jpg  
Canaan · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:SF_Pasi%C3%B3n_2021.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

偏侧仰视的横梁、斜柱和檐下结构  
Barcelona - La Sagrada Família - Passion façade I.jpg  
Txllxt TxllxT · CC BY-SA 4.0  
[原图记录](<https://commons.wikimedia.org/wiki/File:Barcelona_-_La_Sagrada_Fam%C3%ADlia_-_Passion_fa%C3%A7ade_I.jpg>)  
[许可条款](<https://creativecommons.org/licenses/by-sa/4.0/>)

## 7　声音、字形与工具

- 本版配乐《石上年轮》和铅笔、石头、木架、金属等拟音由 OpenAI Sound 分别生成，另行剪辑、对齐和混音。建造段与飞行段共用新的 160 秒音轨。
- 字幕使用 Noto Serif SC、Baskerville 和 Constantia。字库未随项目分发。
- [Blender 4.5 LTS / Cycles](https://www.blender.org/download/lts/4-5/)、[Python](https://www.python.org/)、[NumPy](https://numpy.org/)、[OpenCV](https://opencv.org/)、[OpenEXR](https://openexr.com/)、[Pillow](https://python-pillow.org/)、[FFmpeg](https://ffmpeg.org/)。使用 Codex 辅助编程和编校，封面以本片静帧为参考，由 OpenAI 图像生成工具辅助设计。
- 本页只说明使用来源与改动。各项授权分别适用，本仓库的代码许可证不涵盖影片、音频、字体、地图、第三方模型和原图。
