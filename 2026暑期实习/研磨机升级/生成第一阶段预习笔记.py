"""把第一阶段调研改写成仓库内常用的“预习笔记”表达。"""

from pathlib import Path
import importlib.util

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(r"D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian")
PROJECT = ROOT / "2026暑期实习" / "研磨机升级"
IMG = PROJECT / "images"
ONLINE = IMG / "网上补充"
OUT = PROJECT / "光通信研磨机_第一阶段预习笔记_结构用途工作模式与问题.docx"


def load_base_module():
    path = PROJECT / "生成第一阶段调研报告.py"
    spec = importlib.util.spec_from_file_location("grinder_report_base", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_base_module()


def mark_table_headers(doc):
    """给表格首行添加表头语义，便于读屏软件识别。"""
    for table in doc.tables:
        tr_pr = table.rows[0]._tr.get_or_add_trPr()
        header = OxmlElement("w:tblHeader")
        header.set(qn("w:val"), "true")
        tr_pr.append(header)


def add_highlight_run(paragraph, text):
    run = paragraph.add_run(text)
    base.set_run_font(run, size=10.8, color=base.TEXT, bold=True)
    run.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return run


def add_lead_para(doc, lead, text, after=6):
    p = doc.add_paragraph()
    base.set_paragraph_format(p, 0, after, 1.25)
    r1 = p.add_run(lead)
    base.set_run_font(r1, size=10.8, color=base.BLUE, bold=True)
    r2 = p.add_run(text)
    base.set_run_font(r2, size=10.8, color=base.TEXT)
    return p


def set_note_header(doc):
    section = doc.sections[0]
    hp = section.header.paragraphs[0]
    hp.clear()
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    base.set_paragraph_format(hp, 0, 0, 1.0)
    r = hp.add_run("2026 暑期实习  |  研磨机升级·第一阶段预习笔记")
    base.set_run_font(r, size=8.8, color=base.GREY)


def add_sources(doc):
    base.add_heading(doc, "八、资料来源（先知道资料从哪里来）", 1)
    base.add_para(doc, "本笔记中的传动和轨迹图片来自老师的《研磨机项目介绍》PPT；关系图、流程图和痛点图是根据笔记内容重新画的。补充的实物、端面和清洗图片来自下面列出的公开资料，主要用来帮助辨认设备、端面状态和清洗动作。", after=8)
    sources = [
        ("[1] 老师资料：《研磨机项目介绍》PPT。", None),
        ("[2] FOA，Singlemode Fiber Optic Connector Termination：单模连接器的分级研磨、软垫、金刚石研磨膜和检查。", "https://www.thefoa.org/tech/ref/termination/sm.html"),
        ("[3] FOA，Inspection and Cleaning of Fiber Optic Connectors：端面污染、显微检查和视频显微镜。", "https://www.thefoa.org/tech/ref/testing/test/scope.html"),
        ("[4] Domaille Engineering，APM-HDC-5400 Fiber Optic Polishing Machine：可调压力和设备能力参考。", "https://www.domailleengineering.com/fiber-optic-polishing-machines/apm-hdc-5400/"),
        ("[5] Newport，Fiber Optics: How Fused Fiber Optic Couplers Work：FBT 熔融拉锥过程。", "https://www.newport.com/medias/sys_master/images/images/h86/hb2/8797287088158/Tech-Note-26-How-Fused-Fiber-Optic-Couplers-Work.pdf"),
        ("[6] Wang, J. et al.，光纤端面行星研磨的运动学研究，2010。", "https://doi.org/10.1007/s00170-010-2553-2"),
        ("[7] Preston 关系的背景资料：局部材料去除率会受压力和相对速度共同影响。", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7602603/"),
        ("[8] Cobtel，Fiber Polisher Fiber Polishing Machine：小型多工位研磨机、夹具和研磨盘实物图。", "https://www.cobtel.com/network-tool/optical-fiber-polisher-fiber-grind-machine.html"),
        ("[9] VCELINK，Fiber Connector Types：连接器结构与 PC/UPC/APC 端面形式示意。", "https://www.vcelink.com/blogs/focus/fiber-connector-types"),
    ]
    for text, url in sources:
        p = doc.add_paragraph()
        base.set_paragraph_format(p, 0, 5, 1.18)
        p.paragraph_format.left_indent = Inches(0.05)
        r = p.add_run(text)
        base.set_run_font(r, size=9.6, color=base.TEXT)
        if url:
            p.add_run("  ")
            base.add_hyperlink(p, "访问链接", url)


def build_note():
    structure = base.WORK / "structure_quality_chain_note.png"
    process = base.WORK / "process_risks_note.png"
    pain_map = base.WORK / "pain_map_note.png"
    base.make_structure_diagram(structure)
    base.make_process_diagram(process)
    base.make_pain_map(pain_map)

    doc = Document()
    base.style_document(doc)  # 采用 compact_reference_guide：11 pt、1.25 倍行距、固定表格几何。
    set_note_header(doc)

    # 封面
    doc.add_paragraph().paragraph_format.space_after = Pt(16)
    p = doc.add_paragraph()
    base.set_paragraph_format(p, 0, 6, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("2026 暑期实习 · 研磨机升级")
    base.set_run_font(r, size=13, color=base.MID_BLUE, bold=True)
    p = doc.add_paragraph()
    base.set_paragraph_format(p, 0, 6, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("光通信研磨机")
    base.set_run_font(r, size=29, color=base.BLUE, bold=True)
    p = doc.add_paragraph()
    base.set_paragraph_format(p, 0, 18, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("第一阶段预习笔记：先把设备、过程和问题看明白")
    base.set_run_font(r, size=15, color="385723")
    base.add_figure(doc, IMG / "dec89ab12b0a0a2ca695d7650f935722d8b915961c9bf3c48ee2835702333032.png", 5.35,
                    "图 1  光纤端面研磨设备示意（来源：老师 PPT）")
    p = doc.add_paragraph()
    base.set_paragraph_format(p, 18, 0, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("笔记范围：光纤连接器和精密光纤部件的端面研磨/抛光设备")
    base.set_run_font(r, size=10.2, color=base.GREY)
    doc.add_page_break()

    base.add_heading(doc, "一、这份笔记先要弄清楚什么", 1)
    base.add_note_box(doc, "==本节要解决的问题==：", "这台研磨机是用来做什么的？它靠哪些结构工作？研磨时哪些量最重要？从这些结构和过程里，哪些地方最容易出问题？后面做改进方案时，就从这些问题里挑 1—2 个继续往下做。", "EAF2F8")
    base.add_para(doc, "先说结论：这里讨论的是光纤端面研磨机。它不是把一个零件简单地“磨平”，而是要把光纤端面磨到合适的几何形状，并且尽量没有划痕、崩边和脏污。端面质量最后会影响插入损耗、回波损耗和产品良率。")
    base.add_figure(doc, ONLINE / "cobtel_光纤研磨机.png", 3.55,
                    "图 2  常见小型光纤研磨机：夹具把连接器压在研磨盘上（来源：Cobtel；可先看夹具、研磨盘和基座的位置）")

    base.add_heading(doc, "1.1 先把 FBT 和研磨机分开", 2)
    base.add_para(doc, "老师 PPT 里反复出现 FBT。FBT 是 Fused Biconical Taper 的缩写，意思是把两根或多根光纤加热、熔在一起，同时拉细，做出耦合器/分路器。它主要关心加热、拉伸和在线功率变化。")
    base.add_para(doc, "而研磨机主要关心的是压力、转速、轨迹、时间、研磨膜和清洗。两者都在光通信制造里，但不是同一个工序，也不是同一台设备。")
    base.add_note_box(doc, "==注意==：", "如果后面去现场看机台，先问清楚它实际磨的是什么：连接器端面、陶瓷插芯、裸纤端面，还是别的零件。对象不同，夹具、研磨垫和改进重点都会不同。", "FFF4CE")

    base.add_heading(doc, "1.2 端面到底要看哪些东西", 2)
    base.add_para(doc, "先不用急着记各种标准数值。现在只要知道：一个端面要同时看表面、几何、光学结果和批量稳定性。它们不是四件互不相关的事，而是一条链。")
    base.add_matrix_table(doc,
        ["要看什么", "具体看什么", "它告诉我们什么"],
        [
            ["表面", "有没有划痕、崩边、麻点、颗粒或液体残留", "和磨料、清洗、局部受力有关"],
            ["几何", "曲率半径、顶点偏移、光纤高度（纤高）", "和压力分布、垫的软硬、夹具、轨迹有关"],
            ["光学结果", "插入损耗 IL、回波损耗 RL", "端面接触不好、反射大或散射大，最后都会反映到这里"],
            ["批量结果", "良率、返工率、节拍、同批是否稳定", "用来判断改进到底有没有用"],
        ], [2100, 2700, 4560])
    base.add_caption(doc, "表 1  看研磨结果时，先按这四层去想")
    base.add_figure(doc, ONLINE / "vcelink_连接器结构.jpg", 4.70,
                    "图 3  连接器结构示意：插芯把光纤固定在端部，研磨时主要处理的是插芯端面（来源：VCELINK）")
    base.add_figure(doc, structure, 6.10, "图 4  结构—过程—结果之间的关系（自绘）")

    base.add_heading(doc, "二、先把研磨机拆开看", 1)
    base.add_para(doc, "老师 PPT 提到电机、行星齿轮和固定件。为了后面分析方便，可以把整机先拆成下面六部分。这样看到一个问题时，能知道它大概属于哪一部分。")
    base.add_heading(doc, "2.1 六个基本部分", 2)
    base.add_bullet(doc, "动力部分：电机提供转速。")
    base.add_bullet(doc, "传动和轨迹部分：齿轮、偏心机构或导轨，把电机运动变成研磨时需要的轨迹。")
    base.add_bullet(doc, "研磨部分：研磨盘、基板、橡胶垫或玻璃垫、研磨膜、磨料/润滑液。")
    base.add_bullet(doc, "加载部分：砝码、弹簧或气缸，把夹具压到研磨面上。")
    base.add_bullet(doc, "夹具部分：把连接器或插芯固定在正确位置，保证高度和角度不要乱。")
    base.add_bullet(doc, "控制和安全部分：时间、速度、压力设置，急停、护罩和液体管理。")
    add_lead_para(doc, "理解：", "研磨不是电机一转就会做好。真正起作用的是：夹具带着工件按某种轨迹运动，同时以合适的压力压在研磨膜上。")

    base.add_heading(doc, "2.2 两种常见的加压方式", 2)
    base.add_figure(doc, IMG / "e1667b84f903d7f20bc1e145f25eede7c5aba6ef6faec0f70fbb2c42fe76160e.jpg", 2.95,
                    "图 5  砝码式加载设备（来源：老师 PPT）")
    base.add_para(doc, "第一种是砝码/固定加载。它的思路很直接：上面放砝码，通过重量往下压。结构简单、成本低，也容易维护。老师 PPT 里提到，普通光纤配合橡胶研磨垫时，对小的压力误差有一定容忍度。")
    base.add_figure(doc, IMG / "e28671dbfc7da1933a6fc12f61154eb6abc4f44bc362dd641b92443e27a1fe80.jpg", 3.90,
                    "图 6  气动加载设备，可显示压力、转速和时间（来源：老师 PPT）")
    base.add_para(doc, "第二种是气动加载。它用气缸和调压回路来压夹具，压力可以连续调整，后面也比较容易接传感器或做程序控制。")
    base.add_matrix_table(doc,
        ["方式", "先记住的优点", "要特别留意的问题"],
        [
            ["砝码/固定加载", "简单、便宜、好维护", "能调的档位少；砝码重量不等于每个端面的真实受力"],
            ["气动加载", "可连续调；方便以后做自动化", "气压表稳定，不一定代表夹具下面的接触力稳定；还要考虑气路和标定"],
        ], [2200, 3300, 3860])
    base.add_caption(doc, "表 2  两种加载方式先这样理解即可")
    base.add_note_box(doc, "==这里最容易误解==：", "后面不要只比较“用砝码还是用气缸”。真正需要测的是：不同工位、不同装载数量时，端面实际受到的力是不是一样。", "FFF4CE")

    base.add_heading(doc, "三、研磨时到底在做什么", 1)
    base.add_heading(doc, "3.1 不是一次磨到底，而是分几步磨", 2)
    base.add_para(doc, "一个常见过程是：先粗研，把多余部分去掉；再中研，把端面几何慢慢修好；最后精研，让表面更细、更少划痕。每换一次更细的研磨膜，都要把前一步留下的颗粒和液体处理好。")
    base.add_figure(doc, process, 6.15, "图 7  一个典型流程，以及每一步容易出的问题（自绘）")
    base.add_note_box(doc, "==这一段的重点==：", "研磨膜越往后越细，越怕前面的粗颗粒带进来。所以清洗不是最后顺手做一下，而是每一道之间都要做的工序。", "E2F0D9")

    base.add_heading(doc, "3.2 为什么要同时看压力、速度、时间和轨迹", 2)
    base.add_para(doc, "可以用一个很粗略的关系来帮助理解：MRR ≈ k·p·v。这里 MRR 表示材料去除的快慢；p 是局部压力；v 是相对速度；k 把磨料、垫面、液体和材料这些条件合在一起。")
    base.add_para(doc, "这个式子不是让我们直接拿来算端面，而是说明一件事：控制面板上设了同一个压力、同一个转速，不代表研磨面上每个位置磨得一样。因为真正起作用的是局部的压力和局部的速度。")
    add_lead_para(doc, "理解：", "清洗状态会改变 k；轨迹会改变 v 的分布；夹具和加载会改变 p 的分布。所以这几个量要放在一起看。")

    base.add_heading(doc, "3.3 8 字轨迹和行星轨迹", 2)
    base.add_para(doc, "老师 PPT 给出了 8 字型和行星型两类轨迹。它们都是为了让工件不要老在研磨膜的同一个圆环上磨。这样可以让覆盖更均匀，也能减轻局部磨损。")
    base.add_figure(doc, IMG / "e2bc575d6aeb61f37a63f18acc9c2af1f6d11969cf4b16273d33225ed389e9fe.png", 4.55,
                    "图 8  8 字轨迹示意（来源：老师 PPT）")
    base.add_figure(doc, IMG / "1667a5e4ddda1d1061ec99ba33157c4df091e33df33a20110707ffd7a4dfbce8.png", 3.65,
                    "图 9  不同转速配合下的行星类轨迹（来源：老师 PPT）")
    base.add_para(doc, "如果传动有间隙、转速有波动，或者研磨垫某一块磨得特别厉害，轨迹的实际效果就会变掉。这也是后面要关注传动和耗材状态的原因。")

    base.add_heading(doc, "四、这类设备一般用在哪里", 1)
    base.add_heading(doc, "4.1 常见场景", 2)
    base.add_matrix_table(doc,
        ["场景", "大概在做什么", "为什么要用研磨机"],
        [
            ["连接器批量生产", "加工 SC、LC、FC 等单芯连接器端面", "要把同一批产品做得稳定，不能太靠手工感觉"],
            ["高密度阵列连接", "加工 MPO 等多芯插芯/阵列端面", "一个夹具里有更多光纤，受力和清洗不均的问题会更明显"],
            ["返修和实验室加工", "把轻微划伤或端面异常的连接器重新处理", "需要换型快、操作容易重复"],
            ["光通信器件配套", "处理器件尾纤或封装后的连接界面", "需要低插损、低回波和干净的端面"],
        ], [2200, 3300, 3860])
    base.add_caption(doc, "表 3  先了解几种常见使用场景")
    base.add_heading(doc, "4.2 为什么很小的脏污也不能忽略", 2)
    base.add_para(doc, "单模光纤的纤芯很小，空气里的颗粒、研磨残渣和指纹油污相对来说就不小。它们会让连接损耗变大，也可能让反射变大。所以工厂里会用显微镜看有没有划痕、脏污和崩边；要求高时还会用干涉仪看端面几何。")
    base.add_figure(doc, IMG / "01ffc883c04a0ba9c164832fc84861ed304d782be7ee157b72584fb0f1cbc127.png", 3.35,
                    "图 10  清洗不足或残留相关的表面异常示意（来源：老师 PPT；原图没有标出具体缺陷名称）")
    base.add_figure(doc, ONLINE / "foa_端面污染转移.jpg", 5.85,
                    "图 11  两个端面接触后，脏污可能在它们之间转移（来源：FOA；这说明清洗不只是外观问题）")
    base.add_figure(doc, ONLINE / "foa_端面异常示例.jpg", 5.40,
                    "图 12  显微镜下的三种严重端面异常：可见划痕、崩边、残留等情况（来源：FOA）")
    base.add_figure(doc, ONLINE / "foa_端面油污.jpg", 3.15,
                    "图 13  端面上的油性残留示例（来源：FOA；手指接触或清洗不当都可能留下类似痕迹）")
    base.add_heading(doc, "4.3 端面形状也有区别", 2)
    base.add_para(doc, "连接器端面常见有 PC/UPC 类凸球面物理接触，也有 APC 类带角度接触。现在先记住：端面不是一定要磨成绝对平面；不同形状是为了让两端接触得更好，并减少反射。不同端面类型对夹具角度、垫面和压力的要求也不一样。")
    base.add_figure(doc, ONLINE / "vcelink_端面类型图.jpg", 5.55,
                    "图 14  PC、UPC 与 APC 的端面形式对比（来源：VCELINK；APC 端面带角度，夹具定位要求更明确）")

    base.add_heading(doc, "五、老师 PPT 已经给出的两个问题", 1)
    base.add_figure(doc, IMG / "18fdfaab0c4962b082116692a4b36dc285a2dc58fab2caf0bbee041a5293e486.png", 5.65,
                    "图 15  带多工位和自动执行机构的设备示例（来源：老师 PPT）")
    base.add_heading(doc, "5.1 第一个问题：自动化不够", 2)
    base.add_para(doc, "老师 PPT 直接写了“光纤研磨的自动化”。这里说的自动化，不只是加一个机械臂。上下料、装夹、选配方、调压力和转速、换研磨膜、清洗、检查、记录结果，只要其中某一步每次都靠人记、靠人搬，就会带来时间差和操作差。")
    base.add_bullet(doc, "做得慢：上下料、换盘、清洗等动作会占用很多时间。")
    base.add_bullet(doc, "做得不一致：不同人装夹、等待和清洗的习惯不同。")
    base.add_bullet(doc, "不好找原因：出了不良，不知道是哪个动作漏了，还是哪个参数设错了。")
    base.add_heading(doc, "5.2 第二个问题：清洗不稳定", 2)
    base.add_para(doc, "老师 PPT 的另一条主线是“光纤研磨的清洗”。粗研后剩下的粗颗粒，如果跟着夹具、研磨膜或液体进入细研和终抛，很容易在最后又划出痕迹。清洗以后有没有干燥、夹具是不是干净、转运时有没有碰到脏东西，也都要一起看。")
    base.add_figure(doc, ONLINE / "foa_端面清洗工具.jpg", 3.25,
                    "图 16  探针式清洗工具可进入适配器内侧清洁端面（来源：FOA；说明清洗对象不只有外露端面）")
    base.add_figure(doc, ONLINE / "foa_湿干清洗步骤.jpg", 3.35,
                    "图 17  湿—干清洗动作示例（来源：FOA；先用湿区松动残留，再用干区带走液体和颗粒）")
    base.add_note_box(doc, "==一句话记住==：", "清洗的目标不是“洗过了”，而是“下一道工序不会再被前一道的颗粒和液体影响”。", "FFF4CE")

    base.add_heading(doc, "六、从结构和过程再往下想：还可能有哪些问题", 1)
    base.add_para(doc, "下面这些不是说现在的机台一定有故障，而是从加载、传动、耗材和清洗过程里推出来的“可能出问题的地方”。后面去现场时可以按这些点去看、去记数据。")
    base.add_figure(doc, pain_map, 6.15, "图 18  从加载、运动、耗材、清洗到记录的痛点地图（自绘）")
    base.add_heading(doc, "6.1 加载：真实受力可能看不见", 2)
    base.add_para(doc, "砝码重量或气压表给出的只是输入。夹具装得高一点低一点、垫子压缩得多一点少一点、摩擦变大一点，都可能让端面真正受到的力变化。多工位时，中心和边缘的受力也可能不一样。")
    base.add_heading(doc, "6.2 运动：轨迹可能越用越变", 2)
    base.add_para(doc, "齿轮间隙、转速配合、盘面局部磨损，都会让实际轨迹和一开始设想的不一样。结果可能是有的地方磨得多，有的地方磨得少，或者出现重复的环状痕迹。")
    base.add_heading(doc, "6.3 耗材和清洗：颗粒可能被带到下一步", 2)
    base.add_para(doc, "研磨膜什么时候该换、夹具什么时候该洗、清洗液是否还干净，如果没有统一做法，最后的端面缺陷就会忽多忽少。这个问题往往不在最后一步才出现，而是在每一次换膜、换夹具和转运时慢慢积累。")
    base.add_heading(doc, "6.4 记录：没有数据就很难知道哪里错了", 2)
    base.add_para(doc, "老设备可能只显示时间、转速或压力设定值，但不记录实际过程，也不把耗材、清洗情况和显微/干涉结果放在一起。这样一旦出现不良，只能凭经验猜，改完以后也很难说清楚到底有没有变好。")
    base.add_matrix_table(doc,
        ["可能的问题", "现场先看什么", "后面怎么证明它真的有影响"],
        [
            ["各工位受力不一样", "砝码/气缸作用点、夹具支撑、装载数量", "按孔位比较力值、纤高、曲率和缺陷率"],
            ["轨迹或盘垫不均", "齿轮间隙、转速、盘垫局部磨损", "看轨迹视频；比较不同位置的端面结果"],
            ["颗粒和液体被带入下一步", "换膜、换夹具、清洗、干燥和转运", "做清洗前后显微图；记录终抛划痕出现率"],
            ["参数和结果对不上", "机台记录、耗材批次、检查和返工信息", "先建立一张最小记录表，再看问题能不能回溯"],
        ], [2400, 3300, 3660])
    base.add_caption(doc, "表 4  现场看问题时，可以先按这张表记录")

    base.add_heading(doc, "七、下一步先往哪两个方向做", 1)
    base.add_note_box(doc, "==先不要急着把设备全自动化==：", "先从出现频率高、容易测、改动不大的地方做小试验。能看到改善，再决定要不要做更大的改造。", "E2F0D9")
    base.add_heading(doc, "7.1 方向一：让压力更容易调，也更容易知道准不准", 2)
    base.add_para(doc, "这条线对应老师 PPT 里“老式研磨机如何低成本改成压力可变研磨机”。下一步可以比较：可调弹簧、气动加载、压力/位移测量、简单分档控制等方法。先看每种方法能不能让不同工位和不同装载数量时的端面更稳定。")
    base.add_heading(doc, "7.2 方向二：把清洗和换盘做得更固定", 2)
    base.add_para(doc, "这条线对应老师 PPT 里“清洗和更换研磨盘”。下一步可以比较：快速定位盘/夹具、定量喷淋或吸排液、简单干燥、工序互锁和清洁点检。重点不是一开始就做整套产线，而是先减少最常见的漏步骤和颗粒串带。")
    base.add_heading(doc, "7.3 两条线都需要的一件小事：把过程记下来", 2)
    base.add_para(doc, "可以先做一张很简单的记录表：机台、配方、压力/速度/时间、研磨膜批次、清洗状态、操作者、显微或干涉结果、是否返工。这个成本不高，却能帮助后面判断改造有没有用。")
    base.add_matrix_table(doc,
        ["后面可选方向", "先做的小步骤", "主要看什么结果"],
        [
            ["可变压力/受力更一致", "先测不同工位和不同装载数下的受力；再做简单调节和 A/B 比较", "纤高、曲率、同批离散性、良率"],
            ["清洗—换盘半自动化", "把换盘、喷淋/清洗、干燥和点检的顺序固定下来", "节拍、人工时间、终抛划痕、污染重复出现率"],
            ["最小过程记录", "每批按同一张表记录", "能不能回溯缺陷；改进前后有没有数据对比"],
        ], [2500, 4100, 2760])
    base.add_caption(doc, "表 5  后面选方案时，先按“能不能测到改善”来比较")
    base.add_note_box(doc, "==本阶段小结==：", "后面最值得继续细化的两条主线，是“可变压力/受力更一致”和“清洗—换盘半自动化”。先把过程记录做好，后面的比较才不会只靠感觉。", "E2F0D9")

    add_sources(doc)
    base.add_heading(doc, "附：读这份笔记时先记住三句话", 2)
    base.add_bullet(doc, "压力不是只看砝码重量或气压表，而要看端面真正受到的力和它是否均匀。")
    base.add_bullet(doc, "清洗不是最后的附属动作，它直接影响下一道细研和终抛。")
    base.add_bullet(doc, "自动化不是设备越复杂越好；先把高频、容易出错的动作固定下来，往往更合适。")

    doc.core_properties.title = "光通信研磨机第一阶段预习笔记"
    doc.core_properties.subject = "结构、用途、工作过程、使用场景与问题"
    doc.core_properties.author = "2026 暑期实习项目"
    mark_table_headers(doc)
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_note()
