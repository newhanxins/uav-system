#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新设计文档，将数据库从PostgreSQL改为MongoDB
"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_run_font(run, font_name='宋体', font_size=10.5, bold=False):
    """设置字体"""
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)


def add_heading_custom(doc, text, level=1):
    """添加自定义标题"""
    heading = doc.add_heading(level=level)
    run = heading.add_run(text)
    
    if level == 1:
        set_run_font(run, '黑体', 16, True)
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif level == 2:
        set_run_font(run, '黑体', 14, True)
    elif level == 3:
        set_run_font(run, '黑体', 12, True)
    else:
        set_run_font(run, '黑体', 11, True)
    
    return heading


def add_paragraph_custom(doc, text, font_name='宋体', font_size=10.5, bold=False, alignment=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=0.5):
    """添加自定义段落"""
    para = doc.add_paragraph()
    para.paragraph_format.first_line_indent = Cm(first_line_indent)
    para.paragraph_format.line_spacing = 1.5
    run = para.add_run(text)
    set_run_font(run, font_name, font_size, bold)
    para.alignment = alignment
    return para


def add_code_block(doc, code_text):
    """添加代码块"""
    para = doc.add_paragraph()
    para.paragraph_format.left_indent = Cm(1)
    para.paragraph_format.line_spacing = 1.2
    run = para.add_run(code_text)
    set_run_font(run, 'Courier New', 9)
    run.font.color.rgb = RGBColor(50, 50, 50)


def create_mongodb_document():
    """创建MongoDB版本的完整设计文档"""
    doc = Document()
    
    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = '宋体'
    style.font.size = Pt(10.5)
    style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    
    # ========== 封面 ==========
    for _ in range(6):
        doc.add_paragraph()
    
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run('无人机飞行申请系统')
    set_run_font(run, '黑体', 26, True)
    
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run('详细设计说明书（MongoDB版）')
    set_run_font(run, '黑体', 22, True)
    
    for _ in range(8):
        doc.add_paragraph()
    
    # 版本信息表格
    table = doc.add_table(rows=6, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    info_data = [
        ('文档版本', 'V1.1'),
        ('编制日期', '2026-04-16'),
        ('编制人', '系统架构组'),
        ('审核人', ''),
        ('批准人', ''),
        ('密级', '内部保密'),
    ]
    
    for i, (key, value) in enumerate(info_data):
        row = table.rows[i]
        row.cells[0].text = key
        row.cells[1].text = value
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for paragraph in cell.paragraphs:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 10.5)
    
    doc.add_page_break()
    
    # ========== 目录 ==========
    add_heading_custom(doc, '目录', 1)
    
    toc_items = [
        '1. 引言',
        '2. 总体设计',
        '3. 系统功能设计',
        '4. 数据库设计（MongoDB）',
        '5. 接口设计',
        '6. 前端设计',
        '7. 后端设计（FastAPI + MongoDB）',
        '8. 安全设计',
        '9. 非功能性设计',
        '10. 附录',
    ]
    
    for item in toc_items:
        para = doc.add_paragraph(item)
        set_run_font(para.runs[0] if para.runs else para.add_run(item), '宋体', 10.5)
    
    doc.add_page_break()
    
    # ========== 第1章 引言 ==========
    add_heading_custom(doc, '1. 引言', 1)
    
    add_heading_custom(doc, '1.1 编写目的', 2)
    add_paragraph_custom(doc, '本文档是无人机飞行申请系统的详细设计说明书（MongoDB版），旨在为系统开发团队提供全面的技术指导和设计依据。本文档基于MongoDB文档型数据库进行设计，充分利用其灵活的文档模型和强大的地理空间查询能力。')
    
    add_heading_custom(doc, '1.2 项目背景', 2)
    add_paragraph_custom(doc, '根据《无人驾驶航空器飞行管理暂行条例》及相关法规要求，无人机飞行活动需向国家无人驾驶航空器一体化综合监管服务平台（UOM系统）申请飞行许可。本系统采用FastAPI + MongoDB技术栈，实现高性能、高可用的飞行申请管理服务。')
    
    add_heading_custom(doc, '1.3 术语定义', 2)
    
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    
    headers = ['术语', '英文全称', '说明']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 10.5, True)
    
    terms = [
        ('UAV', 'Unmanned Aerial Vehicle', '无人驾驶航空器，即无人机'),
        ('UOM', 'Unmanned Aerial Vehicle Operation Management', '国家无人驾驶航空器一体化综合监管服务平台'),
        ('BSON', 'Binary JSON', 'MongoDB使用的二进制JSON格式'),
        ('GeoJSON', 'Geographic JSON', '地理数据交换格式，MongoDB原生支持'),
        ('2dsphere', '2D Sphere Index', 'MongoDB球面地理空间索引'),
        ('Aggregation', 'Aggregation Pipeline', 'MongoDB聚合管道'),
        ('Motor', 'Motor', 'MongoDB的异步Python驱动'),
        ('Beanie', 'Beanie', 'MongoDB的异步ODM框架'),
    ]
    
    for term, en, desc in terms:
        row = table.add_row()
        row.cells[0].text = term
        row.cells[1].text = en
        row.cells[2].text = desc
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 10.5)
    
    doc.add_page_break()
    
    # ========== 第2章 总体设计 ==========
    add_heading_custom(doc, '2. 总体设计', 1)
    
    add_heading_custom(doc, '2.1 系统概述', 2)
    add_paragraph_custom(doc, '无人机飞行申请系统是一套面向企业用户的SaaS平台，采用FastAPI + MongoDB技术栈构建。系统充分利用MongoDB的文档模型灵活性存储飞行区域等复杂地理数据，利用其强大的地理空间索引实现高效的空域冲突检测。')
    
    add_heading_custom(doc, '2.2 技术架构', 2)
    add_paragraph_custom(doc, '本系统采用前后端分离的微服务架构，技术栈选型如下：')
    
    tech_table = doc.add_table(rows=1, cols=3)
    tech_table.style = 'Table Grid'
    
    headers = ['层级', '技术选型', '版本说明']
    for i, header in enumerate(headers):
        cell = tech_table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 10.5, True)
    
    tech_data = [
        ('前端框架', 'Vue 3 + TypeScript', 'Composition API，响应式系统'),
        ('前端构建', 'Vite 5.x', '快速冷启动，HMR热更新'),
        ('UI组件库', 'Vant 4 (移动端) + Element Plus (PC端)', '按需加载，主题定制'),
        ('后端框架', 'FastAPI', 'Python 3.11+，异步高性能'),
        ('数据库', 'MongoDB 7.0', '文档型数据库，地理空间支持'),
        ('ODM框架', 'Beanie', '异步MongoDB ODM，Pydantic集成'),
        ('数据库驱动', 'Motor', 'MongoDB异步Python驱动'),
        ('缓存', 'Redis 7.x', '会话、缓存、限流'),
        ('消息队列', 'RabbitMQ', '异步任务，削峰填谷'),
        ('对象存储', 'MinIO', '兼容S3协议'),
        ('搜索引擎', 'Elasticsearch 8.x', '日志检索，数据分析'),
        ('网关', 'Traefik / Nginx', '反向代理，负载均衡'),
        ('容器化', 'Docker + Docker Compose', '服务编排，快速部署'),
    ]
    
    for layer, tech, version in tech_data:
        row = tech_table.add_row()
        row.cells[0].text = layer
        row.cells[1].text = tech
        row.cells[2].text = version
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 10.5)
    
    add_heading_custom(doc, '2.3 MongoDB选型理由', 2)
    reasons = [
        ('灵活的文档模型', '飞行区域使用GeoJSON格式存储，MongoDB原生支持，无需复杂的表关联'),
        ('强大的地理空间查询', '内置2dsphere索引，支持$geoIntersects、$nearSphere等地理空间查询操作'),
        ('高性能读写', '内存映射存储引擎，高并发场景下读写性能优异'),
        ('水平扩展', '原生支持分片集群，便于数据量增长时水平扩展'),
        ('聚合管道', '强大的Aggregation Pipeline支持复杂的数据统计和分析'),
        ('异步驱动', 'Motor驱动完美支持async/await，与FastAPI无缝集成'),
    ]
    for title, content in reasons:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    doc.add_page_break()
    
    # ========== 第3章 数据库设计 ==========
    add_heading_custom(doc, '3. 数据库设计（MongoDB）', 1)
    
    add_heading_custom(doc, '3.1 数据库架构', 2)
    add_paragraph_custom(doc, 'MongoDB采用副本集架构部署，一主两从，保证高可用性。生产环境可扩展为分片集群。')
    
    add_code_block(doc, '''# MongoDB连接配置
MONGODB_URL = "mongodb://user:password@host1:27017,host2:27017,host3:27017/uav_db?replicaSet=rs0"

# 数据库: uav_db
# 集合列表:
# - users              # 用户集合
# - user_realnames     # 实名认证集合
# - devices            # 无人机设备集合
# - flight_plans       # 飞行计划集合
# - activations        # 激活码集合
# - activation_records # 激活记录集合
# - uom_logs           # UOM对接日志集合
# - fly_zones          # 禁飞区/限飞区集合
# - audit_logs         # 审批日志集合''')
    
    add_heading_custom(doc, '3.2 集合设计', 2)
    
    add_heading_custom(doc, '3.2.1 用户集合 (users)', 3)
    add_paragraph_custom(doc, '存储用户基础信息。')
    
    add_code_block(doc, '''{
  "_id": ObjectId("..."),
  "user_no": "U202404160001",
  "phone": "13800138000",
  "password": "$2b$12$...",  // BCrypt加密
  "nickname": "飞手001",
  "avatar": "https://xxx/avatar.jpg",
  "user_type": 1,  // 1-个人 2-企业
  "status": 1,     // 0-禁用 1-正常
  "real_name_status": 2,  // 0-未认证 1-认证中 2-已通过 3-已拒绝
  "last_login_time": ISODate("2024-04-16T10:00:00Z"),
  "last_login_ip": "192.168.1.1",
  "create_time": ISODate("2024-04-16T08:00:00Z"),
  "update_time": ISODate("2024-04-16T10:00:00Z"),
  "deleted": false
}

# 索引
db.users.createIndex({ "phone": 1 }, { unique: true })
db.users.createIndex({ "user_no": 1 }, { unique: true })
db.users.createIndex({ "create_time": 1 })''')
    
    add_heading_custom(doc, '3.2.2 无人机设备集合 (devices)', 3)
    add_paragraph_custom(doc, '存储用户无人机设备信息。')
    
    add_code_block(doc, '''{
  "_id": ObjectId("..."),
  "device_no": "D202404160001",
  "user_id": ObjectId("..."),
  "sn_code": "SN123456789",
  "product_model": "Mavic 3",
  "product_name": "DJI Mavic 3",
  "manufacturer": "DJI",
  "weight": 0.895,
  "uav_type": 2,      // 1-微型 2-轻型 3-小型 4-中型 5-大型
  "uav_category": 1,  // 1-多旋翼 2-固定翼 3-直升机 4-其他
  "max_flight_height": 120,
  "max_flight_speed": 19.0,
  "registration_no": "UAS123456789",
  "registration_status": 1,  // 0-未登记 1-已登记
  "purchase_date": ISODate("2024-01-15T00:00:00Z"),
  "status": 1,  // 0-禁用 1-正常 2-报废
  "remark": null,
  "create_time": ISODate("2024-04-16T10:00:00Z"),
  "update_time": ISODate("2024-04-16T10:00:00Z"),
  "deleted": false
}

# 索引
db.devices.createIndex({ "device_no": 1 }, { unique: true })
db.devices.createIndex({ "sn_code": 1 }, { unique: true })
db.devices.createIndex({ "user_id": 1 })
db.devices.createIndex({ "status": 1 })''')
    
    add_heading_custom(doc, '3.2.3 飞行计划集合 (flight_plans)', 3)
    add_paragraph_custom(doc, '存储飞行计划核心信息，利用MongoDB的GeoJSON支持存储飞行区域。')
    
    add_code_block(doc, '''{
  "_id": ObjectId("..."),
  "plan_no": "FP202404160001",
  "user_id": ObjectId("..."),
  "device_id": ObjectId("..."),
  "plan_status": 2,  // 0-草稿 1-待审核 2-通过 3-拒绝 4-取消 5-过期 6-飞行中 7-完成
  "uom_apply_no": "UOM202404160001",
  "uom_status": 2,
  
  // 飞行信息
  "flight_purpose": "航拍测试",
  "flight_type": 1,  // 1-测试 2-作业 3-培训 4-娱乐 5-其他
  "start_time": ISODate("2024-04-20T08:00:00Z"),
  "end_time": ISODate("2024-04-20T10:00:00Z"),
  "max_height": 120,
  "flight_speed": 10.0,
  "pilot_count": 1,
  "is_vlos": true,
  
  // 地理信息 - GeoJSON格式
  "flight_area": {
    "type": "Polygon",
    "coordinates": [[[116.397, 39.909], [116.397, 39.919], 
                     [116.407, 39.919], [116.407, 39.909], 
                     [116.397, 39.909]]]
  },
  "center": {
    "type": "Point",
    "coordinates": [116.402, 39.914]  // [lng, lat]
  },
  "area_radius": null,  // 圆形区域时使用
  "area_size": 10000.0,
  "address": "北京市朝阳区xxx",
  
  // 审核信息
  "submit_time": ISODate("2024-04-16T14:00:00Z"),
  "audit_time": ISODate("2024-04-16T15:00:00Z"),
  "auditor_id": null,
  "audit_remark": null,
  
  // 取消信息
  "cancel_time": null,
  "cancel_reason": null,
  
  // 附件（嵌入式文档）
  "attachments": [
    {
      "file_name": "飞行说明.pdf",
      "file_url": "https://xxx/files/xxx.pdf",
      "file_type": "application/pdf",
      "file_size": 1024000,
      "upload_time": ISODate("2024-04-16T14:00:00Z")
    }
  ],
  
  "remark": null,
  "create_time": ISODate("2024-04-16T10:00:00Z"),
  "update_time": ISODate("2024-04-16T15:00:00Z"),
  "deleted": false
}

# 索引
db.flight_plans.createIndex({ "plan_no": 1 }, { unique: true })
db.flight_plans.createIndex({ "user_id": 1 })
db.flight_plans.createIndex({ "device_id": 1 })
db.flight_plans.createIndex({ "plan_status": 1 })
db.flight_plans.createIndex({ "start_time": 1 })
// 地理空间索引 - 关键！用于空域冲突检测
db.flight_plans.createIndex({ "flight_area": "2dsphere" })
db.flight_plans.createIndex({ "center": "2dsphere" })''')
    
    add_heading_custom(doc, '3.2.4 飞行激活码集合 (activations)', 3)
    add_paragraph_custom(doc, '存储飞行激活码信息。')
    
    add_code_block(doc, '''{
  "_id": ObjectId("..."),
  "activation_code": "123456",
  "plan_id": ObjectId("..."),
  "device_id": ObjectId("..."),
  "user_id": ObjectId("..."),
  "status": 0,  // 0-未使用 1-已使用 2-已过期 3-已作废
  "valid_start_time": ISODate("2024-04-20T08:00:00Z"),
  "valid_end_time": ISODate("2024-04-20T10:00:00Z"),
  "use_time": null,
  "use_device_sn": null,
  "refresh_count": 0,
  "create_time": ISODate("2024-04-16T10:00:00Z"),
  "update_time": ISODate("2024-04-16T10:00:00Z")
}

# 索引
db.activations.createIndex({ "activation_code": 1 }, { unique: true })
db.activations.createIndex({ "plan_id": 1 }, { unique: true })
db.activations.createIndex({ "user_id": 1 })
db.activations.createIndex({ "status": 1 })
db.activations.createIndex({ "valid_end_time": 1 })''')
    
    add_heading_custom(doc, '3.2.5 禁飞区/限飞区集合 (fly_zones)', 3)
    add_paragraph_custom(doc, '存储禁飞区、限飞区配置，利用地理空间索引实现快速冲突检测。')
    
    add_code_block(doc, '''{
  "_id": ObjectId("..."),
  "zone_name": "机场禁飞区",
  "zone_type": 1,  // 1-禁飞区 2-限飞区 3-警示区
  "zone_shape": 1, // 1-圆形 2-多边形
  
  // 圆形区域
  "center": {
    "type": "Point",
    "coordinates": [116.397, 39.909]
  },
  "radius": 5000,  // 半径(米)
  
  // 或多边形区域
  "polygon": {
    "type": "Polygon",
    "coordinates": [[[...], [...], ...]
  },
  
  "max_height": null,  // 限飞区使用
  "effective_time": "00:00",
  "expire_time": "23:59",
  "is_permanent": true,
  "start_date": null,
  "end_date": null,
  "status": 1,
  "create_time": ISODate("2024-04-16T10:00:00Z"),
  "update_time": ISODate("2024-04-16T10:00:00Z")
}

# 索引
db.fly_zones.createIndex({ "zone_type": 1 })
db.fly_zones.createIndex({ "status": 1 })
// 地理空间索引
db.fly_zones.createIndex({ "center": "2dsphere" })
db.fly_zones.createIndex({ "polygon": "2dsphere" })''')
    
    add_heading_custom(doc, '3.3 地理空间查询示例', 2)
    
    add_paragraph_custom(doc, '3.3.1 检测飞行区域是否与禁飞区冲突', bold=True)
    add_code_block(doc, '''# 检测指定区域是否与任何禁飞区相交
db.fly_zones.find({
  "zone_type": 1,  // 禁飞区
  "status": 1,
  "$or": [
    // 圆形区域检测
    {
      "center": {
        "$geoWithin": {
          "$geometry": {
            "type": "Polygon",
            "coordinates": [[[116.397, 39.909], ...]]  // 飞行区域
          }
        }
      }
    },
    // 多边形区域检测
    {
      "polygon": {
        "$geoIntersects": {
          "$geometry": {
            "type": "Polygon",
            "coordinates": [[[116.397, 39.909], ...]]  // 飞行区域
          }
        }
      }
    }
  ]
})''')
    
    add_paragraph_custom(doc, '3.3.2 查询附近指定范围内的其他飞行计划', bold=True)
    add_code_block(doc, '''# 查询中心点5000米范围内的其他飞行计划
db.flight_plans.find({
  "center": {
    "$nearSphere": {
      "$geometry": {
        "type": "Point",
        "coordinates": [116.402, 39.914]
      },
      "$maxDistance": 5000  // 单位：米
    }
  },
  "plan_status": { "$in": [1, 2, 6] },  // 待审核、已通过、飞行中
  "start_time": { "$lt": ISODate("2024-04-20T10:00:00Z") },
  "end_time": { "$gt": ISODate("2024-04-20T08:00:00Z") }
})''')
    
    add_paragraph_custom(doc, '3.3.3 聚合统计 - 按区域统计飞行计划数量', bold=True)
    add_code_block(doc, '''db.flight_plans.aggregate([
  { "$match": { "plan_status": 2 } },  // 审核通过的计划
  {
    "$group": {
      "_id": {
        "year": { "$year": "$start_time" },
        "month": { "$month": "$start_time" }
      },
      "count": { "$sum": 1 },
      "total_area": { "$sum": "$area_size" }
    }
  },
  { "$sort": { "_id": -1 } }
])''')
    
    doc.add_page_break()
    
    # ========== 第4章 后端设计 ==========
    add_heading_custom(doc, '4. 后端设计（FastAPI + MongoDB）', 1)
    
    add_heading_custom(doc, '4.1 技术栈说明', 2)
    
    stack = [
        ('FastAPI', '高性能异步Web框架，自动生成OpenAPI文档'),
        ('Motor', 'MongoDB官方异步Python驱动'),
        ('Beanie', '基于Motor和Pydantic的异步ODM框架'),
        ('Pydantic', '数据验证和序列化，与FastAPI深度集成'),
        ('PyMongo', 'MongoDB同步驱动，用于复杂聚合操作'),
    ]
    for name, desc in stack:
        add_paragraph_custom(doc, f'• {name}：{desc}', first_line_indent=0.8)
    
    add_heading_custom(doc, '4.2 项目结构', 2)
    add_code_block(doc, '''uav-flight-service/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI应用入口
│   ├── config.py               # 配置管理
│   ├── database.py             # MongoDB连接管理
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── flight_plan.py  # 飞行计划接口
│   │       └── activation.py   # 激活码接口
│   ├── models/                 # Beanie文档模型
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── device.py
│   │   ├── flight_plan.py
│   │   └── activation.py
│   ├── services/               # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── flight_plan_service.py
│   │   └── geo_service.py      # 地理空间服务
│   └── utils/
│       ├── __init__.py
│       └── mongo_helpers.py
├── tests/
├── Dockerfile
└── requirements.txt''')
    
    add_heading_custom(doc, '4.3 数据库连接配置', 2)
    add_code_block(doc, '''# app/database.py
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models import User, Device, FlightPlan, Activation

class MongoDB:
    client: AsyncIOMotorClient = None
    
db = MongoDB()

async def connect_to_mongo():
    """建立MongoDB连接"""
    db.client = AsyncIOMotorClient(
        "mongodb://user:password@host1:27017,host2:27017,host3:27017",
        maxPoolSize=100,
        minPoolSize=10,
        maxIdleTimeMS=45000
    )
    
    # 初始化Beanie ODM
    await init_beanie(
        database=db.client.uav_db,
        document_models=[User, Device, FlightPlan, Activation]
    )

async def close_mongo_connection():
    """关闭MongoDB连接"""
    if db.client:
        db.client.close()''')
    
    add_heading_custom(doc, '4.4 Beanie文档模型示例', 2)
    add_code_block(doc, '''# app/models/flight_plan.py
from datetime import datetime
from typing import Optional, List
from beanie import Document, Indexed
from pydantic import BaseModel, Field

class GeoJSONPoint(BaseModel):
    type: str = "Point"
    coordinates: List[float]  # [longitude, latitude]

class GeoJSONPolygon(BaseModel):
    type: str = "Polygon"
    coordinates: List[List[List[float]]]

class Attachment(BaseModel):
    file_name: str
    file_url: str
    file_type: str
    file_size: int
    upload_time: datetime

class FlightPlan(Document):
    # 使用Indexed创建索引
    plan_no: Indexed(str, unique=True)
    user_id: Indexed(str)
    device_id: Indexed(str)
    plan_status: int = 0  # 0-草稿 1-待审核 ...
    
    flight_purpose: str
    flight_type: int
    start_time: datetime
    end_time: datetime
    max_height: int
    flight_speed: Optional[float] = None
    pilot_count: int = 1
    is_vlos: bool = True
    
    # GeoJSON格式存储飞行区域
    flight_area: GeoJSONPolygon
    center: GeoJSONPoint  # 中心点，用于近场查询
    area_radius: Optional[int] = None
    area_size: Optional[float] = None
    address: Optional[str] = None
    
    # 嵌入式文档
    attachments: List[Attachment] = []
    
    submit_time: Optional[datetime] = None
    audit_time: Optional[datetime] = None
    audit_remark: Optional[str] = None
    
    create_time: datetime = Field(default_factory=datetime.utcnow)
    update_time: datetime = Field(default_factory=datetime.utcnow)
    deleted: bool = False
    
    class Settings:
        name = "flight_plans"  # 集合名
        
    class Config:
        json_schema_extra = {
            "example": {
                "plan_no": "FP202404160001",
                "flight_purpose": "航拍测试",
                "flight_area": {
                    "type": "Polygon",
                    "coordinates": [[[116.397, 39.909], ...]]
                }
            }
        }''')
    
    add_heading_custom(doc, '4.5 地理空间服务', 2)
    add_code_block(doc, '''# app/services/geo_service.py
from app.models import FlightPlan, FlyZone

class GeoService:
    
    @staticmethod
    async def check_zone_conflict(flight_area: dict) -> list:
        """检查飞行区域是否与禁飞区冲突"""
        
        # 查询与飞行区域相交的禁飞区
        conflict_zones = await FlyZone.find({
            "zone_type": 1,  # 禁飞区
            "status": 1,
            "$or": [
                {
                    "center": {
                        "$geoWithin": {
                            "$geometry": flight_area
                        }
                    }
                },
                {
                    "polygon": {
                        "$geoIntersects": {
                            "$geometry": flight_area
                        }
                    }
                }
            ]
        }).to_list()
        
        return conflict_zones
    
    @staticmethod
    async def check_time_conflict(
        user_id: str,
        center: dict,
        start_time: datetime,
        end_time: datetime,
        exclude_plan_id: str = None
    ) -> list:
        """检查时间冲突的飞行计划"""
        
        query = {
            "user_id": user_id,
            "center": {
                "$nearSphere": {
                    "$geometry": center,
                    "$maxDistance": 5000  # 5公里范围内
                }
            },
            "plan_status": {"$in": [1, 2, 6]},  # 待审核、已通过、飞行中
            "start_time": {"$lt": end_time},
            "end_time": {"$gt": start_time}
        }
        
        if exclude_plan_id:
            query["_id"] = {"$ne": exclude_plan_id}
        
        conflict_plans = await FlightPlan.find(query).to_list()
        return conflict_plans''')
    
    add_heading_custom(doc, '4.6 API接口示例', 2)
    add_code_block(doc, '''# app/api/v1/flight_plan.py
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models import FlightPlan, User
from app.services.geo_service import GeoService
from app.dependencies import get_current_user

router = APIRouter(prefix="/flight/plan", tags=["flight"])

@router.post("/create", response_model=FlightPlanResponse)
async def create_flight_plan(
    data: FlightPlanCreate,
    current_user: User = Depends(get_current_user)
):
    """创建飞行计划"""
    
    # 1. 检查空域冲突
    conflict_zones = await GeoService.check_zone_conflict(
        data.flight_area.dict()
    )
    if conflict_zones:
        raise HTTPException(
            status_code=400,
            detail=f"飞行区域与禁飞区冲突: {conflict_zones[0].zone_name}"
        )
    
    # 2. 检查时间冲突
    conflict_plans = await GeoService.check_time_conflict(
        user_id=str(current_user.id),
        center=data.center.dict(),
        start_time=data.start_time,
        end_time=data.end_time
    )
    if conflict_plans:
        raise HTTPException(
            status_code=400,
            detail="该时间段内存在冲突的飞行计划"
        )
    
    # 3. 创建飞行计划文档
    plan = FlightPlan(
        plan_no=generate_plan_no(),
        user_id=str(current_user.id),
        device_id=data.device_id,
        flight_purpose=data.flight_purpose,
        flight_area=data.flight_area,
        center=data.center,
        start_time=data.start_time,
        end_time=data.end_time,
        # ... 其他字段
    )
    
    await plan.insert()
    return plan

@router.get("/list", response_model=List[FlightPlanResponse])
async def list_flight_plans(
    status: int = None,
    page: int = 1,
    size: int = 20,
    current_user: User = Depends(get_current_user)
):
    """查询飞行计划列表"""
    
    query = {"user_id": str(current_user.id), "deleted": False}
    if status is not None:
        query["plan_status"] = status
    
    plans = await FlightPlan.find(query) \\
        .sort(-FlightPlan.create_time) \\
        .skip((page - 1) * size) \\
        .limit(size) \\
        .to_list()
    
    return plans''')
    
    add_heading_custom(doc, '4.7 复杂聚合查询', 2)
    add_code_block(doc, '''# 使用原生聚合管道进行复杂统计
from motor.motor_asyncio import AsyncIOMotorDatabase

async def get_flight_statistics(db: AsyncIOMotorDatabase):
    """获取飞行统计信息"""
    
    pipeline = [
        {"$match": {"deleted": False}},
        {
            "$group": {
                "_id": "$plan_status",
                "count": {"$sum": 1},
                "total_area": {"$sum": "$area_size"},
                "avg_height": {"$avg": "$max_height"}
            }
        },
        {"$sort": {"_id": 1}}
    ]
    
    results = await db.flight_plans.aggregate(pipeline).to_list(length=None)
    return results

async def get_heatmap_data(db: AsyncIOMotorDatabase):
    """获取飞行热力图数据"""
    
    pipeline = [
        {"$match": {"plan_status": 2}},  # 审核通过的计划
        {
            "$group": {
                "_id": {
                    "lng": {"$round": [{"$arrayElemAt": ["$center.coordinates", 0]}, 2]},
                    "lat": {"$round": [{"$arrayElemAt": ["$center.coordinates", 1]}, 2]}
                },
                "count": {"$sum": 1}
            }
        }
    ]
    
    return await db.flight_plans.aggregate(pipeline).to_list(length=None)''')
    
    doc.add_page_break()
    
    # ========== 第5章 MongoDB运维 ==========
    add_heading_custom(doc, '5. MongoDB运维', 1)
    
    add_heading_custom(doc, '5.1 部署架构', 2)
    add_paragraph_custom(doc, '生产环境采用MongoDB副本集（Replica Set）部署，推荐配置：')
    
    deploy = [
        '1个Primary节点（主节点，处理写操作）',
        '2个Secondary节点（从节点，处理读操作，故障时自动切换）',
        '1个Arbiter节点（仲裁节点，不存储数据，仅参与选举）',
    ]
    for item in deploy:
        add_paragraph_custom(doc, f'• {item}', first_line_indent=0.8)
    
    add_heading_custom(doc, '5.2 备份策略', 2)
    add_code_block(doc, '''# 使用mongodump进行备份
mongodump --host rs0/host1:27017,host2:27017,host3:27017 \\
  --username admin \\
  --password xxx \\
  --db uav_db \\
  --out /backup/$(date +%Y%m%d)

# 使用mongorestore恢复
mongorestore --host rs0/host1:27017 \\
  --username admin \\
  --password xxx \\
  --db uav_db \\
  /backup/20240416/uav_db''')
    
    add_heading_custom(doc, '5.3 监控指标', 2)
    metrics = [
        '连接数：db.serverStatus().connections',
        '内存使用：db.serverStatus().mem',
        '操作统计：db.serverStatus().opcounters',
        '慢查询：db.currentOp({"secs_running": {$gt: 1}})',
        '索引命中率：db.serverStatus().indexCounters',
    ]
    for metric in metrics:
        add_paragraph_custom(doc, f'• {metric}', first_line_indent=0.8)
    
    add_heading_custom(doc, '5.4 性能优化建议', 2)
    
    optimization = [
        ('索引优化', '为常用查询字段创建索引，使用explain()分析查询性能'),
        ('地理空间索引', '飞行区域和禁飞区必须创建2dsphere索引'),
        ('分页优化', '大数据量分页使用skip+limit，或基于_id的范围查询'),
        ('嵌入式文档', '附件等一对少关系使用嵌入式文档，减少查询次数'),
        ('读写分离', '读操作优先从Secondary节点读取，分担Primary压力'),
        ('连接池', '合理配置Motor连接池大小（maxPoolSize: 100）'),
    ]
    for title, content in optimization:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    # 保存文档
    output_path = 'f:\\lingma\\test\\无人机飞行申请系统详细设计说明书_MongoDB版.docx'
    doc.save(output_path)
    print(f"MongoDB版设计文档已生成: {output_path}")
    return doc


if __name__ == '__main__':
    create_mongodb_document()
