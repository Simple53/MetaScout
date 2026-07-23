import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # Set slide width and height to 16:9 widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_DARK = RGBColor(15, 23, 42)        # #0f172a
    CARD_BG = RGBColor(30, 41, 59)        # #1e293b
    CYAN_ACCENT = RGBColor(6, 182, 212)   # #06b6d4
    BLUE_ACCENT = RGBColor(59, 130, 246)  # #3b82f6
    TEXT_WHITE = RGBColor(248, 250, 252) # #f8fafc
    TEXT_MUTED = RGBColor(148, 163, 184) # #94a3b8
    GREEN_ACCENT = RGBColor(16, 185, 129) # #10b981

    def add_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_DARK

    def add_header(slide, title_text, category_text="MetaScout Report 2026"):
        # Category Tag
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11), Inches(0.4))
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        p.text = category_text.upper()
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = CYAN_ACCENT

        # Title
        txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11), Inches(0.8))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.size = Pt(26)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    add_background(slide1)

    # Title Card
    shape = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.0))
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = CYAN_ACCENT
    shape.line.width = Pt(2)

    tf = shape.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = "2026 暑期空调全网选购大典与避坑指南"
    p0.font.size = Pt(36)
    p0.font.bold = True
    p0.font.color.rgb = TEXT_WHITE
    p0.alignment = PP_ALIGN.CENTER

    p1 = tf.add_paragraph()
    p1.text = "\nMetaScout Universal Agentic Harness Protocol (v2.0) 特别呈现"
    p1.font.size = Pt(18)
    p1.font.color.rgb = CYAN_ACCENT
    p1.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "\n整合 4 大平台 (京东/拼多多/天猫/抖音) 比价 • 国补 15% 立减 • B站硬核拆机参数对照 • 安装防坑 SOP"
    p2.font.size = Pt(14)
    p2.font.color.rgb = TEXT_MUTED
    p2.alignment = PP_ALIGN.CENTER

    # -------------------------------------------------------------
    # SLIDE 2: Core Metrics (三大黄金指标)
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    add_background(slide2)
    add_header(slide2, "2026 选购三大黄金硬指标 (防坑指南)")

    metrics_data = [
        ("⚙️ 1. 节流装置", "认准【电子膨胀阀】", "电子膨胀阀能精确微调冷媒流量，实现控温不忽冷忽热且省电。凡新一级能效但用【毛细管】的直接跳过。"),
        ("❄️ 2. 冷凝换热器", "认准【双排铜管】", "散热面积决定制冷上限。1.5匹外机建议重 26kg 以上（双排）。警惕 1.6 排或单排缩水机，防范高温停机罢工。"),
        ("⚡ 3. 压缩机与 APF", "认准【新一级能效 APF≥5.6】", "认准美芝 (GMCC 双转子)、凌达 (格力自研) 或海立压缩机。APF ≥ 5.6，长期使用可节省数百元电费。")
    ]

    left_positions = [Inches(0.8), Inches(4.8), Inches(8.8)]
    for i, (title, sub, body) in enumerate(metrics_data):
        card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_positions[i], Inches(1.8), Inches(3.7), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CYAN_ACCENT if i == 0 else (BLUE_ACCENT if i == 1 else GREEN_ACCENT)
        card.line.width = Pt(1.5)

        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(14)
        p_sub.font.bold = True
        p_sub.font.color.rgb = CYAN_ACCENT

        p_body = tf.add_paragraph()
        p_body.text = f"\n{body}"
        p_body.font.size = Pt(13)
        p_body.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 3: Model Comparison Table
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    add_background(slide3)
    add_header(slide3, "2026 热门 1.5匹挂机硬核拆机对比")

    rows, cols = 5, 5
    left, top, width, height = Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8)
    table_shape = slide3.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    headers = ["型号名称", "压缩机 / 节流", "换热器 / 外机重", "核心优势", "推荐评级"]
    data = [
        ["华凌 N8HE1 Pro / 神机二代", "美芝 GMCC / 电子膨胀阀", "双排铜管 / 26.5kg", "性价比天花板，用料拉满，制冷强劲", "⭐⭐⭐⭐⭐ 首选神机"],
        ["美的酷省电二代 Pro", "美芝 GMCC / 电子膨胀阀", "双排铜管 / 27.0kg", "AI 酷省电算法成熟，静音且售后极佳", "⭐⭐⭐⭐⭐ 品质推荐"],
        ["小米巨省电 Pro (2026)", "知名变频 / 电子膨胀阀", "1.6排加厚 / 25.0kg", "APF 5.65 极高能效，米家全屋联动丝滑", "⭐⭐⭐⭐☆ 智能首选"],
        ["格力云佳 / 云锦 II", "凌达大排量 / 电子膨胀阀", "双排铜管 / 28.5kg", "做工厚实，品质极稳，整机 10 年包修", "⭐⭐⭐⭐☆ 品牌推荐"]
    ]

    for col_idx, text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = text
        cell.fill.solid()
        cell.fill.fore_color.rgb = CYAN_ACCENT
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = BG_DARK

    for row_idx, row_data in enumerate(data):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 4: Platforms & Subsidies
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    add_background(slide4)
    add_header(slide4, "四大电商平台比价与 2026 国家补贴政策")

    platforms = [
        ("京东自营 (综合首选)", "支持 2026 国补 15% (最高减 1500元) + 以旧换新。送装一体，免高空作业费，售后极佳。"),
        ("拼多多百亿补贴 (低价)", "价格常态化全网最低。需认准“黑标”官方授权店铺，注意监督第三方派单安装收费。"),
        ("天猫官方旗舰店 (直营)", "品牌直营品质保证，适合在 618/双11/家电节配合 88VIP 消费券与直播间红包下单。"),
        ("抖音自营直播间 (福利)", "直播间赠品丰富 (送小家电/延保)。须认准官方旗舰店自营播间，防止买到“电商减配型号”。")
    ]

    for i, (name, desc) in enumerate(platforms):
        col_idx = i % 2
        row_idx = i // 2
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + col_idx * 5.9), Inches(1.8 + row_idx * 2.5), Inches(5.6), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = BLUE_ACCENT
        card.line.width = Pt(1.5)

        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = CYAN_ACCENT

        p_desc = tf.add_paragraph()
        p_desc.text = desc
        p_desc.font.size = Pt(13)
        p_desc.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 5: Installation SOP
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    add_background(slide5)
    add_header(slide5, "“三分产品，七分安装” 现场防坑 SOP")

    rows, cols = 5, 3
    left, top, width, height = Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8)
    table_shape = slide5.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    headers_sop = ["安装监督项目", "标准规范要点", "价格与避坑提示"]
    data_sop = [
        ["抽真空 (硬性规定)", "1.5匹 ≥ 15分钟；3匹柜机 ≥ 20-30分钟，看压力表降至 -0.1MPa", "完全免费！拒绝收费借口，防止冷媒污染耗电暴增。"],
        ["高空作业费", "4层及以上收取，按台收取而非按人头收取", "约 100 - 200 元/台。4层以下原则上免收。"],
        ["加长铜管费", "原装标配 3 米。多出部分按实际测量收费", "约 80 - 110 元/米。施工前共同测量，防止虚报。"],
        ["外机支架", "强烈建议提前网购 304 不锈钢支架", "网购 50 - 80 元/副。避开师傅现场兜售劣质铁皮支架。"]
    ]

    for col_idx, text in enumerate(headers_sop):
        cell = table.cell(0, col_idx)
        cell.text = text
        cell.fill.solid()
        cell.fill.fore_color.rgb = GREEN_ACCENT
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = BG_DARK

    for row_idx, row_data in enumerate(data_sop):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 6: MetaScout Architecture Summary
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    add_background(slide6)
    add_header(slide6, "MetaScout Universal Agentic Harness Protocol (v2.0)")

    card = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CYAN_ACCENT
    card.line.width = Pt(1.5)

    tf = card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MetaScout Harness 四大自主探究支柱 (Four Pillars Protocol)"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT

    body_text = (
        "1. 发现与审计 (Discovery Protocol):\n"
        "   - 自动捕捉显式触发词 (\"how do I do X\", \"find a skill\") 与隐式需求 (购物/旅游/Vlog/开发分析)。\n\n"
        "2. 自主探究与 Quality Guard (Autonomous Research):\n"
        "   - 检索 skills.sh 开放生态索引库 (npx skills)、Smithery 及 GitHub。自动化 Quality Guard 过滤防线。\n\n"
        "3. 人类预检门禁 (Human-in-the-Loop Gatekeeper):\n"
        "   - 构造结构化 Pre-flight Blueprint 方案蓝图，获得人类显式审批授权后再运行。\n\n"
        "4. 沙盒热插拔与自适应多模态呈报 (Execution & Adaptive Presentation):\n"
        "   - 沙盒隔离挂载工具，任务完成后自我销毁 (用完即毁，零环境污染)。自适应输出直链、路线图、分镜图、HTML/PPT。"
    )
    p_body = tf.add_paragraph()
    p_body.text = f"\n{body_text}"
    p_body.font.size = Pt(14)
    p_body.font.color.rgb = TEXT_WHITE

    # Output file path
    output_dir = r"g:\onedrive\smallprjs\Dev_MetaScout\ac_buyer_guide_2026"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "2026_AC_Buyer_Guide.pptx")
    prs.save(output_path)
    print(f"Presentation successfully created at: {output_path}")

if __name__ == "__main__":
    create_presentation()
