#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成系统架构图和流程图
使用PPT格式（可导入Visio编辑）
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml
import os


def create_system_architecture_slide(prs):
    """创建系统整体架构图"""
    slide_layout = prs.slide_layouts[6]  # 空白布局
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "无人机飞行申请系统 - 整体架构图"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 颜色定义
    COLOR_CLIENT = RGBColor(91, 155, 213)      # 蓝色 - 客户端
    COLOR_GATEWAY = RGBColor(237, 125, 49)     # 橙色 - 网关
    COLOR_SERVICE = RGBColor(112, 173, 71)     # 绿色 - 服务
    COLOR_DATA = RGBColor(165, 105, 189)       # 紫色 - 数据
    COLOR_EXTERNAL = RGBColor(128, 128, 128)   # 灰色 - 外部
    
    # ===== 第一层：客户端层 =====
    client_y = Cm(2.5)
    clients = [
        ("H5用户端\n(Vue3 + Vant)", Cm(2)),
        ("Web管理端\n(Vue3 + Element)", Cm(8)),
        ("遥控器设备端\n(Embedded)", Cm(14)),
        ("国家UOM系统\n(外部接口)", Cm(20)),
    ]
    
    for text, x in clients:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, client_y, Cm(5), Cm(2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CLIENT
        shape.line.color.rgb = RGBColor(255, 255, 255)
        shape.line.width = Pt(2)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(11)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # ===== 第二层：网关层 =====
    gateway_y = Cm(5.5)
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(8), gateway_y, Cm(9), Cm(1.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLOR_GATEWAY
    shape.line.color.rgb = RGBColor(255, 255, 255)
    shape.line.width = Pt(2)
    
    tf = shape.text_frame
    tf.text = "API Gateway (Traefik/Nginx) - 负载均衡、认证鉴权、限流熔断"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].font.name = "微软雅黑"
    tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # ===== 第三层：服务层 =====
    service_y = Cm(8)
    services = [
        ("用户服务\nuser-svc\nFastAPI", Cm(1)),
        ("设备服务\ndevice-svc\nFastAPI", Cm(5.5)),
        ("飞行服务\nflight-svc\nFastAPI", Cm(10)),
        ("激活服务\nactivate-svc\nFastAPI", Cm(14.5)),
        ("UOM对接\nuom-svc\nFastAPI", Cm(19)),
    ]
    
    for text, x in services:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, service_y, Cm(4), Cm(2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_SERVICE
        shape.line.color.rgb = RGBColor(255, 255, 255)
        shape.line.width = Pt(2)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 第二行服务
    service_y2 = Cm(11)
    services2 = [
        ("认证服务\nauth-svc", Cm(3)),
        ("通知服务\nnotify-svc", Cm(7.5)),
        ("文件服务\nfile-svc", Cm(12)),
        ("后台服务\nadmin-svc", Cm(16.5)),
    ]
    
    for text, x in services2:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, service_y2, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_SERVICE
        shape.line.color.rgb = RGBColor(255, 255, 255)
        shape.line.width = Pt(2)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # ===== 第四层：数据层 =====
    data_y = Cm(14)
    data_services = [
        ("PostgreSQL\n主从集群", Cm(2)),
        ("Redis\n缓存/会话", Cm(7)),
        ("RabbitMQ\n消息队列", Cm(12)),
        ("MinIO\n对象存储", Cm(17)),
    ]
    
    for text, x in data_services:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, data_y, Cm(5), Cm(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_DATA
        shape.line.color.rgb = RGBColor(255, 255, 255)
        shape.line.width = Pt(2)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(11)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # ===== 连接线 =====
    # 客户端到网关
    for x in [Cm(4.5), Cm(10.5), Cm(16.5)]:
        line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x, Cm(4.5), Cm(12.5), Cm(5.5))
        line.line.color.rgb = RGBColor(100, 100, 100)
        line.line.width = Pt(1.5)
    
    # 网关到服务
    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(12.5), Cm(7), Cm(12.5), Cm(8))
    line.line.color.rgb = RGBColor(100, 100, 100)
    line.line.width = Pt(1.5)
    
    # 服务到数据
    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(12.5), Cm(12.5), Cm(12.5), Cm(14))
    line.line.color.rgb = RGBColor(100, 100, 100)
    line.line.width = Pt(1.5)
    
    # 图例
    legend_y = Cm(16.5)
    legend_items = [
        ("客户端层", COLOR_CLIENT),
        ("网关层", COLOR_GATEWAY),
        ("服务层", COLOR_SERVICE),
        ("数据层", COLOR_DATA),
    ]
    
    for i, (text, color) in enumerate(legend_items):
        x = Cm(2 + i * 5)
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, legend_y, Cm(1), Cm(0.6))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.color.rgb = RGBColor(255, 255, 255)
        
        label = slide.shapes.add_textbox(x + Cm(1.2), legend_y, Cm(3), Cm(0.6))
        label.text_frame.text = text
        label.text_frame.paragraphs[0].font.size = Pt(10)
        label.text_frame.paragraphs[0].font.name = "微软雅黑"
    
    return slide


def create_business_flow_slide(prs):
    """创建业务流程图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "飞行计划申请业务流程图"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 颜色定义
    COLOR_START = RGBColor(112, 173, 71)      # 绿色 - 开始/结束
    COLOR_PROCESS = RGBColor(91, 155, 213)    # 蓝色 - 处理
    COLOR_DECISION = RGBColor(237, 125, 49)   # 橙色 - 判断
    COLOR_DATA = RGBColor(165, 105, 189)      # 紫色 - 数据
    
    # 流程步骤
    steps = [
        ("用户登录系统", Cm(10), Cm(2.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("选择无人机", Cm(10), Cm(4.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("填写飞行信息\n(目的/时间/区域)", Cm(10), Cm(6.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("空域冲突检测", Cm(10), Cm(9), COLOR_DECISION, MSO_SHAPE.DIAMOND),
        ("提示调整\n飞行区域", Cm(16), Cm(9), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("保存草稿", Cm(6), Cm(9), COLOR_DATA, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("提交审核", Cm(6), Cm(11.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("自动审批?", Cm(6), Cm(14), COLOR_DECISION, MSO_SHAPE.DIAMOND),
        ("人工审核", Cm(2), Cm(14), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("审核通过?", Cm(6), Cm(16.5), COLOR_DECISION, MSO_SHAPE.DIAMOND),
        ("生成激活码", Cm(10), Cm(16.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("设备输入\n激活码", Cm(14), Cm(16.5), COLOR_PROCESS, MSO_SHAPE.ROUNDED_RECTANGLE),
        ("开始飞行", Cm(18), Cm(16.5), COLOR_START, MSO_SHAPE.ROUNDED_RECTANGLE),
    ]
    
    shapes = {}
    for text, x, y, color, shape_type in steps:
        if shape_type == MSO_SHAPE.DIAMOND:
            shape = slide.shapes.add_shape(shape_type, x, y, Cm(3.5), Cm(2))
        else:
            shape = slide.shapes.add_shape(shape_type, x, y, Cm(4), Cm(1.5))
        
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.color.rgb = RGBColor(255, 255, 255)
        shape.line.width = Pt(2)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        shapes[text] = shape
    
    # 添加"审核拒绝"节点
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(6), Cm(19), Cm(4), Cm(1.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(192, 80, 77)
    shape.line.color.rgb = RGBColor(255, 255, 255)
    shape.line.width = Pt(2)
    tf = shape.text_frame
    tf.text = "审核拒绝"
    tf.paragraphs[0].font.size = Pt(9)
    tf.paragraphs[0].font.name = "微软雅黑"
    tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return slide


def create_data_flow_slide(prs):
    """创建数据流图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "系统数据流图"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 外部实体
    entities = [
        ("用户\n(H5/Web)", Cm(1), Cm(4)),
        ("遥控器\n设备", Cm(1), Cm(10)),
        ("UOM\n系统", Cm(20), Cm(7)),
    ]
    
    for text, x, y in entities:
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Cm(3), Cm(2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(91, 155, 213)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 处理过程
    processes = [
        ("用户认证\n注册/登录", Cm(6), Cm(3)),
        ("实名认证\n身份证/人脸", Cm(6), Cm(6)),
        ("设备管理\n增删改查", Cm(6), Cm(9)),
        ("飞行计划\n申请/审批", Cm(11), Cm(3)),
        ("激活码\n生成/验证", Cm(11), Cm(6)),
        ("UOM对接\n数据同步", Cm(11), Cm(9)),
        ("飞行监控\n心跳上报", Cm(16), Cm(6)),
    ]
    
    for text, x, y in processes:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(3.5), Cm(2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(112, 173, 71)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 数据存储
    storages = [
        ("用户数据", Cm(6), Cm(13)),
        ("设备数据", Cm(10), Cm(13)),
        ("计划数据", Cm(14), Cm(13)),
    ]
    
    for text, x, y in storages:
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Cm(3), Cm(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(165, 105, 189)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return slide


def create_frontend_arch_slide(prs):
    """创建前端架构图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "前端架构设计 (Vue3 + TypeScript)"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 视图层
    view_layer = [
        ("H5移动端\n(Vant UI)", Cm(3), Cm(3)),
        ("Web管理端\n(Element Plus)", Cm(9), Cm(3)),
        ("响应式适配\n(Flexible)", Cm(15), Cm(3)),
    ]
    
    for text, x, y in view_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(5), Cm(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(91, 155, 213)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(11)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 业务组件层
    components = [
        ("页面组件\nPages", Cm(2), Cm(6)),
        ("业务组件\nComponents", Cm(6.5), Cm(6)),
        ("地图组件\nMap", Cm(11), Cm(6)),
        ("表单组件\nForm", Cm(15.5), Cm(6)),
        ("图表组件\nChart", Cm(20), Cm(6)),
    ]
    
    for text, x, y in components:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(112, 173, 71)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 核心层
    core_layer = [
        ("Vue3 Composition API\n响应式系统", Cm(2), Cm(9)),
        ("Vue Router\n路由管理", Cm(7), Cm(9)),
        ("Pinia\n状态管理", Cm(12), Cm(9)),
        ("Axios\nHTTP请求", Cm(17), Cm(9)),
    ]
    
    for text, x, y in core_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4.5), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(237, 125, 49)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 工具层
    tools = [
        ("Vite 5\n构建工具", Cm(2), Cm(12)),
        ("TypeScript\n类型系统", Cm(6.5), Cm(12)),
        ("ESLint\n代码规范", Cm(11), Cm(12)),
        ("Vitest\n单元测试", Cm(15.5), Cm(12)),
        ("Vant/Element\nUI库", Cm(20), Cm(12)),
    ]
    
    for text, x, y in tools:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(165, 105, 189)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return slide


def create_backend_arch_slide(prs):
    """创建后端架构图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "后端架构设计 (FastAPI + Python)"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # API层
    api_layer = [
        ("RESTful API\n用户端接口", Cm(2), Cm(3)),
        ("RESTful API\n管理端接口", Cm(7.5), Cm(3)),
        ("Device API\n设备端接口", Cm(13), Cm(3)),
        ("Webhook\nUOM回调", Cm(18.5), Cm(3)),
    ]
    
    for text, x, y in api_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4.5), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(91, 155, 213)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # FastAPI核心
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(8), Cm(5.5), Cm(9), Cm(1.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(237, 125, 49)
    tf = shape.text_frame
    tf.text = "FastAPI Framework - 异步高性能Web框架"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].font.name = "微软雅黑"
    tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 业务层
    business_layer = [
        ("认证服务\nJWT/OAuth2", Cm(2), Cm(8)),
        ("用户服务\nCRUD", Cm(6.5), Cm(8)),
        ("设备服务\nCRUD", Cm(11), Cm(8)),
        ("飞行服务\n计划管理", Cm(15.5), Cm(8)),
        ("UOM服务\n对接适配", Cm(20), Cm(8)),
    ]
    
    for text, x, y in business_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(112, 173, 71)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 数据访问层
    dal_layer = [
        ("SQLAlchemy\nORM", Cm(3), Cm(11)),
        ("Alembic\n迁移", Cm(8), Cm(11)),
        ("Redis-py\n缓存", Cm(13), Cm(11)),
        ("Celery\n异步任务", Cm(18), Cm(11)),
    ]
    
    for text, x, y in dal_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(165, 105, 189)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 基础设施层
    infra_layer = [
        ("Pydantic\n数据验证", Cm(2), Cm(14)),
        ("Uvicorn\nASGI服务器", Cm(6.5), Cm(14)),
        ("Gunicorn\n进程管理", Cm(11), Cm(14)),
        ("Docker\n容器化", Cm(15.5), Cm(14)),
        ("Prometheus\n监控", Cm(20), Cm(14)),
    ]
    
    for text, x, y in infra_layer:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(128, 128, 128)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return slide


def create_database_erd_slide(prs):
    """创建数据库ER图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "数据库ER关系图（核心实体）"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 实体
    entities = [
        ("用户\n(sys_user)", Cm(2), Cm(3), RGBColor(91, 155, 213)),
        ("实名认证\n(user_realname)", Cm(8), Cm(3), RGBColor(112, 173, 71)),
        ("无人机\n(uav_device)", Cm(14), Cm(3), RGBColor(237, 125, 49)),
        ("飞行计划\n(flight_plan)", Cm(2), Cm(8), RGBColor(165, 105, 189)),
        ("激活码\n(flight_activation)", Cm(8), Cm(8), RGBColor(192, 80, 77)),
        ("UOM申请\n(uom_flight_apply)", Cm(14), Cm(8), RGBColor(128, 128, 128)),
    ]
    
    for text, x, y, color in entities:
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Cm(4.5), Cm(2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(10)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 关系说明
    relations = [
        ("1:1 实名认证", Cm(5.5), Cm(3.8)),
        ("1:N 拥有", Cm(12), Cm(3.8)),
        ("1:N 提交", Cm(5.5), Cm(6.5)),
        ("1:1 生成", Cm(10.5), Cm(6.5)),
        ("1:1 同步", Cm(14.5), Cm(6.5)),
    ]
    
    for text, x, y in relations:
        label = slide.shapes.add_textbox(x, y, Cm(3), Cm(0.8))
        label.text_frame.text = text
        label.text_frame.paragraphs[0].font.size = Pt(9)
        label.text_frame.paragraphs[0].font.name = "微软雅黑"
        label.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return slide


def create_deployment_slide(prs):
    """创建部署架构图"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 标题
    title_box = slide.shapes.add_textbox(Cm(1), Cm(0.5), Cm(23), Cm(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "生产环境部署架构图"
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.name = "微软雅黑"
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 负载均衡层
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(9), Cm(2.5), Cm(7), Cm(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(91, 155, 213)
    tf = shape.text_frame
    tf.text = "负载均衡层 (Nginx/Traefik)"
    tf.paragraphs[0].font.size = Pt(11)
    tf.paragraphs[0].font.name = "微软雅黑"
    tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 应用服务层
    app_services = [
        ("API Gateway\nInstance 1", Cm(2), Cm(5)),
        ("API Gateway\nInstance 2", Cm(6), Cm(5)),
        ("User Service\nInstance 1", Cm(10), Cm(5)),
        ("User Service\nInstance 2", Cm(14), Cm(5)),
        ("Flight Service\nInstance 1", Cm(18), Cm(5)),
        ("Flight Service\nInstance 2", Cm(22), Cm(5)),
    ]
    
    for text, x, y in app_services:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(3.5), Cm(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(112, 173, 71)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 数据层
    data_services = [
        ("PostgreSQL\nMaster", Cm(4), Cm(9)),
        ("PostgreSQL\nSlave", Cm(8.5), Cm(9)),
        ("Redis\nMaster", Cm(13), Cm(9)),
        ("Redis\nSlave", Cm(17.5), Cm(9)),
    ]
    
    for text, x, y in data_services:
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Cm(3.5), Cm(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(165, 105, 189)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 存储层
    storage = [
        ("MinIO\n对象存储", Cm(6), Cm(13)),
        ("RabbitMQ\n消息队列", Cm(11), Cm(13)),
        ("Elasticsearch\n搜索引擎", Cm(16), Cm(13)),
    ]
    
    for text, x, y in storage:
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(4), Cm(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(237, 125, 49)
        
        tf = shape.text_frame
        tf.text = text
        tf.paragraphs[0].font.size = Pt(9)
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # 标签
    labels = [
        ("应用服务层 (Docker容器)", Cm(1), Cm(4.5)),
        ("数据持久层", Cm(1), Cm(8.5)),
        ("中间件层", Cm(1), Cm(12.5)),
    ]
    
    for text, x, y in labels:
        label = slide.shapes.add_textbox(x, y, Cm(4), Cm(0.6))
        label.text_frame.text = text
        label.text_frame.paragraphs[0].font.size = Pt(10)
        label.text_frame.paragraphs[0].font.name = "微软雅黑"
        label.text_frame.paragraphs[0].font.bold = True
    
    return slide


def main():
    """主函数"""
    prs = Presentation()
    prs.slide_width = Cm(33.867)  # 16:9 宽度
    prs.slide_height = Cm(19.05)  # 16:9 高度
    
    # 创建各个架构图
    create_system_architecture_slide(prs)
    create_business_flow_slide(prs)
    create_data_flow_slide(prs)
    create_frontend_arch_slide(prs)
    create_backend_arch_slide(prs)
    create_database_erd_slide(prs)
    create_deployment_slide(prs)
    
    # 保存
    output_path = 'f:\\lingma\\test\\无人机飞行申请系统架构图.pptx'
    prs.save(output_path)
    print(f"架构图PPT已生成: {output_path}")
    print("提示：该PPT文件可直接用PowerPoint打开，也可导入Visio进行进一步编辑")


if __name__ == '__main__':
    main()
