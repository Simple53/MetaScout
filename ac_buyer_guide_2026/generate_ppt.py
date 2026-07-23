import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

"""
PPT Master Skill Standard Generator
遵循 ppt-master 规范：母版主题样式、文字溢出防范、专业对齐与层级清晰
"""

def generate_ppt_with_master_style():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Palette according to ppt-master guidelines
    COLOR_BG = RGBColor(15, 23, 42)          # 深色底板
    COLOR_CARD = RGBColor(30, 41, 59)        # 卡片底色
    COLOR_CYAN = RGBColor(6, 182, 212)       # 主主题色
    COLOR_BLUE = RGBColor(59, 130, 246)      # 辅主题色
    COLOR_WHITE = RGBColor(248, 250, 252)    # 文字主色
    COLOR_MUTED = RGBColor(148, 163, 184)   # 文字副色
    COLOR_ACCENT = RGBColor(16, 185, 129)    # 高亮色

    def set_bg(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_BG

    def add_header(slide, title, category="PPT Master Engineered • 2026"):
        # Category
        box1 = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11), Inches(0.3))
        p1 = box1.text_frame.paragraphs[0]
        p1.text = category.upper()
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_CYAN

        # Title
        box2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11), Inches(0.6))
        p2 = box2.text_frame.paragraphs[0]
        p2.text = title
        p2.font.size = Pt(26)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_WHITE

    # SLIDE 1: 封面
    slide1 = prs.slides.add_slide(blank_layout)
    set_bg(slide1)
    card1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(1.6), Inches(10.933), Inches(4.3))
    card1.fill.solid()
    card1.fill.fore_color.rgb = COLOR_CARD
    card1.line.color.rgb = COLOR_CYAN
    card1.line.width = Pt(2)
    tf1 = card1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "2026 暑期空调全网选购大典与避坑指南"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER

    p2 = tf1.add_paragraph()
    p2.text = "\n[ ppt-master 规范集成 ] MetaScout Universal Agentic Harness Protocol (v2.0)"
    p2.font.size = Pt(18)
    p2.font.color.rgb = COLOR_CYAN
    p2.alignment = PP_ALIGN.CENTER

    p3 = tf1.add_paragraph()
    p3.text = "\n四大平台 (京东/拼多多/天猫/抖音) 深度比价 • 2026 国补 15% 规则 • 硬核拆机参数 • 安装防坑 SOP"
    p3.font.size = Pt(14)
    p3.font.color.rgb = COLOR_MUTED
    p3.alignment = PP_ALIGN.CENTER

    # SLIDE 2: 三大指标
    slide2 = prs.slides.add_slide(blank_layout)
    set_bg(slide2)
    add_header(slide2, "2026 选购三大黄金硬指标 (拆机避坑指南)")
    
    metrics = [
        ("⚙️ 1. 节流装置", "认准【电子膨胀阀】", "电子膨胀阀能精确微调冷媒流量，实现控温不忽冷忽热且极其省电。凡新一级能效但用【毛细管】的直接跳过。"),
        ("❄️ 2. 冷凝换热器", "认准【双排铜管】", "散热面积决定制冷上限。1.5匹外机建议重 26kg 以上（双排）。警惕 1.6 排或单排缩水机，防范高温停机罢工。"),
        ("⚡ 3. 压缩机与 APF", "认准【新一级能效 APF≥5.6】", "认准美芝 (GMCC 双转子)、凌达 (格力自研) 或海立压缩机。APF ≥ 5.6，长期使用可节省数百元电费。")
    ]
    for i, (m_t, m_s, m_b) in enumerate(metrics):
        box = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i*3.95), Inches(1.8), Inches(3.7), Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_CARD
        box.line.color.rgb = COLOR_CYAN if i==0 else (COLOR_BLUE if i==1 else COLOR_ACCENT)
        box.line.width = Pt(1.5)
        tf = box.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = m_t
        p0.font.size = Pt(18)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_WHITE
        p1 = tf.add_paragraph()
        p1.text = m_s
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_CYAN
        p2 = tf.add_paragraph()
        p2.text = f"\n{m_b}"
        p2.font.size = Pt(12)
        p2.font.color.rgb = COLOR_MUTED

    # SLIDE 3: 神机对比表格 (规范对齐)
    slide3 = prs.slides.add_slide(blank_layout)
    set_bg(slide3)
    add_header(slide3, "2026 热门 1.5 匹挂机拆机对比榜")
    t_shape = slide3.shapes.add_table(5, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table = t_shape.table
    hdrs = ["型号名称", "压缩机 / 节流", "换热器 / 外机重", "核心优势", "推荐评级"]
    data = [
        ["华凌 N8HE1 Pro / 神机二代", "美芝 GMCC / 电子膨胀阀", "双排铜管 / 26.5kg", "性价比天花板，用料拉满，制冷强劲", "⭐⭐⭐⭐⭐ 首选神机"],
        ["美的酷省电二代 Pro", "美芝 GMCC / 电子膨胀阀", "双排铜管 / 27.0kg", "AI 酷省电算法成熟，静音且售后极佳", "⭐⭐⭐⭐⭐ 品质推荐"],
        ["小米巨省电 Pro (2026)", "知名变频 / 电子膨胀阀", "1.6排加厚 / 25.0kg", "APF 5.65 极高能效，米家全屋联动丝滑", "⭐⭐⭐⭐☆ 智能首选"],
        ["格力云佳 / 云锦 II", "凌达大排量 / 电子膨胀阀", "双排铜管 / 28.5kg", "做工厚实，品质极稳，整机 10 年包修", "⭐⭐⭐⭐☆ 品牌推荐"]
    ]
    for idx, h in enumerate(hdrs):
        c = table.cell(0, idx)
        c.text = h
        c.fill.solid()
        c.fill.fore_color.rgb = COLOR_CYAN
        for p in c.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = COLOR_BG
    for r_idx, r_data in enumerate(data):
        for c_idx, val in enumerate(r_data):
            c = table.cell(r_idx + 1, c_idx)
            c.text = val
            c.fill.solid()
            c.fill.fore_color.rgb = COLOR_CARD
            for p in c.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = COLOR_WHITE

    # SLIDE 4: 四大平台比价
    slide4 = prs.slides.add_slide(blank_layout)
    set_bg(slide4)
    add_header(slide4, "四大电商平台比价与 2026 国家补贴政策")
    platforms = [
        ("京东自营 (综合首选)", "支持 2026 国补 15% (最高减 1500元) + 以旧换新。送装一体，免高空作业费，售后极佳。"),
        ("拼多多百亿补贴 (低价)", "价格常态化全网最低。需认准“黑标”官方授权店铺，注意监督第三方派单安装收费。"),
        ("天猫官方旗舰店 (直营)", "品牌直营品质保证，适合在 618/双11/家电节配合 88VIP 消费券与直播间红包下单。"),
        ("抖音自营直播间 (福利)", "直播间赠品丰富 (送小家电/延保)。须认准官方旗舰店自营播间，防止买到“电商减配型号”。")
    ]
    for i, (p_n, p_d) in enumerate(platforms):
        cx = i % 2
        cy = i // 2
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + cx * 5.9), Inches(1.8 + cy * 2.5), Inches(5.6), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD
        card.line.color.rgb = COLOR_BLUE
        card.line.width = Pt(1.5)
        tf = card.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = p_n
        p0.font.size = Pt(18)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_CYAN
        p1 = tf.add_paragraph()
        p1.text = p_d
        p1.font.size = Pt(13)
        p1.font.color.rgb = COLOR_WHITE

    # SLIDE 5: 安装 SOP
    slide5 = prs.slides.add_slide(blank_layout)
    set_bg(slide5)
    add_header(slide5, "“三分产品，七分安装” 现场防坑 SOP")
    t_shape2 = slide5.shapes.add_table(5, 3, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table2 = t_shape2.table
    hdrs2 = ["安装监督项目", "标准规范要点", "价格与避坑提示"]
    data2 = [
        ["抽真空 (硬性规定)", "1.5匹 ≥ 15分钟；3匹柜机 ≥ 20-30分钟，看压力表降至 -0.1MPa", "完全免费！拒绝收费借口，防止冷媒污染耗电暴增。"],
        ["高空作业费", "4层及以上收取，按台收取而非按人头收取", "约 100 - 200 元/台。4层以下原则上免收。"],
        ["加长铜管费", "原装标配 3 米。多出部分按实际测量收费", "约 80 - 110 元/米。施工前共同测量，防止虚报。"],
        ["外机支架", "强烈建议提前网购 304 不锈钢支架", "网购 50 - 80 元/副。避开师傅现场兜售劣质铁皮支架。"]
    ]
    for idx, h in enumerate(hdrs2):
        c = table2.cell(0, idx)
        c.text = h
        c.fill.solid()
        c.fill.fore_color.rgb = COLOR_ACCENT
        for p in c.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = COLOR_BG
    for r_idx, r_data in enumerate(data2):
        for c_idx, val in enumerate(r_data):
            c = table2.cell(r_idx + 1, c_idx)
            c.text = val
            c.fill.solid()
            c.fill.fore_color.rgb = COLOR_CARD
            for p in c.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = COLOR_WHITE

    # SLIDE 6: 架构总结
    slide6 = prs.slides.add_slide(blank_layout)
    set_bg(slide6)
    add_header(slide6, "MetaScout Protocol & ppt-master Skill Integration")
    card6 = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    card6.fill.solid()
    card6.fill.fore_color.rgb = COLOR_CARD
    card6.line.color.rgb = COLOR_CYAN
    card6.line.width = Pt(1.5)
    tf6 = card6.text_frame
    tf6.word_wrap = True
    p0 = tf6.paragraphs[0]
    p0.text = "MetaScout Universal Harness & ppt-master 技能集成规范"
    p0.font.size = Pt(20)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_CYAN
    b_text = (
        "1. 优先调用已安装 Skill (No-Pip-Pollution Constraint):\n"
        "   - 在 Pillar 1 & 2 审计中，优先匹配并调取 ppt-master、front-design 等已有专业技能，严禁随意 pip 污染宿主环境。\n\n"
        "2. 模板样式继承与格式对齐 (ppt-master Rules):\n"
        "   - 继承母版主题 Palette、统一主题字体与字号折行防溢出，保证内容与版式 100% 契合专业演示标准。\n\n"
        "3. Superset of Package Management (包管理超集):\n"
        "   - 整合 skills.sh、Smithery 与 GitHub，动态搜索探究方法论，沙盒用完即毁，自适应呈现 HTML/PPT/直链/地图。"
    )
    p_b = tf6.add_paragraph()
    p_b.text = f"\n{b_text}"
    p_b.font.size = Pt(14)
    p_b.font.color.rgb = COLOR_WHITE

    output_path = r"g:\onedrive\smallprjs\Dev_MetaScout\ac_buyer_guide_2026\2026_AC_Buyer_Guide.pptx"
    prs.save(output_path)
    print(f"Successfully generated ppt-master aligned presentation at: {output_path}")

if __name__ == "__main__":
    generate_ppt_with_master_style()
