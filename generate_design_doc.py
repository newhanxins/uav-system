#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
无人机飞行申请系统设计文档生成器
生成详细的Word设计文档
"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os


def set_cell_border(cell, **kwargs):
    """设置单元格边框"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        if edge in kwargs:
            edge_elm = OxmlElement(f'w:{edge}')
            edge_elm.set(qn('w:val'), 'single')
            edge_elm.set(qn('w:sz'), '4')
            edge_elm.set(qn('w:space'), '0')
            edge_elm.set(qn('w:color'), '000000')
            tcPr.append(edge_elm)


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


def create_document():
    """创建设计文档"""
    doc = Document()
    
    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = '宋体'
    style.font.size = Pt(10.5)
    style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    
    # ========== 封面 ==========
    # 添加空行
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
    
    # ========== 修订记录 ==========
    add_heading_custom(doc, '文档修订记录', 1)
    
    table = doc.add_table(rows=4, cols=6)
    table.style = 'Table Grid'
    
    headers = ['版本号', '修订日期', '修订内容', '修订人', '审核人', '备注']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                set_run_font(run, '黑体', 10.5, True)
    
    revisions = [
        ('V1.0', '2026-04-16', '初始版本', '架构组', '', ''),
        ('', '', '', '', '', ''),
        ('', '', '', '', '', ''),
    ]
    
    for i, row_data in enumerate(revisions):
        for j, value in enumerate(row_data):
            cell = table.rows[i+1].cells[j]
            cell.text = value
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
    
    # 术语表格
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
    
    # 保存文档
    output_path = 'f:\\lingma\\test\\无人机飞行申请系统详细设计说明书.docx'
    doc.save(output_path)
    print(f"文档已生成: {output_path}")
    return doc


if __name__ == '__main__':
    create_document()
