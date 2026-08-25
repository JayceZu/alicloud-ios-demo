#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate project introduction PPT and Word for alicloud-ios-demo."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from pptx import Presentation
from pptx.dml.color import RGBColor as PptRGB
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches as PptInches, Pt as PptPt

OUT_DIR = Path("/workspace/docs")
ARTIFACT_DIR = Path("/opt/cursor/artifacts")
OUT_DIR.mkdir(parents=True, exist_ok=True)
ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

ORANGE = PptRGB(0xFF, 0x6A, 0x00)
NAVY = PptRGB(0x0F, 0x28, 0x46)
WHITE = PptRGB(0xFF, 0xFF, 0xFF)
MUTED = PptRGB(0x48, 0x65, 0x81)
LIGHT_BG = PptRGB(0xF3, 0xF6, 0xFA)
ACCENT_LINE = PptRGB(0xFF, 0x6A, 0x00)

DOC_ORANGE = RGBColor(0xFF, 0x6A, 0x00)
DOC_NAVY = RGBColor(0x0F, 0x28, 0x46)
DOC_MUTED = RGBColor(0x48, 0x65, 0x81)

DEMOS = [
    ("HTTPDNS", "httpdns_ios_demo", "HTTP 域名解析，防劫持、精准调度；覆盖 HTTPS/SNI、AFN、Alamofire、AVPlayer"),
    ("移动推送", "mpush_ios_demo 等", "ObjC / Swift / React Native 多端示例：通知、账号标签、富媒体 Extension"),
    ("移动数据分析", "man_ios_demo", "登录/页面/自定义/性能/网络埋点，支持 H5 JSBridge"),
    ("用户反馈", "feedback_ios_demo", "文字、图片、语音反馈，未读数与扫码预览"),
    ("对象存储 OSS", "oss_ios_demo", "上传下载、分片、断点续传、Bucket/Object 管理"),
    ("性能监控 APM", "apm_ios_demo", "页面与网络性能自动采集"),
    ("崩溃分析", "crash_ios_demo", "Crash / 卡顿触发、自定义环境与异常上报"),
    ("远程日志 TLog", "tlog_ios_demo", "多级别远程日志写入与上报"),
    ("热修复 HotFix", "hotfix_ios_demo", "远程/本地 Lua 补丁拉取与生效验证"),
    ("应用更新", "devops_ios_demo", "版本检查与自定义更新弹窗"),
    ("移动加速", "mac_ios_demo / v2", "加速初始化、启停与 Native 请求对比"),
    ("云码广告", "cloudcode-ios-demo", "Banner / 插屏 / 开屏 / 信息流广告"),
]

CAPABILITY_GROUPS = [
    ("网络与加速", "HTTPDNS、移动加速 MAC"),
    ("消息触达", "移动推送（ObjC / Swift / RN）"),
    ("数据与运营", "移动数据分析、用户反馈"),
    ("存储", "对象存储 OSS"),
    ("质量保障", "APM、Crash、TLog"),
    ("运维发布", "HotFix、应用更新"),
    ("商业变现", "云码广告 CloudCode"),
]


def _set_run_font(run, name="Microsoft YaHei", size=18, bold=False, color=NAVY):
    run.font.name = name
    run.font.size = PptPt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    # Ensure East Asian font is set for Chinese text in PowerPoint.
    try:
        rPr = run._r.get_or_add_rPr()
        rFonts = rPr.get_or_add_rFonts()
        rFonts.set(qn("a:ea"), name)
        rFonts.set(qn("a:cs"), name)
    except Exception:
        pass


def _add_bg(slide, color):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, PptInches(13.333), PptInches(7.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    # send to back
    spTree = slide.shapes._spTree
    sp = shape._element
    spTree.remove(sp)
    spTree.insert(2, sp)


def _add_accent_bar(slide, top=0):
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, top, PptInches(13.333), PptInches(0.08)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = ORANGE
    bar.line.fill.background()


def _title_box(slide, text, left=0.7, top=0.35, width=11.8, height=0.7, size=28):
    box = slide.shapes.add_textbox(
        PptInches(left), PptInches(top), PptInches(width), PptInches(height)
    )
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    _set_run_font(run, size=size, bold=True, color=NAVY)
    return box


def _bullet_box(slide, items, left=0.8, top=1.3, width=11.5, height=5.5, size=16):
    box = slide.shapes.add_textbox(
        PptInches(left), PptInches(top), PptInches(width), PptInches(height)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = 0
        p.space_after = PptPt(10)
        run = p.add_run()
        run.text = "•  " + item
        _set_run_font(run, size=size, color=NAVY)
    return box


def build_pptx(path: Path):
    prs = Presentation()
    prs.slide_width = PptInches(13.333)
    prs.slide_height = PptInches(7.5)
    blank = prs.slide_layouts[6]

    # 1. Cover
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, NAVY)
    glow = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, PptInches(8.5), PptInches(-1.2), PptInches(6), PptInches(6)
    )
    glow.fill.solid()
    glow.fill.fore_color.rgb = PptRGB(0x1A, 0x3F, 0x6B)
    glow.line.fill.background()

    brand = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(2.1), PptInches(11), PptInches(1.1)
    )
    tf = brand.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "阿里云移动云"
    _set_run_font(run, size=44, bold=True, color=WHITE)

    sub = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(3.2), PptInches(11), PptInches(0.6)
    )
    p = sub.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = "iOS Demo 项目介绍"
    _set_run_font(run, size=28, bold=True, color=ORANGE)

    desc = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(4.0), PptInches(10), PptInches(1.2)
    )
    p = desc.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = "ApsaraMobile / EMAS 官方示例合集\n覆盖推送、HTTPDNS、数据分析、反馈、质量保障等核心能力"
    _set_run_font(run, size=16, color=PptRGB(0xC8, 0xD6, 0xE5))

    foot = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(6.7), PptInches(11), PptInches(0.4)
    )
    p = foot.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = "仓库：alicloud-ios-demo  |  控制台：emas.console.aliyun.com"
    _set_run_font(run, size=12, color=PptRGB(0x9D, 0xB0, 0xC7))

    # 2. Agenda
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "目录")
    _bullet_box(
        slide,
        [
            "项目定位与价值",
            "仓库结构与技术特征",
            "产品能力矩阵",
            "重点 Demo 能力速览",
            "通用接入模式",
            "本地运行建议",
            "相关资源",
        ],
        top=1.4,
        size=20,
    )

    # 3. Positioning
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "项目定位")
    _bullet_box(
        slide,
        [
            "阿里云 ApsaraMobile（移动云 / EMAS）iOS 示例合集",
            "沉淀阿里巴巴移动中台能力，帮助开发者快速集成移动基础设施",
            "每个子目录为独立 Xcode 工程，可单独打开、编译与运行",
            "目标：降低 SDK 接入成本，提供可对照的真实业务场景示例",
            "适用对象：iOS / 跨端工程师、架构与测试同学、产品技术评估",
        ],
        top=1.35,
        size=18,
    )

    # 4. Structure
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "仓库结构与技术特征")

    cards = [
        ("形态", "多工程并列\n互不依赖"),
        ("语言", "Objective-C 为主\n含 Swift / RN"),
        ("依赖", "CocoaPods\n或本地 Framework"),
        ("配置", "Info.plist\n或 appKey/Secret"),
    ]
    for i, (title, body) in enumerate(cards):
        left = 0.7 + i * 3.1
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            PptInches(left),
            PptInches(1.6),
            PptInches(2.9),
            PptInches(2.6),
        )
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = PptRGB(0xD7, 0xE0, 0xEA)
        card.adjustments[0] = 0.1

        tbox = slide.shapes.add_textbox(
            PptInches(left + 0.2), PptInches(1.9), PptInches(2.5), PptInches(0.5)
        )
        p = tbox.text_frame.paragraphs[0]
        run = p.add_run()
        run.text = title
        _set_run_font(run, size=18, bold=True, color=ORANGE)

        bbox = slide.shapes.add_textbox(
            PptInches(left + 0.2), PptInches(2.55), PptInches(2.5), PptInches(1.3)
        )
        tf = bbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = body
        _set_run_font(run, size=15, color=NAVY)

    note = slide.shapes.add_textbox(
        PptInches(0.7), PptInches(4.7), PptInches(12), PptInches(1.8)
    )
    tf = note.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "说明"
    _set_run_font(run, size=16, bold=True, color=NAVY)
    p = tf.add_paragraph()
    run = p.add_run()
    run.text = "•  共 15+ 个 Demo 目录，覆盖网络、推送、数据、存储、质量、运维与广告等场景"
    _set_run_font(run, size=15, color=MUTED)
    p = tf.add_paragraph()
    run = p.add_run()
    run.text = "•  Demo 密钥仅用于示例运行；生产环境请使用安全黑匣子等方式保护密钥"
    _set_run_font(run, size=15, color=MUTED)

    # 5. Capability matrix
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "产品能力矩阵")
    for i, (name, detail) in enumerate(CAPABILITY_GROUPS):
        row, col = divmod(i, 2)
        left = 0.7 + col * 6.2
        top = 1.35 + row * 1.35
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            PptInches(left),
            PptInches(top),
            PptInches(5.9),
            PptInches(1.15),
        )
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = PptRGB(0xD7, 0xE0, 0xEA)
        card.adjustments[0] = 0.08

        accent = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            PptInches(left),
            PptInches(top),
            PptInches(0.12),
            PptInches(1.15),
        )
        accent.fill.solid()
        accent.fill.fore_color.rgb = ORANGE
        accent.line.fill.background()

        t = slide.shapes.add_textbox(
            PptInches(left + 0.35), PptInches(top + 0.18), PptInches(5.3), PptInches(0.4)
        )
        p = t.text_frame.paragraphs[0]
        run = p.add_run()
        run.text = name
        _set_run_font(run, size=16, bold=True, color=NAVY)

        d = slide.shapes.add_textbox(
            PptInches(left + 0.35), PptInches(top + 0.58), PptInches(5.3), PptInches(0.4)
        )
        p = d.text_frame.paragraphs[0]
        run = p.add_run()
        run.text = detail
        _set_run_font(run, size=13, color=MUTED)

    # 6. Key demos page 1
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "重点 Demo（一）")
    items = []
    for name, folder, desc in DEMOS[:6]:
        items.append(f"{name}（{folder}）：{desc}")
    _bullet_box(slide, items, top=1.25, size=14)

    # 7. Key demos page 2
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "重点 Demo（二）")
    items = []
    for name, folder, desc in DEMOS[6:]:
        items.append(f"{name}（{folder}）：{desc}")
    _bullet_box(slide, items, top=1.25, size=14)

    # 8. Integration
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "通用接入模式")
    steps = [
        ("01", "App 启动", "AppDelegate 中初始化 SDK\nautoInit 或 appKey/secret"),
        ("02", "调用 API", "ViewController / 场景页\n触发核心能力接口"),
        ("03", "验证结果", "控制台查看数据\n或 UI 展示回调结果"),
    ]
    for i, (num, title, body) in enumerate(steps):
        left = 0.9 + i * 4.1
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            PptInches(left + 1.35),
            PptInches(1.6),
            PptInches(0.9),
            PptInches(0.9),
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = ORANGE
        circle.line.fill.background()
        nbox = slide.shapes.add_textbox(
            PptInches(left + 1.35), PptInches(1.75), PptInches(0.9), PptInches(0.6)
        )
        p = nbox.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = num
        _set_run_font(run, size=16, bold=True, color=WHITE)

        tbox = slide.shapes.add_textbox(
            PptInches(left), PptInches(2.75), PptInches(3.6), PptInches(0.5)
        )
        p = tbox.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = title
        _set_run_font(run, size=18, bold=True, color=NAVY)

        bbox = slide.shapes.add_textbox(
            PptInches(left), PptInches(3.35), PptInches(3.6), PptInches(1.2)
        )
        tf = bbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = body
        _set_run_font(run, size=14, color=MUTED)

        if i < 2:
            arrow = slide.shapes.add_textbox(
                PptInches(left + 3.45), PptInches(1.75), PptInches(0.6), PptInches(0.5)
            )
            p = arrow.text_frame.paragraphs[0]
            run = p.add_run()
            run.text = "→"
            _set_run_font(run, size=24, bold=True, color=ORANGE)

    tip = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(5.2), PptInches(11.5), PptInches(1.5)
    )
    tf = tip.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "共性能力"
    _set_run_font(run, size=16, bold=True, color=NAVY)
    for line in [
        "•  自动初始化：从 AliyunEmasServices-Info.plist 读取配置",
        "•  手动初始化：代码传入 appKey / appSecret",
        "•  HA 相关产品（APM / Crash / TLog）常配合 AlicloudHAProvider 启动",
    ]:
        p = tf.add_paragraph()
        run = p.add_run()
        run.text = line
        _set_run_font(run, size=14, color=MUTED)

    # 9. How to run
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, LIGHT_BG)
    _add_accent_bar(slide)
    _title_box(slide, "本地运行建议")
    _bullet_box(
        slide,
        [
            "使用 Xcode 打开目标 Demo 的 .xcodeproj / .xcworkspace",
            "若存在 Podfile，先执行 pod install",
            "在 EMAS 控制台创建应用，配置 appKey / appSecret 或 Info.plist",
            "按页面按钮触发能力，并在控制台核对推送 / 埋点 / 日志结果",
            "推送类 Demo 需配置 APNs 证书与真实设备联调",
            "建议先从 HTTPDNS 或移动推送 Demo 入手，路径清晰、场景完整",
        ],
        top=1.35,
        size=17,
    )

    # 10. Closing
    slide = prs.slides.add_slide(blank)
    _add_bg(slide, NAVY)
    title = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(2.4), PptInches(11.5), PptInches(0.8)
    )
    p = title.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = "相关资源"
    _set_run_font(run, size=32, bold=True, color=WHITE)

    body = slide.shapes.add_textbox(
        PptInches(0.9), PptInches(3.4), PptInches(11.5), PptInches(2.5)
    )
    tf = body.text_frame
    tf.word_wrap = True
    lines = [
        "移动云控制台：https://emas.console.aliyun.com/",
        "SDK 下载说明：https://help.aliyun.com/document_detail/169962.html",
        "仓库文档：README.md、docs/功能说明.md",
        "主题预览页：docs/theme-demo.html（支持浅色 / 深色切换）",
    ]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = PptPt(8)
        run = p.add_run()
        run.text = line
        _set_run_font(run, size=16, color=PptRGB(0xC8, 0xD6, 0xE5))

    prs.save(str(path))


def _set_doc_style(doc: Document):
    style = doc.styles["Normal"]
    style.font.name = "Microsoft YaHei"
    style.font.size = Pt(11)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    for level in range(1, 4):
        try:
            hs = doc.styles[f"Heading {level}"]
            hs.font.name = "Microsoft YaHei"
            hs.font.color.rgb = DOC_NAVY
            hs._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
            if level == 1:
                hs.font.size = Pt(18)
            elif level == 2:
                hs.font.size = Pt(14)
            else:
                hs.font.size = Pt(12)
        except KeyError:
            pass


def _add_heading(doc, text, level=1):
    return doc.add_heading(text, level=level)


def _add_para(doc, text, bold=False, color=None, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    if color:
        run.font.color.rgb = color
    return p


def build_docx(path: Path):
    doc = Document()
    _set_doc_style(doc)

    # Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("阿里云移动云 iOS Demo")
    run.bold = True
    run.font.size = Pt(22)
    run.font.color.rgb = DOC_NAVY
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("项目介绍文档")
    run.font.size = Pt(16)
    run.font.color.rgb = DOC_ORANGE
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = meta.add_run("仓库：alicloud-ios-demo　｜　产品线：ApsaraMobile / EMAS")
    run.font.size = Pt(10)
    run.font.color.rgb = DOC_MUTED
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

    _add_heading(doc, "一、项目概述", 1)
    _add_para(
        doc,
        "本仓库是阿里云 ApsaraMobile（移动云 / EMAS）面向 iOS 开发者的官方示例合集。"
        "阿里云移动云沉淀了阿里巴巴多年移动互联网系统架构积累，汇聚并开放移动中台核心技术能力，"
        "期望为广大开发者提供稳定、弹性、安全、快速的移动应用基础设施，帮助构建工程化、系统化、智能化的企业级移动研发体系。",
    )
    _add_para(
        doc,
        "仓库内每个子目录对应一个独立的 Xcode Demo 工程，分别演示不同 SDK 的初始化方式、核心 API 与典型业务场景。"
        "工程之间互不依赖，可按需单独打开运行。",
    )

    _add_heading(doc, "二、项目目标与适用对象", 1)
    _add_heading(doc, "2.1 项目目标", 2)
    for item in [
        "降低 EMAS 各产品 iOS SDK 的接入门槛与联调成本",
        "提供可对照源码的真实场景示例（网络、推送、埋点、反馈、质量等）",
        "统一展示自动初始化、手动初始化、日志与回调等通用模式",
        "作为技术评估与 PoC 的参考实现",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    _add_heading(doc, "2.2 适用对象", 2)
    for item in [
        "iOS / React Native 客户端工程师",
        "移动架构与基础设施工程师",
        "测试与质量保障同学",
        "需要评估阿里云移动产品能力的技术管理者",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    _add_heading(doc, "三、技术特征", 1)
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    hdr[0].text = "维度"
    hdr[1].text = "说明"
    rows = [
        ("工程形态", "多工程并列，互不依赖，可单独打开运行"),
        ("开发语言", "以 Objective-C 为主；推送另有 Swift、React Native 示例"),
        ("依赖管理", "多数通过 CocoaPods（Alicloud*）；部分使用本地 .framework"),
        ("配置方式", "AliyunEmasServices-Info.plist，或代码内 appKey / appSecret"),
        ("验证方式", "本地 UI 触发 + EMAS 控制台查看推送 / 埋点 / 日志 / 崩溃等数据"),
    ]
    for a, b in rows:
        cells = table.add_row().cells
        cells[0].text = a
        cells[1].text = b

    _add_heading(doc, "四、产品能力矩阵", 1)
    _add_para(doc, "按能力域归类如下：")
    matrix = doc.add_table(rows=1, cols=2)
    matrix.style = "Table Grid"
    matrix.rows[0].cells[0].text = "能力域"
    matrix.rows[0].cells[1].text = "对应 Demo / 产品"
    for name, detail in CAPABILITY_GROUPS:
        cells = matrix.add_row().cells
        cells[0].text = name
        cells[1].text = detail

    _add_heading(doc, "五、Demo 清单与功能说明", 1)
    _add_para(
        doc,
        "以下为仓库内主要 Demo 的产品定位与核心演示点。更细的入口文件与依赖说明可参考 docs/功能说明.md。",
    )
    for name, folder, desc in DEMOS:
        _add_heading(doc, f"{name}（{folder}）", 2)
        _add_para(doc, desc)

    _add_heading(doc, "六、通用接入模式", 1)
    _add_para(doc, "多数 Demo 遵循统一结构：")
    for item in [
        "App 启动：在 AppDelegate 中初始化 SDK（autoInit 或传入 appKey/secret）",
        "业务调用：在 ViewController / 场景页调用核心 API",
        "结果验证：在 EMAS 控制台查看数据，或在 App UI 中展示回调",
    ]:
        doc.add_paragraph(item, style="List Number")

    _add_para(doc, "共性能力包括：", bold=True)
    for item in [
        "自动初始化：从 AliyunEmasServices-Info.plist 读取配置",
        "手动初始化：代码传入 appKey / appSecret",
        "日志开关：便于本地调试",
        "HA 相关产品（APM / Crash / TLog）常配合 AlicloudHAProvider 启动",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    note = doc.add_paragraph()
    run = note.add_run(
        "注意：Demo 中的账号与密钥仅为方便例程运行。生产环境请使用安全黑匣子或其他方式保障密钥安全。"
    )
    run.italic = True
    run.font.color.rgb = DOC_MUTED
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

    _add_heading(doc, "七、本地运行建议", 1)
    for item in [
        "使用 Xcode 打开目标 Demo 的 .xcodeproj 或 .xcworkspace",
        "若存在 Podfile，先执行 pod install",
        "在 EMAS 控制台创建对应应用，填入 appKey / appSecret 或配置 Info.plist",
        "按 Demo 页面按钮触发能力，并在控制台核对结果",
        "推送类 Demo 需配置 APNs 证书，建议使用真机联调",
        "建议优先从 HTTPDNS 或移动推送 Demo 入手，场景完整、路径清晰",
    ]:
        doc.add_paragraph(item, style="List Number")

    _add_heading(doc, "八、相关资源", 1)
    for item in [
        "移动云控制台：https://emas.console.aliyun.com/",
        "SDK 下载说明：https://help.aliyun.com/document_detail/169962.html",
        "仓库 README：README.md",
        "功能说明文档：docs/功能说明.md",
        "交互主题预览：docs/theme-demo.html",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    _add_heading(doc, "九、总结", 1)
    _add_para(
        doc,
        "alicloud-ios-demo 以「一产品一 Demo」的方式，系统展示了阿里云移动云在 iOS 端的核心能力。"
        "开发者可直接对照源码完成接入，也可按能力域选型做技术评估与 PoC。"
        "建议结合 EMAS 控制台与官方文档，在真实应用中逐步落地推送、解析、数据与质量保障等能力。",
    )

    doc.save(str(path))


def main():
    pptx_path = OUT_DIR / "阿里云移动云iOS-Demo项目介绍.pptx"
    docx_path = OUT_DIR / "阿里云移动云iOS-Demo项目介绍.docx"
    build_pptx(pptx_path)
    build_docx(docx_path)
    # also copy to artifacts for easy download from agent UI
    import shutil

    shutil.copy2(pptx_path, ARTIFACT_DIR / pptx_path.name)
    shutil.copy2(docx_path, ARTIFACT_DIR / docx_path.name)
    print(f"PPTX: {pptx_path} ({pptx_path.stat().st_size} bytes)")
    print(f"DOCX: {docx_path} ({docx_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
