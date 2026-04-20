#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成完整的无人机飞行申请系统设计文档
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


def create_full_document():
    """创建完整设计文档"""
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
    run = subtitle.add_run('详细设计说明书')
    set_run_font(run, '黑体', 22, True)
    
    for _ in range(8):
        doc.add_paragraph()
    
    # 版本信息表格
    table = doc.add_table(rows=6, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    info_data = [
        ('文档版本', 'V1.0'),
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
        '   1.1 编写目的',
        '   1.2 项目背景',
        '   1.3 术语定义',
        '   1.4 参考资料',
        '2. 总体设计',
        '   2.1 系统概述',
        '   2.2 设计原则',
        '   2.3 技术架构',
        '   2.4 部署架构',
        '3. 系统功能设计',
        '   3.1 功能架构',
        '   3.2 功能模块详细设计',
        '   3.3 业务流程设计',
        '4. 数据库设计',
        '   4.1 数据库选型',
        '   4.2 逻辑结构设计',
        '   4.3 物理结构设计',
        '   4.4 数据字典',
        '5. 接口设计',
        '   5.1 接口设计原则',
        '   5.2 用户端接口（H5/Web）',
        '   5.3 设备端接口',
        '   5.4 后台管理接口',
        '   5.5 UOM系统对接接口',
        '6. 前端设计',
        '   6.1 技术选型',
        '   6.2 页面结构设计',
        '   6.3 响应式设计方案',
        '   6.4 组件设计',
        '7. 后端设计',
        '   7.1 FastAPI框架设计',
        '   7.2 服务架构',
        '   7.3 业务逻辑层设计',
        '   7.4 数据访问层设计',
        '8. 安全设计',
        '   8.1 身份认证与授权',
        '   8.2 数据安全',
        '   8.3 传输安全',
        '   8.4 安全防护',
        '9. 非功能性设计',
        '   9.1 性能设计',
        '   9.2 可用性设计',
        '   9.3 扩展性设计',
        '   9.4 监控与运维',
        '10. 附录',
        '    10.1 错误码定义',
        '    10.2 枚举值定义',
        '    10.3 接口清单',
    ]
    
    for item in toc_items:
        para = doc.add_paragraph(item)
        set_run_font(para.runs[0] if para.runs else para.add_run(item), '宋体', 10.5)
    
    doc.add_page_break()
    
    # ========== 第1章 引言 ==========
    add_heading_custom(doc, '1. 引言', 1)
    
    add_heading_custom(doc, '1.1 编写目的', 2)
    add_paragraph_custom(doc, '本文档是无人机飞行申请系统的详细设计说明书，旨在为系统开发团队提供全面的技术指导和设计依据。本文档详细描述了系统的总体架构、功能模块、数据库设计、接口设计、前后端技术方案以及安全设计等内容，作为开发、测试、部署和运维的技术基准。')
    add_paragraph_custom(doc, '本文档的预期读者包括：系统架构师、后端开发工程师、前端开发工程师、测试工程师、运维工程师以及项目管理人员。')
    
    add_heading_custom(doc, '1.2 项目背景', 2)
    add_paragraph_custom(doc, '根据《无人驾驶航空器飞行管理暂行条例》（国务院令第761号）及相关法规要求，自2024年1月1日起，无人机飞行活动需向国家无人驾驶航空器一体化综合监管服务平台（UOM系统）申请飞行许可。')
    add_paragraph_custom(doc, '为满足企业用户便捷的飞行计划申请需求，降低合规门槛，提高飞行申请效率，本公司决定开发一套无人机飞行申请管理系统。该系统将实现从用户注册、实名认证、无人机管理、飞行计划申请、激活码生成到UOM系统对接的全流程数字化管理。')
    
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
        ('SN码', 'Serial Number', '产品序列号，用于唯一标识设备'),
        ('激活码', 'Activation Code', '6位数字验证码，用于设备端激活飞行许可'),
        ('VLOS', 'Visual Line of Sight', '视距内飞行'),
        ('BVLOS', 'Beyond Visual Line of Sight', '超视距飞行'),
        ('GeoJSON', 'Geographic JSON', '地理数据交换格式'),
        ('JWT', 'JSON Web Token', '基于JSON的开放标准令牌'),
        ('RBAC', 'Role-Based Access Control', '基于角色的访问控制'),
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
    
    add_heading_custom(doc, '1.4 参考资料', 2)
    refs = [
        '[1] 《无人驾驶航空器飞行管理暂行条例》（国务院令第761号）',
        '[2] 《民用无人驾驶航空器实名制登记管理规定》（AP-45-AA-2017-01）',
        '[3] GB/T 38152-2019《无人驾驶航空器系统术语》',
        '[4] UOM系统接口对接文档（国家民航局）',
        '[5] FastAPI官方文档（https://fastapi.tiangolo.com/）',
        '[6] Vue3官方文档（https://vuejs.org/）',
    ]
    for ref in refs:
        add_paragraph_custom(doc, ref, first_line_indent=0)
    
    doc.add_page_break()
    
    # ========== 第2章 总体设计 ==========
    add_heading_custom(doc, '2. 总体设计', 1)
    
    add_heading_custom(doc, '2.1 系统概述', 2)
    add_paragraph_custom(doc, '无人机飞行申请系统是一套面向企业用户的SaaS平台，提供完整的无人机飞行计划申请与管理服务。系统包含三个主要终端：H5/Web用户端、遥控器设备端、Web后台管理端。')
    add_paragraph_custom(doc, '系统核心功能包括：用户注册与实名认证、无人机信息管理、飞行计划申请与审批、6位数字激活码生成、设备端激活验证、与国家UOM系统数据对接等。')
    
    add_heading_custom(doc, '2.2 设计原则', 2)
    principles = [
        ('安全性原则', '系统涉及空域管理，必须确保数据安全、传输安全、访问控制安全。采用HTTPS全站加密、敏感数据加密存储、JWT认证、接口防重放攻击等安全措施。'),
        ('高可用原则', '系统采用微服务架构，支持水平扩展。关键服务多实例部署，数据库主从架构，确保系统99.9%以上可用性。'),
        ('易用性原则', '用户端采用响应式设计，同时适配移动端H5和PC浏览器。界面简洁直观，操作流程优化，降低用户使用门槛。'),
        ('合规性原则', '严格遵循国家无人机管理法规，飞行计划数据实时同步至UOM系统，确保飞行活动合法合规。'),
        ('可扩展原则', '系统采用模块化设计，各服务间松耦合，便于后续功能扩展和第三方系统对接。'),
    ]
    for title, content in principles:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '2.3 技术架构', 2)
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
        ('移动端适配', 'Viewport + Flexible', '自适应布局方案'),
        ('后端框架', 'FastAPI', 'Python 3.11+，异步高性能'),
        ('数据库', 'PostgreSQL 15', '主从复制，读写分离'),
        ('缓存', 'Redis 7.x', '集群模式，持久化'),
        ('消息队列', 'RabbitMQ', '异步任务，削峰填谷'),
        ('对象存储', 'MinIO', '兼容S3协议'),
        ('搜索引擎', 'Elasticsearch 8.x', '日志检索，数据分析'),
        ('网关', 'Traefik / Nginx', '反向代理，负载均衡'),
        ('容器化', 'Docker + Docker Compose', '服务编排，快速部署'),
        ('监控', 'Prometheus + Grafana', '指标采集，可视化监控'),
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
    
    add_heading_custom(doc, '2.4 部署架构', 2)
    add_paragraph_custom(doc, '系统采用容器化部署方案，服务间通过Docker Compose进行编排。生产环境建议采用Kubernetes进行容器编排，支持自动扩缩容和服务自愈。')
    
    deploy_table = doc.add_table(rows=1, cols=4)
    deploy_table.style = 'Table Grid'
    
    headers = ['服务名称', '实例数', '资源配置', '说明']
    for i, header in enumerate(headers):
        cell = deploy_table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 10.5, True)
    
    deploy_data = [
        ('uav-gateway', '2', '2C4G', 'API网关，负载均衡'),
        ('uav-user-service', '2', '2C4G', '用户服务'),
        ('uav-device-service', '2', '2C4G', '设备服务'),
        ('uav-flight-service', '2', '2C4G', '飞行计划服务'),
        ('uav-activate-service', '2', '2C4G', '激活码服务'),
        ('uav-uom-service', '2', '2C4G', 'UOM对接服务'),
        ('uav-notify-service', '2', '2C4G', '通知服务'),
        ('uav-file-service', '2', '2C4G', '文件服务'),
        ('uav-admin-service', '2', '2C4G', '后台管理服务'),
        ('PostgreSQL', '2', '4C8G', '主从架构'),
        ('Redis', '2', '2C4G', '主从+哨兵'),
        ('RabbitMQ', '2', '2C4G', '镜像队列'),
    ]
    
    for name, count, resource, desc in deploy_data:
        row = deploy_table.add_row()
        row.cells[0].text = name
        row.cells[1].text = count
        row.cells[2].text = resource
        row.cells[3].text = desc
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 10.5)
    
    doc.add_page_break()
    
    # ========== 第3章 系统功能设计 ==========
    add_heading_custom(doc, '3. 系统功能设计', 1)
    
    add_heading_custom(doc, '3.1 功能架构', 2)
    add_paragraph_custom(doc, '系统功能采用分层架构设计，分为接入层、应用层、服务层、数据层四个层次。')
    
    add_heading_custom(doc, '3.1.1 用户端功能（H5/Web）', 3)
    user_features = [
        '账户管理：手机号注册/登录、验证码登录、密码管理、个人信息维护',
        '实名认证：身份证信息提交、人脸识别、认证状态查询',
        '无人机管理：添加/编辑/删除无人机、实名登记号绑定、设备状态管理',
        '飞行计划：创建计划、区域选择、时间设置、冲突检测、提交申请',
        '计划管理：计划列表、详情查看、状态跟踪、修改/取消计划',
        '飞行激活：激活码获取、有效期查看、刷新激活码',
        '消息中心：系统通知、申请状态变更提醒',
    ]
    for feature in user_features:
        add_paragraph_custom(doc, f'• {feature}', first_line_indent=0.8)
    
    add_heading_custom(doc, '3.1.2 设备端功能', 3)
    device_features = [
        '设备认证：遥控器设备注册与认证',
        '激活码验证：6位数字码有效性校验',
        '飞行激活：提交激活请求、获取飞行许可',
        '心跳上报：飞行过程中位置与状态上报',
        '飞行结束：飞行完成数据上报',
    ]
    for feature in device_features:
        add_paragraph_custom(doc, f'• {feature}', first_line_indent=0.8)
    
    add_heading_custom(doc, '3.1.3 后台管理功能', 3)
    admin_features = [
        '用户管理：用户列表、详情查看、状态管理、实名认证审核',
        '设备管理：设备列表、详情查看、状态管理',
        '飞行计划管理：计划列表、详情查看、人工审核、审批历史',
        '空域管理：禁飞区/限飞区配置、区域冲突检测',
        '系统配置：参数配置、短信模板、审批规则',
        '数据统计：用户统计、设备统计、飞行统计、数据报表',
    ]
    for feature in admin_features:
        add_paragraph_custom(doc, f'• {feature}', first_line_indent=0.8)
    
    add_heading_custom(doc, '3.2 功能模块详细设计', 2)
    
    add_heading_custom(doc, '3.2.1 用户认证模块', 3)
    add_paragraph_custom(doc, '用户认证模块负责用户身份验证与授权，包括注册、登录、密码管理、Token管理等功能。')
    
    auth_design = [
        ('手机号注册流程', '用户输入手机号 → 发送短信验证码 → 输入验证码 → 设置密码 → 注册成功 → 自动登录'),
        ('验证码登录流程', '用户输入手机号 → 发送短信验证码 → 输入验证码 → 验证通过 → 生成Token → 登录成功'),
        ('密码登录流程', '用户输入手机号+密码 → 密码校验 → 生成Token → 登录成功'),
        ('Token刷新机制', 'Access Token有效期2小时，Refresh Token有效期7天。Token即将过期时，客户端使用Refresh Token换取新的Access Token。'),
        ('密码安全策略', '密码采用BCrypt算法加密存储，支持密码强度校验（8位以上，包含大小写字母、数字、特殊字符）。'),
    ]
    for title, content in auth_design:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '3.2.2 实名认证模块', 3)
    add_paragraph_custom(doc, '实名认证模块实现用户真实身份核验，是提交飞行计划的前置条件。')
    
    realname_design = [
        ('认证流程', '用户提交身份证正反面照片 → 系统自动OCR识别 → 用户确认信息 → 发起人脸识别 → 第三方人脸比对 → 认证结果通知'),
        ('认证状态', '未认证(0)、认证中(1)、已通过(2)、已拒绝(3)四种状态。认证拒绝后可重新提交。'),
        ('数据安全', '身份证号采用AES-256-GCM加密存储，数据库中同时存储哈希值用于查重。身份证照片上传后存储于对象存储，访问需签名URL。'),
    ]
    for title, content in realname_design:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '3.2.3 无人机管理模块', 3)
    add_paragraph_custom(doc, '无人机管理模块实现用户无人机设备的登记与管理。')
    
    device_design = [
        ('设备注册', '用户输入SN码、选择型号、填写重量等信息 → 系统校验SN码唯一性 → 绑定实名登记号 → 注册成功'),
        ('设备分类', '按重量分为微型(<250g)、轻型(250g-4kg)、小型(4kg-15kg)、中型(15kg-116kg)、大型(>116kg)五类。'),
        ('实名登记', '系统对接UOM系统，支持用户填写实名登记号，系统自动校验登记信息有效性。'),
        ('设备状态', '正常(1)、禁用(0)、报废(2)三种状态。报废设备不可用于飞行计划申请。'),
    ]
    for title, content in device_design:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '3.2.4 飞行计划模块', 3)
    add_paragraph_custom(doc, '飞行计划模块是系统核心功能，实现飞行计划的创建、提交、审批、激活全流程管理。')
    
    flight_design = [
        ('计划创建', '选择无人机 → 设置飞行目的和类型 → 地图选择飞行区域 → 设置飞行时间 → 设置高度和速度 → 保存草稿'),
        ('空域检测', '系统根据飞行区域坐标，自动检测是否与禁飞区、限飞区冲突。冲突时提示用户调整区域。'),
        ('冲突检测', '检测同一用户在同一时间段是否有其他飞行计划，避免时间冲突。'),
        ('计划提交', '草稿状态计划可提交审核。提交时生成唯一计划编号，状态变更为"待审核"。'),
        ('审批流程', '系统根据预设规则自动审批（简单场景），或转人工审核（复杂场景）。审批结果实时通知用户。'),
        ('计划取消', '待审核、已通过状态的计划可被取消。已取消计划不可恢复。取消时同步通知UOM系统。'),
    ]
    for title, content in flight_design:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '3.2.5 飞行激活模块', 3)
    add_paragraph_custom(doc, '飞行激活模块实现6位数字激活码的生成、验证与使用。')
    
    activate_design = [
        ('激活码生成', '审核通过的计划可生成激活码。激活码为6位随机数字，有效期默认与飞行计划时间一致，最长不超过24小时。'),
        ('激活码刷新', '支持刷新激活码，每计划最多刷新3次。刷新后旧码立即失效。'),
        ('激活码验证', '设备端输入激活码后，系统校验码的有效性、时效性、使用次数。验证通过返回飞行许可信息。'),
        ('激活记录', '记录每次激活的时间、设备信息、GPS位置，用于飞行追溯。'),
        ('UOM同步', '激活成功后，系统自动将激活信息同步至UOM系统，完成飞行备案。'),
    ]
    for title, content in activate_design:
        p = add_paragraph_custom(doc, f'{title}：', bold=True)
        p.paragraph_format.first_line_indent = Cm(0.5)
        add_paragraph_custom(doc, content)
    
    add_heading_custom(doc, '3.3 业务流程设计', 2)
    
    add_heading_custom(doc, '3.3.1 用户注册与实名认证流程', 3)
    add_paragraph_custom(doc, '''
1. 用户访问H5/Web端，点击注册
2. 输入手机号，点击获取验证码
3. 系统发送短信验证码（60秒间隔限制，日限10条）
4. 用户输入验证码，设置登录密码
5. 注册成功，自动登录，跳转实名认证页面
6. 用户上传身份证正反面照片
7. 系统自动OCR识别身份证信息
8. 用户确认信息无误，发起人脸识别
9. 系统调用第三方人脸识别服务进行活体检测
10. 人脸比对通过，实名认证状态变更为"已通过"
11. 用户可开始使用系统功能
    '''.strip())
    
    add_heading_custom(doc, '3.3.2 飞行计划申请流程', 3)
    add_paragraph_custom(doc, '''
1. 用户登录系统，进入飞行计划页面
2. 选择已添加的无人机
3. 填写飞行目的、选择飞行类型
4. 在地图上绘制飞行区域（支持圆形、多边形）
5. 设置飞行开始时间和结束时间
6. 设置最大飞行高度、飞行速度
7. 系统执行空域冲突检测
8. 如有冲突，提示用户调整；如无冲突，保存为草稿
9. 用户确认信息无误，提交审核
10. 系统生成计划编号，状态变更为"待审核"
11. 系统根据规则自动审批或转人工审核
12. 审批结果通过短信/推送通知用户
    '''.strip())
    
    add_heading_custom(doc, '3.3.3 飞行激活流程', 3)
    add_paragraph_custom(doc, '''
1. 用户查看审核通过的飞行计划
2. 点击"获取激活码"，系统生成6位数字码
3. 用户在遥控器设备端输入激活码
4. 设备端调用验证接口，校验激活码有效性
5. 验证通过，设备端显示飞行许可信息
6. 用户点击"开始飞行"，设备端提交激活请求
7. 系统记录激活时间、设备信息、GPS位置
8. 系统向UOM系统上报飞行开始信息
9. 飞行过程中，设备端定时上报心跳（位置、高度、速度）
10. 飞行结束，设备端上报飞行结束信息
11. 系统更新飞行计划状态为"已完成"
    '''.strip())
    
    doc.add_page_break()
    
    # ========== 第4章 数据库设计 ==========
    add_heading_custom(doc, '4. 数据库设计', 1)
    
    add_heading_custom(doc, '4.1 数据库选型', 2)
    add_paragraph_custom(doc, '系统采用PostgreSQL 15作为主数据库，选择理由如下：')
    reasons = [
        '支持JSON/JSONB数据类型，便于存储飞行区域等复杂地理数据',
        '强大的空间数据扩展PostGIS，支持地理坐标计算和空域冲突检测',
        '完善的事务支持和并发控制，保证数据一致性',
        '主从复制机制成熟，支持读写分离和高可用部署',
        '开源免费，社区活跃，文档完善',
    ]
    for reason in reasons:
        add_paragraph_custom(doc, f'• {reason}', first_line_indent=0.8)
    
    add_heading_custom(doc, '4.2 逻辑结构设计', 2)
    add_paragraph_custom(doc, '数据库逻辑结构分为以下模块：')
    
    modules = [
        ('用户模块', 'sys_user, user_realname, enterprise_info, sys_admin, sys_role'),
        ('设备模块', 'uav_device, uav_registration'),
        ('飞行计划模块', 'flight_plan, flight_plan_attachment, flight_plan_audit_log'),
        ('激活模块', 'flight_activation, flight_activation_record'),
        ('UOM对接模块', 'uom_api_log, uom_flight_apply'),
        ('系统配置模块', 'fly_zone_config, sys_config, sms_verify_code'),
    ]
    for title, tables in modules:
        add_paragraph_custom(doc, f'{title}：{tables}', bold=True)
    
    add_heading_custom(doc, '4.3 物理结构设计', 2)
    
    add_heading_custom(doc, '4.3.1 用户基础信息表 (sys_user)', 3)
    add_paragraph_custom(doc, '存储用户基础信息，包括手机号、密码、状态等。')
    
    code_sql = '''CREATE TABLE sys_user (
    id BIGSERIAL PRIMARY KEY,
    user_no VARCHAR(32) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL UNIQUE,
    password VARCHAR(128),
    nickname VARCHAR(50),
    avatar VARCHAR(255),
    user_type SMALLINT NOT NULL DEFAULT 1,
    status SMALLINT NOT NULL DEFAULT 1,
    register_source SMALLINT DEFAULT 1,
    last_login_time TIMESTAMP,
    last_login_ip VARCHAR(50),
    create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted SMALLINT NOT NULL DEFAULT 0
);'''
    add_code_block(doc, code_sql)
    
    add_heading_custom(doc, '4.3.2 无人机信息表 (uav_device)', 3)
    add_paragraph_custom(doc, '存储用户无人机设备信息。')
    
    code_sql = '''CREATE TABLE uav_device (
    id BIGSERIAL PRIMARY KEY,
    device_no VARCHAR(32) NOT NULL UNIQUE,
    user_id BIGINT NOT NULL REFERENCES sys_user(id),
    sn_code VARCHAR(64) NOT NULL UNIQUE,
    product_model VARCHAR(50) NOT NULL,
    product_name VARCHAR(100),
    manufacturer VARCHAR(50),
    weight DECIMAL(10,2),
    uav_type SMALLINT NOT NULL,
    uav_category SMALLINT NOT NULL,
    max_flight_height INTEGER DEFAULT 120,
    max_flight_speed DECIMAL(10,2),
    registration_no VARCHAR(50),
    registration_status SMALLINT DEFAULT 0,
    purchase_date DATE,
    status SMALLINT NOT NULL DEFAULT 1,
    remark VARCHAR(500),
    create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted SMALLINT NOT NULL DEFAULT 0
);'''
    add_code_block(doc, code_sql)
    
    add_heading_custom(doc, '4.3.3 飞行计划主表 (flight_plan)', 3)
    add_paragraph_custom(doc, '存储飞行计划核心信息。')
    
    code_sql = '''CREATE TABLE flight_plan (
    id BIGSERIAL PRIMARY KEY,
    plan_no VARCHAR(32) NOT NULL UNIQUE,
    user_id BIGINT NOT NULL REFERENCES sys_user(id),
    device_id BIGINT NOT NULL REFERENCES uav_device(id),
    plan_status SMALLINT NOT NULL DEFAULT 0,
    uom_apply_no VARCHAR(64),
    uom_status SMALLINT,
    flight_purpose VARCHAR(255) NOT NULL,
    flight_type SMALLINT NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP NOT NULL,
    max_height INTEGER NOT NULL,
    flight_speed DECIMAL(10,2),
    pilot_count INTEGER DEFAULT 1,
    is_vlos SMALLINT DEFAULT 1,
    flight_area JSONB NOT NULL,
    center_lng DECIMAL(12,8) NOT NULL,
    center_lat DECIMAL(12,8) NOT NULL,
    area_radius INTEGER,
    area_size DECIMAL(10,2),
    address VARCHAR(255),
    submit_time TIMESTAMP,
    audit_time TIMESTAMP,
    auditor_id BIGINT,
    audit_remark VARCHAR(500),
    cancel_time TIMESTAMP,
    cancel_reason VARCHAR(255),
    remark VARCHAR(500),
    create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted SMALLINT NOT NULL DEFAULT 0
);'''
    add_code_block(doc, code_sql)
    
    add_heading_custom(doc, '4.3.4 飞行激活码表 (flight_activation)', 3)
    add_paragraph_custom(doc, '存储飞行激活码信息。')
    
    code_sql = '''CREATE TABLE flight_activation (
    id BIGSERIAL PRIMARY KEY,
    activation_code VARCHAR(6) NOT NULL UNIQUE,
    plan_id BIGINT NOT NULL UNIQUE REFERENCES flight_plan(id),
    device_id BIGINT NOT NULL REFERENCES uav_device(id),
    user_id BIGINT NOT NULL REFERENCES sys_user(id),
    status SMALLINT NOT NULL DEFAULT 0,
    valid_start_time TIMESTAMP NOT NULL,
    valid_end_time TIMESTAMP NOT NULL,
    use_time TIMESTAMP,
    use_device_sn VARCHAR(64),
    refresh_count INTEGER DEFAULT 0,
    create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);'''
    add_code_block(doc, code_sql)
    
    add_heading_custom(doc, '4.4 数据字典', 2)
    
    add_heading_custom(doc, '4.4.1 用户类型枚举', 3)
    add_paragraph_custom(doc, '• 1 - 个人用户')
    add_paragraph_custom(doc, '• 2 - 企业用户')
    
    add_heading_custom(doc, '4.4.2 无人机类型枚举', 3)
    add_paragraph_custom(doc, '• 1 - 微型 (<250g)')
    add_paragraph_custom(doc, '• 2 - 轻型 (250g-4kg)')
    add_paragraph_custom(doc, '• 3 - 小型 (4kg-15kg)')
    add_paragraph_custom(doc, '• 4 - 中型 (15kg-116kg)')
    add_paragraph_custom(doc, '• 5 - 大型 (>116kg)')
    
    add_heading_custom(doc, '4.4.3 飞行计划状态枚举', 3)
    add_paragraph_custom(doc, '• 0 - 草稿')
    add_paragraph_custom(doc, '• 1 - 待审核')
    add_paragraph_custom(doc, '• 2 - 审核通过')
    add_paragraph_custom(doc, '• 3 - 审核拒绝')
    add_paragraph_custom(doc, '• 4 - 已取消')
    add_paragraph_custom(doc, '• 5 - 已过期')
    add_paragraph_custom(doc, '• 6 - 飞行中')
    add_paragraph_custom(doc, '• 7 - 已完成')
    
    doc.add_page_break()
    
    # ========== 第5章 接口设计 ==========
    add_heading_custom(doc, '5. 接口设计', 1)
    
    add_heading_custom(doc, '5.1 接口设计原则', 2)
    principles = [
        'RESTful设计风格，使用HTTP动词表示操作（GET/POST/PUT/DELETE）',
        '统一响应格式，包含code、message、data、timestamp、requestId字段',
        '版本控制，URL中包含版本号（/api/v1/）',
        '接口鉴权，使用JWT Token进行身份验证',
        '接口限流，防止恶意请求和系统过载',
    ]
    for p in principles:
        add_paragraph_custom(doc, f'• {p}', first_line_indent=0.8)
    
    add_heading_custom(doc, '5.2 用户端接口（H5/Web）', 2)
    
    add_heading_custom(doc, '5.2.1 认证相关接口', 3)
    
    add_paragraph_custom(doc, '1. 发送短信验证码', bold=True)
    add_code_block(doc, '''POST /api/v1/auth/sms/send
Content-Type: application/json

Request:
{
  "phone": "13800138000",
  "bizType": "REGISTER"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "expireSeconds": 300
  }
}''')
    
    add_paragraph_custom(doc, '2. 手机号注册', bold=True)
    add_code_block(doc, '''POST /api/v1/auth/register
Content-Type: application/json

Request:
{
  "phone": "13800138000",
  "verifyCode": "123456",
  "password": "encrypted_password"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "userId": 10001,
    "userNo": "U202404160001",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}''')
    
    add_paragraph_custom(doc, '3. 手机号登录', bold=True)
    add_code_block(doc, '''POST /api/v1/auth/login
Content-Type: application/json

Request:
{
  "phone": "13800138000",
  "verifyCode": "123456"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "userId": 10001,
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}''')
    
    add_heading_custom(doc, '5.2.2 飞行计划接口', 3)
    
    add_paragraph_custom(doc, '1. 创建飞行计划', bold=True)
    add_code_block(doc, '''POST /api/v1/flight/plan/create
Authorization: Bearer {token}
Content-Type: application/json

Request:
{
  "deviceId": 1001,
  "flightPurpose": "航拍测试",
  "flightType": 1,
  "startTime": "2024-04-20T08:00:00Z",
  "endTime": "2024-04-20T10:00:00Z",
  "maxHeight": 120,
  "flightArea": {
    "type": "Polygon",
    "coordinates": [[[116.397, 39.909], [116.397, 39.919], 
                     [116.407, 39.919], [116.407, 39.909], 
                     [116.397, 39.909]]]
  },
  "centerLng": 116.402,
  "centerLat": 39.914
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "planId": 5001,
    "planNo": "FP202404160001",
    "planStatus": 0
  }
}''')
    
    add_paragraph_custom(doc, '2. 提交飞行计划', bold=True)
    add_code_block(doc, '''POST /api/v1/flight/plan/submit/{planId}
Authorization: Bearer {token}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "planId": 5001,
    "planStatus": 1,
    "submitTime": "2024-04-16T14:00:00Z"
  }
}''')
    
    add_paragraph_custom(doc, '3. 取消飞行计划', bold=True)
    add_code_block(doc, '''POST /api/v1/flight/plan/cancel/{planId}
Authorization: Bearer {token}
Content-Type: application/json

Request:
{
  "cancelReason": "天气原因"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "planId": 5001,
    "planStatus": 4,
    "cancelTime": "2024-04-18T10:00:00Z"
  }
}''')
    
    add_paragraph_custom(doc, '4. 获取激活码', bold=True)
    add_code_block(doc, '''POST /api/v1/flight/activation/code/{planId}
Authorization: Bearer {token}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "activationCode": "123456",
    "validStartTime": "2024-04-20T08:00:00Z",
    "validEndTime": "2024-04-20T10:00:00Z",
    "remainingSeconds": 7200
  }
}''')
    
    add_heading_custom(doc, '5.3 设备端接口', 2)
    
    add_paragraph_custom(doc, '1. 设备认证', bold=True)
    add_code_block(doc, '''POST /api/v1/device/auth
Content-Type: application/json

Request:
{
  "deviceSn": "RC123456789",
  "deviceType": "remote_controller",
  "firmwareVersion": "1.0.0"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "deviceToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 86400
  }
}''')
    
    add_paragraph_custom(doc, '2. 验证激活码', bold=True)
    add_code_block(doc, '''POST /api/v1/device/activation/verify
Authorization: Bearer {deviceToken}
Content-Type: application/json

Request:
{
  "activationCode": "123456",
  "deviceSn": "UAV123456789"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "valid": true,
    "planInfo": {
      "planNo": "FP202404160001",
      "startTime": "2024-04-20T08:00:00Z",
      "endTime": "2024-04-20T10:00:00Z",
      "maxHeight": 120
    }
  }
}''')
    
    add_paragraph_custom(doc, '3. 提交飞行激活', bold=True)
    add_code_block(doc, '''POST /api/v1/device/activation/submit
Authorization: Bearer {deviceToken}
Content-Type: application/json

Request:
{
  "activationCode": "123456",
  "deviceSn": "UAV123456789",
  "gpsLng": 116.402428,
  "gpsLat": 39.91423
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "activationId": 1001,
    "status": 1,
    "permitInfo": {
      "permitNo": "PERMIT202404200001",
      "validStartTime": "2024-04-20T08:00:00Z",
      "validEndTime": "2024-04-20T10:00:00Z"
    }
  }
}''')
    
    add_heading_custom(doc, '5.4 后台管理接口', 2)
    
    add_paragraph_custom(doc, '1. 用户列表查询', bold=True)
    add_code_block(doc, '''GET /api/v1/admin/user/list?page=1&size=20&phone=
Authorization: Bearer {adminToken}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "total": 100,
    "list": [
      {
        "userId": 10001,
        "phone": "138****8000",
        "realNameStatus": 2,
        "status": 1,
        "createTime": "2024-04-16T10:00:00Z"
      }
    ]
  }
}''')
    
    add_paragraph_custom(doc, '2. 实名认证审核', bold=True)
    add_code_block(doc, '''POST /api/v1/admin/user/realname/audit
Authorization: Bearer {adminToken}
Content-Type: application/json

Request:
{
  "userId": 10001,
  "auditResult": 2,
  "rejectReason": ""
}

Response:
{
  "code": 200,
  "message": "success"
}''')
    
    add_heading_custom(doc, '5.5 UOM系统对接接口', 2)
    add_paragraph_custom(doc, 'UOM对接采用异步消息队列方式，确保数据可靠传输。')
    
    add_code_block(doc, '''# UOM飞行计划上报消息格式
{
  "messageType": "FLIGHT_APPLY",
  "requestId": "uuid",
  "timestamp": 1713240000000,
  "data": {
    "applyNo": "FP202404160001",
    "uavSn": "SN123456789",
    "pilotName": "张三",
    "pilotIdCard": "110101199001011234",
    "flightPurpose": "航拍测试",
    "startTime": "2024-04-20T08:00:00Z",
    "endTime": "2024-04-20T10:00:00Z",
    "maxHeight": 120,
    "flightArea": {
      "type": "Polygon",
      "coordinates": [...]
    }
  }
}''')
    
    doc.add_page_break()
    
    # ========== 第6章 前端设计 ==========
    add_heading_custom(doc, '6. 前端设计', 1)
    
    add_heading_custom(doc, '6.1 技术选型', 2)
    add_paragraph_custom(doc, '前端采用Vue3 + TypeScript技术栈，具体选型如下：')
    
    frontend_tech = [
        ('Vue 3.4', '使用Composition API，更好的逻辑复用和类型推断'),
        ('TypeScript 5.x', '静态类型检查，提高代码质量和可维护性'),
        ('Vite 5.x', '下一代前端构建工具，极速冷启动和热更新'),
        ('Vue Router 4', '官方路由管理器，支持路由守卫和懒加载'),
        ('Pinia', 'Vue官方推荐的状态管理库，TypeScript友好'),
        ('Axios', 'HTTP客户端，支持请求拦截和响应处理'),
        ('Vant 4', '移动端UI组件库，轻量可靠'),
        ('Element Plus', 'PC端UI组件库，功能丰富'),
        ('VueUse', 'Vue组合式函数库，提供常用工具函数'),
        ('Leaflet', '开源地图库，支持飞行区域绘制'),
    ]
    for tech, desc in frontend_tech:
        add_paragraph_custom(doc, f'• {tech}：{desc}', first_line_indent=0.8)
    
    add_heading_custom(doc, '6.2 页面结构设计', 2)
    
    add_paragraph_custom(doc, 'H5用户端页面结构：', bold=True)
    pages_h5 = [
        '/login - 登录页',
        '/register - 注册页',
        '/home - 首页',
        '/user/profile - 个人中心',
        '/user/realname - 实名认证',
        '/device/list - 无人机列表',
        '/device/add - 添加无人机',
        '/flight/plan/create - 创建飞行计划',
        '/flight/plan/list - 飞行计划列表',
        '/flight/plan/detail/:id - 计划详情',
        '/flight/activation/:id - 获取激活码',
        '/message - 消息中心',
    ]
    for page in pages_h5:
        add_paragraph_custom(doc, f'  {page}', first_line_indent=0.8)
    
    add_paragraph_custom(doc, 'Web管理端页面结构：', bold=True)
    pages_admin = [
        '/admin/login - 管理员登录',
        '/admin/dashboard - 数据概览',
        '/admin/user/list - 用户管理',
        '/admin/device/list - 设备管理',
        '/admin/flight/list - 飞行计划管理',
        '/admin/zone/list - 空域管理',
        '/admin/config - 系统配置',
    ]
    for page in pages_admin:
        add_paragraph_custom(doc, f'  {page}', first_line_indent=0.8)
    
    add_heading_custom(doc, '6.3 响应式设计方案', 2)
    add_paragraph_custom(doc, '系统采用一套代码同时适配移动端H5和PC浏览器，响应式方案如下：')
    
    responsive = [
        ('断点设计', 'Mobile: < 768px, Tablet: 768px-1024px, Desktop: > 1024px'),
        ('布局适配', '移动端使用底部Tab导航，PC端使用侧边栏导航'),
        ('组件适配', '移动端使用Vant组件，PC端使用Element Plus组件'),
        ('字体适配', '使用rem单位，基于viewport宽度动态计算根字体大小'),
        ('图片适配', '使用srcset和sizes属性，根据设备像素比加载不同分辨率图片'),
    ]
    for title, content in responsive:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    add_heading_custom(doc, '6.4 组件设计', 2)
    
    add_paragraph_custom(doc, '公共组件列表：', bold=True)
    components = [
        ('BaseMap', '地图基础组件，支持区域绘制和禁飞区显示'),
        ('FlightAreaPicker', '飞行区域选择器，支持圆形和多边形绘制'),
        ('DateTimePicker', '日期时间选择器，限制可选择的飞行时间'),
        ('DeviceSelector', '无人机选择器，显示用户已添加的设备列表'),
        ('ActivationCode', '激活码展示组件，支持倒计时和刷新'),
        ('StatusBadge', '状态标签组件，根据状态显示不同颜色'),
        ('EmptyState', '空状态组件，无数据时显示'),
        ('LoadingOverlay', '加载遮罩组件，请求时显示'),
    ]
    for name, desc in components:
        add_paragraph_custom(doc, f'• {name}：{desc}', first_line_indent=0.8)
    
    doc.add_page_break()
    
    # ========== 第7章 后端设计 ==========
    add_heading_custom(doc, '7. 后端设计', 1)
    
    add_heading_custom(doc, '7.1 FastAPI框架设计', 2)
    add_paragraph_custom(doc, '后端采用FastAPI框架，基于Python 3.11+开发，利用异步特性实现高性能服务。')
    
    fastapi_features = [
        '自动API文档：基于OpenAPI和JSON Schema自动生成Swagger UI文档',
        '数据验证：基于Pydantic的类型验证和序列化',
        '异步支持：原生支持async/await，高性能处理并发请求',
        '依赖注入：强大的依赖注入系统，便于测试和维护',
        '认证授权：内置OAuth2和JWT支持',
    ]
    for feature in fastapi_features:
        add_paragraph_custom(doc, f'• {feature}', first_line_indent=0.8)
    
    add_heading_custom(doc, '7.2 服务架构', 2)
    add_paragraph_custom(doc, '后端采用微服务架构，各服务职责如下：')
    
    services = [
        ('uav-gateway', 'API网关，统一入口，负责路由转发、负载均衡、限流熔断'),
        ('uav-auth-service', '认证服务，负责用户登录、Token生成与验证'),
        ('uav-user-service', '用户服务，负责用户管理、实名认证'),
        ('uav-device-service', '设备服务，负责无人机管理'),
        ('uav-flight-service', '飞行服务，负责飞行计划管理'),
        ('uav-activate-service', '激活服务，负责激活码生成与验证'),
        ('uav-uom-service', 'UOM对接服务，负责与国家系统数据同步'),
        ('uav-notify-service', '通知服务，负责短信、推送通知'),
        ('uav-file-service', '文件服务，负责文件上传下载'),
        ('uav-admin-service', '后台服务，负责管理端接口'),
    ]
    for name, desc in services:
        add_paragraph_custom(doc, f'• {name}：{desc}', first_line_indent=0.8)
    
    add_heading_custom(doc, '7.3 业务逻辑层设计', 2)
    
    add_paragraph_custom(doc, '以飞行计划服务为例，目录结构如下：', bold=True)
    add_code_block(doc, '''uav-flight-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI应用入口
│   ├── config.py            # 配置管理
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── flight_plan.py   # 飞行计划接口
│   │       └── activation.py    # 激活码接口
│   ├── services/
│   │   ├── __init__.py
│   │   ├── flight_plan_service.py   # 业务逻辑
│   │   └── activation_service.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── flight_plan.py       # 数据模型
│   │   └── schemas.py           # Pydantic模型
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── flight_plan_repo.py  # 数据访问
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
├── tests/
├── Dockerfile
└── requirements.txt''')
    
    add_heading_custom(doc, '7.4 数据访问层设计', 2)
    add_paragraph_custom(doc, '使用SQLAlchemy 2.0作为ORM框架，采用Repository模式封装数据访问。')
    
    add_code_block(doc, '''# 示例：飞行计划Repository
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.flight_plan import FlightPlan

class FlightPlanRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create(self, plan: FlightPlan) -> FlightPlan:
        self.db.add(plan)
        await self.db.commit()
        await self.db.refresh(plan)
        return plan
    
    async def get_by_id(self, plan_id: int) -> FlightPlan | None:
        result = await self.db.execute(
            select(FlightPlan).where(FlightPlan.id == plan_id)
        )
        return result.scalar_one_or_none()
    
    async def list_by_user(self, user_id: int, skip: int = 0, limit: int = 20):
        result = await self.db.execute(
            select(FlightPlan)
            .where(FlightPlan.user_id == user_id)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()''')
    
    doc.add_page_break()
    
    # ========== 第8章 安全设计 ==========
    add_heading_custom(doc, '8. 安全设计', 1)
    
    add_heading_custom(doc, '8.1 身份认证与授权', 2)
    
    add_paragraph_custom(doc, 'JWT Token机制：', bold=True)
    jwt_info = [
        'Access Token：有效期2小时，包含userId、role、permissions',
        'Refresh Token：有效期7天，用于刷新Access Token',
        'Token签名：使用HS256算法，密钥定期轮换',
        'Token传输：通过Authorization: Bearer {token}头部传输',
    ]
    for info in jwt_info:
        add_paragraph_custom(doc, f'• {info}', first_line_indent=0.8)
    
    add_paragraph_custom(doc, '权限控制：', bold=True)
    add_paragraph_custom(doc, '采用RBAC模型，支持角色和权限两级控制。用户角色包括：普通用户、企业管理员、系统管理员。')
    
    add_heading_custom(doc, '8.2 数据安全', 2)
    
    add_paragraph_custom(doc, '敏感数据加密策略：', bold=True)
    encryption = [
        ('密码', 'BCrypt算法，cost factor=12'),
        ('身份证号', 'AES-256-GCM加密，密钥存储于KMS'),
        ('手机号', '数据库脱敏存储，如138****8000'),
        ('Token', 'Redis存储，设置过期时间'),
    ]
    for item, method in encryption:
        add_paragraph_custom(doc, f'• {item}：{method}', first_line_indent=0.8)
    
    add_heading_custom(doc, '8.3 传输安全', 2)
    add_paragraph_custom(doc, '• 全站HTTPS，TLS 1.3')
    add_paragraph_custom(doc, '• HSTS头部，防止SSL剥离攻击')
    add_paragraph_custom(doc, '• 敏感接口防重放攻击（timestamp + nonce校验）')
    
    add_heading_custom(doc, '8.4 安全防护', 2)
    
    protections = [
        ('防SQL注入', '使用SQLAlchemy参数化查询，禁止字符串拼接SQL'),
        ('防XSS攻击', '输入过滤，输出转义，Content-Security-Policy头部'),
        ('防CSRF攻击', 'SameSite Cookie，Token校验'),
        ('防暴力破解', '登录失败5次锁定15分钟，验证码机制'),
        ('防短信轰炸', '60秒发送间隔，单日上限10条，IP限流'),
        ('接口限流', '基于Redis令牌桶，默认100次/分钟'),
    ]
    for title, content in protections:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    doc.add_page_break()
    
    # ========== 第9章 非功能性设计 ==========
    add_heading_custom(doc, '9. 非功能性设计', 1)
    
    add_heading_custom(doc, '9.1 性能设计', 2)
    
    performance = [
        ('页面加载', '首屏加载<2s，使用懒加载和代码分割'),
        ('API响应', 'P99响应时间<500ms，使用Redis缓存热点数据'),
        ('并发处理', '支持1000+并发连接，使用异步IO'),
        ('数据库', '读写分离，查询优化，索引覆盖'),
        ('静态资源', 'CDN加速，Gzip压缩，浏览器缓存'),
    ]
    for title, content in performance:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    add_heading_custom(doc, '9.2 可用性设计', 2)
    
    availability = [
        ('服务冗余', '关键服务多实例部署，支持故障转移'),
        ('数据库高可用', 'PostgreSQL主从复制，自动故障切换'),
        ('缓存高可用', 'Redis哨兵模式，主从自动切换'),
        ('健康检查', '定期健康检查，异常服务自动剔除'),
        ('优雅降级', '服务异常时返回默认值或缓存数据'),
    ]
    for title, content in availability:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    add_heading_custom(doc, '9.3 扩展性设计', 2)
    
    scalability = [
        ('水平扩展', '无状态服务设计，支持水平扩容'),
        ('数据库分片', '按用户ID哈希分表，支持数据水平拆分'),
        ('消息队列', '异步解耦，削峰填谷，支持高并发写入'),
        ('微服务拆分', '业务边界清晰，支持独立部署和扩展'),
    ]
    for title, content in scalability:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    add_heading_custom(doc, '9.4 监控与运维', 2)
    
    monitoring = [
        ('日志收集', 'ELK Stack，集中收集和分析日志'),
        ('指标监控', 'Prometheus + Grafana，监控服务指标'),
        ('链路追踪', 'Jaeger，分布式链路追踪'),
        ('告警通知', 'Alertmanager，异常自动告警'),
        ('链路追踪', 'Jaeger，分布式链路追踪'),
    ]
    for title, content in monitoring:
        add_paragraph_custom(doc, f'• {title}：{content}', first_line_indent=0.8)
    
    doc.add_page_break()
    
    # ========== 第10章 附录 ==========
    add_heading_custom(doc, '10. 附录', 1)
    
    add_heading_custom(doc, '10.1 错误码定义', 2)
    
    error_table = doc.add_table(rows=1, cols=3)
    error_table.style = 'Table Grid'
    
    headers = ['错误码', '说明', '处理建议']
    for i, header in enumerate(headers):
        cell = error_table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 10.5, True)
    
    errors = [
        ('200', '成功', '正常处理'),
        ('400', '请求参数错误', '检查请求参数'),
        ('401', '未授权', '重新登录获取Token'),
        ('403', '禁止访问', '检查用户权限'),
        ('404', '资源不存在', '检查资源ID'),
        ('429', '请求过于频繁', '稍后重试'),
        ('500', '服务器内部错误', '联系管理员'),
        ('1001', '验证码错误或已过期', '重新获取验证码'),
        ('1002', '手机号已注册', '直接登录'),
        ('1003', '手机号未注册', '先注册'),
        ('1004', '密码错误', '检查密码或重置'),
        ('1005', '未实名认证', '先完成实名认证'),
        ('1006', '实名认证审核中', '等待审核完成'),
        ('1007', '设备SN已存在', '检查SN码'),
        ('1008', '飞行计划时间冲突', '调整飞行时间'),
        ('1009', '飞行区域在禁飞区内', '调整飞行区域'),
        ('1010', '激活码无效或已过期', '重新获取激活码'),
        ('1011', '飞行计划状态不允许此操作', '检查计划状态'),
        ('1012', 'UOM系统对接失败', '稍后重试或联系管理员'),
    ]
    
    for code, desc, suggestion in errors:
        row = error_table.add_row()
        row.cells[0].text = code
        row.cells[1].text = desc
        row.cells[2].text = suggestion
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 9)
    
    add_heading_custom(doc, '10.2 枚举值定义', 2)
    
    add_paragraph_custom(doc, '用户类型 (user_type)：', bold=True)
    add_paragraph_custom(doc, '• 1 - 个人用户')
    add_paragraph_custom(doc, '• 2 - 企业用户')
    
    add_paragraph_custom(doc, '无人机类型 (uav_type)：', bold=True)
    add_paragraph_custom(doc, '• 1 - 微型 (<250g)')
    add_paragraph_custom(doc, '• 2 - 轻型 (250g-4kg)')
    add_paragraph_custom(doc, '• 3 - 小型 (4kg-15kg)')
    add_paragraph_custom(doc, '• 4 - 中型 (15kg-116kg)')
    add_paragraph_custom(doc, '• 5 - 大型 (>116kg)')
    
    add_paragraph_custom(doc, '飞行计划状态 (plan_status)：', bold=True)
    add_paragraph_custom(doc, '• 0 - 草稿')
    add_paragraph_custom(doc, '• 1 - 待审核')
    add_paragraph_custom(doc, '• 2 - 审核通过')
    add_paragraph_custom(doc, '• 3 - 审核拒绝')
    add_paragraph_custom(doc, '• 4 - 已取消')
    add_paragraph_custom(doc, '• 5 - 已过期')
    add_paragraph_custom(doc, '• 6 - 飞行中')
    add_paragraph_custom(doc, '• 7 - 已完成')
    
    add_paragraph_custom(doc, '激活码状态 (activation_status)：', bold=True)
    add_paragraph_custom(doc, '• 0 - 未使用')
    add_paragraph_custom(doc, '• 1 - 已使用')
    add_paragraph_custom(doc, '• 2 - 已过期')
    add_paragraph_custom(doc, '• 3 - 已作废')
    
    add_heading_custom(doc, '10.3 接口清单', 2)
    
    api_table = doc.add_table(rows=1, cols=4)
    api_table.style = 'Table Grid'
    
    headers = ['接口地址', '方法', '说明', '认证']
    for i, header in enumerate(headers):
        cell = api_table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 9, True)
    
    apis = [
        ('/api/v1/auth/sms/send', 'POST', '发送短信验证码', '否'),
        ('/api/v1/auth/register', 'POST', '手机号注册', '否'),
        ('/api/v1/auth/login', 'POST', '手机号登录', '否'),
        ('/api/v1/auth/refresh', 'POST', 'Token刷新', '否'),
        ('/api/v1/user/info', 'GET', '获取用户信息', '是'),
        ('/api/v1/user/realname/submit', 'POST', '提交实名认证', '是'),
        ('/api/v1/device/list', 'GET', '获取无人机列表', '是'),
        ('/api/v1/device/add', 'POST', '添加无人机', '是'),
        ('/api/v1/flight/plan/create', 'POST', '创建飞行计划', '是'),
        ('/api/v1/flight/plan/submit/{id}', 'POST', '提交飞行计划', '是'),
        ('/api/v1/flight/plan/cancel/{id}', 'POST', '取消飞行计划', '是'),
        ('/api/v1/flight/plan/list', 'GET', '获取飞行计划列表', '是'),
        ('/api/v1/flight/activation/code/{id}', 'POST', '获取激活码', '是'),
        ('/api/v1/device/activation/verify', 'POST', '验证激活码', '设备Token'),
        ('/api/v1/device/activation/submit', 'POST', '提交飞行激活', '设备Token'),
        ('/api/v1/admin/user/list', 'GET', '用户列表查询', '管理员Token'),
        ('/api/v1/admin/flight/plan/audit', 'POST', '飞行计划审核', '管理员Token'),
    ]
    
    for url, method, desc, auth in apis:
        row = api_table.add_row()
        row.cells[0].text = url
        row.cells[1].text = method
        row.cells[2].text = desc
        row.cells[3].text = auth
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run, '宋体', 8)
    
    # 保存文档
    output_path = 'f:\\lingma\\test\\无人机飞行申请系统详细设计说明书.docx'
    doc.save(output_path)
    print(f"完整设计文档已生成: {output_path}")
    return doc


if __name__ == '__main__':
    create_full_document()
