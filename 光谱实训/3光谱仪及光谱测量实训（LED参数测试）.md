***光谱仪及光谱测量***

**LED参数测试实验**

***实验讲义***

**大恒新纪元科技股份有限公司**

**版权所有   不得翻印**

**LED参数测量实验**

**一、引言**

LED（Light Emitting Diode），发光二极管，简称LED,，是一种能够将电能转化为可见光的固态的半导体器件，它可以直接把电转化为光。

LD（Laser Diode），激光二极管，简称LD,，利用光学谐振腔，使光子在平行的镜面间不断地来回反射，每反射一次能量便得到进一步的放大，反复重复，就使得受激辐射趋于占压倒的优势，即在垂直于反射面的方向上形成激光输出。

从全球来看，半导体照明产业已形成以美国、亚洲、欧洲三大区域为主导的三足鼎立的产业分布与竞争格局。随着市场的快速发展，美国、日本、欧洲各主要厂商纷纷扩产，加快抢占市场份额。根据全球LED产业发展情况，预计LED[半导体](http://www.ocn.com.cn/reports/2008518bandaotichailiao.htm)照明将使全球照明用电减少一半。

**二、实验目的**

1、测量LED的V-I曲线，掌握电压随电流变化曲线（电学特性）；

2、测量LED的P-I曲线，了解照度随电流变化曲线（电学、光学特性）；

3、测量LED不同温度（T）下的发光照度变化（热学特性）

**三、实验原理**

**1、LED工作原理**

发光二极管是大多由Ⅲ-Ⅳ族化合物，如GaAs（砷化镓）、GaP（磷化镓）、GaAsP（磷砷化镓）等半导体制成的，其核心是PN结。因此它具有一般P-N结的I-N特性，即正向导通，反向截止、击穿特性。此外，在一定条件下，它还具有发光特性。在正向电压下，电子由N区注入P区，空穴由P区注入N区。进入对方区域的少数载流子（少子）一部分与多数载流子（多子）复合而发光，如图1所示。由于复合是在少子扩散区内发光的，所以光仅在靠近PN结面数μm以内产生。

假设发光是在P区中发生的，那么注入的电子与价带空穴直接复合而发光，或者先被发光中心捕获后，再与空穴复合发光。除了这种发光复合外，还有些电子被非发光中心（这个中心介于导带、介带中间附近）捕获，而后再与空穴复合，每次释放的能量不大，不能形成可见光。我们把发光的复合量与总复合量的比值称为内量子效率

![](images/5e383d1d45b7de4b9fa9143e4e9ea41713e055a9d72ac00614059c40393f341c.jpg)

（1）

式中，Nr为产生的光子数，G为注入的电子-空穴对数。但是，产生的光子又有一部分会被LED材料本射吸收，而不能全部射出器件之外。作为一种发光器件，我们更感兴趣的是它能发出多少光子，表征这一性能的参数就是外量子效率

![](images/5e383d1d45b7de4b9fa9143e4e9ea41713e055a9d72ac00614059c40393f341c.jpg)

（2）

式中，NT为器件射出的光子数。

发光二极管所发之光并非单一波长，如图2所示。由图可见，该发光管所发之光中某一波长λ0的光强最大，该波长为峰值波长。理论和实践证明，光的峰值波长λ与发光区域的半导体材料禁带宽度Ｅg有关，即λ≈1240/Eg（mm）式中Eg的单位为电子伏特（eV）。若能产生可见光（波长在380nm紫光～780nm红光），半导体材料的Eg应在3.26～1.63eV之间。

![](images/9a6ddebafbe46fa8c822e3e3ab88854a0f4d7d4e7b5093b1b0a75691dd889f39.png)

![](images/1c3592872233bc9a46713dbddcc61e901d6d9f01069a48bfd23dd20d084e5e1f.png)

图1  LED发光原理                        图2  LED光谱图

**2、LED/LD的V-I特性**

LD和LED都是半导体光电子器件，其核心部分都是P-N结。因此其具有与普通二极管相类似的V-I特性曲线，如图3所示。在正向电压正小于某一值时，电流极小，不发光；当电压超过某一值后，正向电流随电压迅速增加，发光。我们将这一电压称为阈值电压或开门电压。

LD

LED

![](images/cf9fa8d1c5225eeb3a34b586aa833af187b61f9b8ef093614f3c1ec78a3fc95c.png)

![](images/40c614f8e5ea75091df486fa5cfa46a6281fa3a56a216863c2ac9ae062fc88c5.jpg)

![](images/40c614f8e5ea75091df486fa5cfa46a6281fa3a56a216863c2ac9ae062fc88c5.jpg)  
图3  LED/LD的V-I特性曲线             图4  LED/LD的P-I特性曲线

**3、LED的P-I特性**

在结构上，由于LED与LD相比没有光学谐振腔。因此，LD和LED的照度与电流的P-I关系特性曲线则有很大的差别，如图4所示。LED的P-I曲线基本上是一条近似的线性直线，只有当电流过大时，由于PN结发热产生饱和现象，使P-I曲线的斜率减小。

对于半导体激光器来说，当正向注入电流较低时，增益小于0，此时半导体激光器只能发射荧光；随着电流的增大，注入的非平衡载流子增多，使增益大于0，但尚未克服损耗，在腔内无法建立起一定模式的振荡，这种情况被称为超辐射；当注入电流增大到某一数值时，增益大于损耗，半导体激光器输出激光，此时的注入电流值定义为阈值电流I<sub>th</sub> 。

由图4可以看出，注入电流较低时，LED只发射微弱的荧光。当注入电流达到并超出阈值电流后，输出照度陡峭上升。我们把陡峭部分外延，将延长线和电流轴的交点定义为阈值电流I<sub>th</sub> 。

**四、实验内容和步骤**

**1、测量LED的I-V-P曲线，掌握电压和照度随电流变化曲线**

**1-1 普通LED测试电路连接**

（1）将在打开“测试电源”之前需要将前面板“恒流档位”拨到红色500mA处；“电流调节”旋转至最左，即最小位置；“TEC”和“风扇”均拨到“关”，如图5所示；

![](images/005802b1a92d599528e1cafc57d0267d9a192c04fcd8196d85cbc893ad747133.jpg)  
图5 测试电源前面板

（2）打开电源开关之前用专用线，如图6所示（一端四芯航插，一端DC输出口），航空插头与后面板上“电流输出0-500mA”相连，DC输出口与LED相连，如图7所示；

![](images/0435b6a1c7120b6f73abea0a78558a0573a533a993ca3b10391cee7d7f5594fc.jpg)  
图6 普通 LED头与测试电源连接线

![](images/ae6a854ade72ed2cf54fc020b26116bfa2411da6c0f8020a8ec48fbe200df78a.jpg)  
图7 测试电源后面板

**1-2 普通LED测试光路搭建**

（1）搭建普通LED测试光路，如图8所示，左边为**待测LED**，右边为**照度计**，先将“DC输出口”连到LED的电源输入，然后再打开“测试电源”开关，适当旋转“电流调整旋钮”如2V，观察LED是否出光。测试LED时，LED头上开关需要打开，同时电位器需要旋到最大，LED输出最强，以免电位器自身带来压降。

（备注：如果测试电源电流显示一直为零，那么是LED头的开关没有打开，如果电流示数变化较小同时LED出光较弱，那是LED头的自带电位器没有旋到最大）

![](images/ec0a98ef73975e159512fccb308870b8e0a16e8b0a53afe44dabfbf3448760cd.jpg)  
图8 普通LED测试光路

（2）调整测试电源的电流，使LED发出适当强度的光，调整LED和照度计的相对高度，让LED的光入射到照度的中心，测试距离100mm。

**1-3数据记录**

（1）将测试电源的电流旋钮逆时针旋到最小，即电流输出为0，开始测试照度和电压随电流的变化曲线，测试原理如9所示。

LD/LED

电流源

V

照度计

标准测量距离

A

图9  LED的P-V-I测试原理图

（2）缓慢调节电流旋纽逐渐增加工作电流，通过电流显示记录电流值，通过电压显示记录电压值，通过照度计显示记录照度值（根据显示选择不同的量程），同时将采集的数据填到表1中。根据电流和电压变化可以完成I-V变化曲线，根据电流和照度的变化绘制I-P曲线。(备注：记录数据时20mA之前可以每1mA或2mA记录一个点，之后可以10mA或20mA记录一个点)

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表1   GCI-060401 红光LED的I-V-P数据表

（3）更换其他LED完成测试，放置LED时注意照度计位置保持不变，并调整LED的高度与照度计中心高度相同，完成表2，表3，表4.

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表2   GCI-060403 绿光LED的I-V-P数据表

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表3  GCI-060404 蓝光LED的I-V-P数据表

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>电压/V</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表4  GCI-060411白光LED的I-V-P数据表

（4）根据表格数据，通过EXCEL分别绘制不同型号LED的I-E和I-P变化曲线。

**2、不同温度下测量 LED发光照度**

**2-1温控LED测试电路连接**

（1）将在打开“测试电源”之前需要将前面板“恒流档位”拨到红色500mA处；“电流调节”旋转至最左，即最小位置；“TEC”和“风扇”均拨到“关”，如图5所示；

（2）打开电源开关之前用专用线，如图9所示，用五芯航空插头将电源后面板“温度控制”与温控LED的“温控”连接起来；图9是用四芯航空插头将电源后面板“电流输出”与温控LED的“供电”连接起来；

![](images/3bf436894840933d02783ab2580ad955de709ca9fced520ecefaa0ea72a5a60e.jpg)  
图9 供电连接图

**2-2 温控LED测试光路**

（1）搭建温控LED测试光路，如图10所示，左边为**待测LED**，右边为**照度计**，打开“测试电源”开关，适当旋转“电流调整旋钮”如2V，观察LED是否出光。

![](images/d93359e925ef051ec35d53e2dfbe2b0468101f8cc06c261ef95b3e67589e4281.jpg)  
图10 温控LED测试光路

（2）调整测试电源的电流，使LED发出适当强度的光，调整LED和照度计的相对高度，让LED的光入射到照度的中心，测试距离100mm。

（3）把“TEC”打到“开”，“风扇”也打到“开”，如果温控没有和与LED连接，“温度显示”为“EE.E”；如果温度与LED正常连接，温度即可正常显示，如图11；

（4）温度设置方法：第一步 是长按“温度显示”中“S”，直到看到“F1”，然后再次轻按“S”，会出现显示当前设置温度，比方说“20”，第二步选择“^”按钮，直到显示设置温度“30”，第三步长按“S”，回到当前温度显示。

![](images/df394f715ed5f8cef2585422025e5a9f0abecf1c59f58398454d208e8345fb8a.jpg)  
图11  温控LED的温度显示

**5-3数据记录**

（1）在设置30摄氏度后，温度会缓慢降（或者升）到30度，缓慢调节电流旋纽逐渐增加工作电流，通过电流显示记录电流值，通过照度计显示记录照度值（根据显示选择不同的量程），同时将采集的数据填到表7中。根据电流和照度的变化绘制I-P曲线。(备注：记录数据时20mA之前可以每1mA或2mA记录一个点，之后可以10mA或20mA记录一个点)

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表8  30摄氏度下照度随电流的变化关系表

（2）设置温度35度，测试照度随电流的变化关系

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表9  35摄氏度下照度随电流的变化关系表

（3）设置温度40度，测试照度随电流的变化关系

<table><tr><td><p>I/mA）</p></td><td><p>0</p></td><td><p>2</p></td><td><p>4</p></td><td><p>6</p></td><td><p>8</p></td><td><p>10</p></td><td><p>12</p></td><td><p>14</p></td><td><p>16</p></td><td><p>18</p></td><td><p>20</p></td><td><p>30</p></td><td><p>40</p></td><td><p>50</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td><p>I/mA</p></td><td><p>60</p></td><td><p>80</p></td><td><p>100</p></td><td><p>120</p></td><td><p>140</p></td><td><p>160</p></td><td><p>180</p></td><td><p>200</p></td><td><p>220</p></td><td><p>240</p></td><td><p>......</p></td><td><p>.....</p></td><td><p>.....</p></td><td><p>480</p></td></tr><tr><td><p>照度/Lux</p></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
  
表10  40摄氏度下照度随电流的变化关系表

（4）根据不同温度下记录的数据，描绘不同温度下照度与电流的变化关系，分析原因。

**附：绿光LED实验结果**

1、绿光LED的P-I-V特性测试(标准100mm测量距离)，数据如下。

<table><tr><td><p>I</p></td><td><p>V</p></td><td><p>P</p></td></tr><tr><td><p>0</p></td><td><p>0</p></td><td><p>0</p></td></tr><tr><td><p>0.4</p></td><td><p>3.04</p></td><td><p>1.4</p></td></tr><tr><td><p>0.8</p></td><td><p>3.2</p></td><td><p>9.4</p></td></tr><tr><td><p>1</p></td><td><p>3.24</p></td><td><p>14.3</p></td></tr><tr><td><p>1.2</p></td><td><p>3.28</p></td><td><p>23</p></td></tr><tr><td><p>1.8</p></td><td><p>3.32</p></td><td><p>34.4</p></td></tr><tr><td><p>2</p></td><td><p>3.34</p></td><td><p>42.3</p></td></tr><tr><td><p>2.4</p></td><td><p>3.35</p></td><td><p>49.5</p></td></tr><tr><td><p>2.8</p></td><td><p>3.38</p></td><td><p>62.8</p></td></tr><tr><td><p>3</p></td><td><p>3.39</p></td><td><p>69.2</p></td></tr><tr><td><p>3.4</p></td><td><p>3.4</p></td><td><p>75.3</p></td></tr><tr><td><p>3.8</p></td><td><p>3.41</p></td><td><p>89.9</p></td></tr><tr><td><p>4</p></td><td><p>3.41</p></td><td><p>90.2</p></td></tr><tr><td><p>4.4</p></td><td><p>3.43</p></td><td><p>101.8</p></td></tr><tr><td><p>4.8</p></td><td><p>3.44</p></td><td><p>111.3</p></td></tr><tr><td><p>5</p></td><td><p>3.45</p></td><td><p>120.3</p></td></tr><tr><td><p>15</p></td><td><p>3.58</p></td><td><p>350.9</p></td></tr><tr><td><p>25</p></td><td><p>3.65</p></td><td><p>552</p></td></tr><tr><td><p>35</p></td><td><p>3.69</p></td><td><p>742</p></td></tr><tr><td><p>45</p></td><td><p>3.73</p></td><td><p>908</p></td></tr><tr><td><p>55</p></td><td><p>3.76</p></td><td><p>1060</p></td></tr><tr><td><p>65</p></td><td><p>3.79</p></td><td><p>1206</p></td></tr><tr><td><p>75</p></td><td><p>3.82</p></td><td><p>1341</p></td></tr><tr><td><p>85</p></td><td><p>3.84</p></td><td><p>1482</p></td></tr><tr><td><p>95</p></td><td><p>3.86</p></td><td><p>1612</p></td></tr><tr><td><p>125</p></td><td><p>3.92</p></td><td><p>2006</p></td></tr><tr><td><p>155</p></td><td><p>3.97</p></td><td><p>2339</p></td></tr><tr><td><p>185</p></td><td><p>4</p></td><td><p>2641</p></td></tr><tr><td><p>215</p></td><td><p>4.05</p></td><td><p>2926</p></td></tr><tr><td><p>245</p></td><td><p>4.09</p></td><td><p>3185</p></td></tr><tr><td><p>275</p></td><td><p>4.13</p></td><td><p>3437</p></td></tr><tr><td><p>305</p></td><td><p>4.17</p></td><td><p>3673</p></td></tr><tr><td><p>335</p></td><td><p>4.21</p></td><td><p>3899</p></td></tr><tr><td><p>365</p></td><td><p>4.245</p></td><td><p>4110</p></td></tr><tr><td><p>395</p></td><td><p>4.28</p></td><td><p>4310</p></td></tr></table>

![](images/ea74be59e3da3114d98e422b539f0ece53e9192704615b97bcf484d391f5ed63.jpg)

![](images/dd84fb1c6dadd0a7d12bc686dc6934080dd55f61e23078cafdbe529b0fa155a8.jpg)

![](images/ea74be59e3da3114d98e422b539f0ece53e9192704615b97bcf484d391f5ed63.jpg)

![](images/dd84fb1c6dadd0a7d12bc686dc6934080dd55f61e23078cafdbe529b0fa155a8.jpg)

由LED的电压-电流特性曲线图中可以看出，其阈值电压约为3.8V左右，当LED的电压大于阈值电压时，电流将急剧增加。

由LED的照度-电流特性曲线图中可以看出，电流小于10mA时，LED的输出照度几乎为0；而后输出照度与工作电流近似为线性关系。