"""
应用配置模块

本模块使用 Pydantic Settings 管理应用配置，支持从环境变量和 .env 文件加载配置。
所有配置项都有默认值，生产环境应通过环境变量覆盖。

使用示例:
    from app.config import settings
    
    # 获取数据库连接URL
    db_url = settings.MONGODB_URL
    
    # 获取JWT密钥
    secret_key = settings.SECRET_KEY
"""

from typing import List, Optional
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    应用配置类
    
    继承自 Pydantic BaseSettings，自动从环境变量和 .env 文件加载配置。
    配置项优先级: 环境变量 > .env 文件 > 默认值
    """
    
    # Pydantic V2 配置方式
    model_config = SettingsConfigDict(
        env_file=".env",  # 环境变量文件路径
        env_file_encoding="utf-8",  # 文件编码
        case_sensitive=True,  # 区分大小写
        extra="ignore"  # 忽略额外的环境变量
    )
    
    # ============================================
    # 应用基础配置
    # ============================================
    APP_NAME: str = Field(
        default="无人机飞行申请系统",
        description="应用名称"
    )
    APP_VERSION: str = Field(
        default="1.0.0",
        description="应用版本号"
    )
    APP_DEBUG: bool = Field(
        default=False,
        description="调试模式开关"
    )
    APP_ENV: str = Field(
        default="development",
        description="运行环境 (development/staging/production)"
    )
    
    # 服务器配置
    HOST: str = Field(
        default="0.0.0.0",
        description="服务器监听地址"
    )
    PORT: int = Field(
        default=8000,
        description="服务器监听端口"
    )
    
    # ============================================
    # MongoDB 数据库配置
    # ============================================
    MONGODB_URL: str = Field(
        default="mongodb://localhost:27017/uav_db",
        description="MongoDB连接URL"
    )
    MONGODB_DB_NAME: str = Field(
        default="uav_db",
        description="数据库名称"
    )
    # MongoDB 兼容性配置
    MONGODB_MAX_POOL_SIZE: int = Field(
        default=50,
        description="连接池最大连接数(兼容低版本MongoDB)"
    )
    MONGODB_MIN_POOL_SIZE: int = Field(
        default=5,
        description="连接池最小连接数"
    )
    MONGODB_RETRY_WRITES: bool = Field(
        default=False,
        description="是否启用重试写入(MongoDB 4.0需要关闭)"
    )
    
    # ============================================
    # Redis 缓存配置
    # ============================================
    REDIS_URL: str = Field(
        default="redis://localhost:6379/0",
        description="Redis连接URL"
    )
    REDIS_PASSWORD: Optional[str] = Field(
        default=None,
        description="Redis密码"
    )
    
    # ============================================
    # JWT 认证配置
    # ============================================
    SECRET_KEY: str = Field(
        default="your-super-secret-key-change-this-in-production",
        description="JWT签名密钥 (生产环境必须修改)"
    )
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=120,
        description="Access Token过期时间(分钟)"
    )
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(
        default=7,
        description="Refresh Token过期时间(天)"
    )
    ALGORITHM: str = Field(
        default="HS256",
        description="JWT签名算法"
    )
    
    # ============================================
    # 密码加密配置
    # ============================================
    BCRYPT_ROUNDS: int = Field(
        default=12,
        description="BCrypt加密成本因子"
    )
    
    # ============================================
    # 短信服务配置
    # ============================================
    SMS_PROVIDER: str = Field(
        default="aliyun",
        description="短信服务提供商"
    )
    SMS_ACCESS_KEY_ID: Optional[str] = Field(
        default=None,
        description="短信服务Access Key ID"
    )
    SMS_ACCESS_KEY_SECRET: Optional[str] = Field(
        default=None,
        description="短信服务Access Key Secret"
    )
    SMS_SIGN_NAME: Optional[str] = Field(
        default=None,
        description="短信签名"
    )
    SMS_CODE_EXPIRE_MINUTES: int = Field(
        default=5,
        description="短信验证码过期时间(分钟)"
    )
    SMS_SEND_INTERVAL_SECONDS: int = Field(
        default=60,
        description="短信发送间隔(秒)"
    )
    SMS_MAX_DAILY_COUNT: int = Field(
        default=10,
        description="每日最大短信发送次数"
    )
    
    # ============================================
    # 文件存储配置 (MinIO)
    # ============================================
    MINIO_ENDPOINT: str = Field(
        default="localhost:9000",
        description="MinIO服务端点"
    )
    MINIO_ACCESS_KEY: str = Field(
        default="minioadmin",
        description="MinIO访问密钥"
    )
    MINIO_SECRET_KEY: str = Field(
        default="minioadmin",
        description="MinIO秘密密钥"
    )
    MINIO_BUCKET_NAME: str = Field(
        default="uav-files",
        description="MinIO存储桶名称"
    )
    MINIO_SECURE: bool = Field(
        default=False,
        description="是否使用HTTPS"
    )
    MINIO_REGION: str = Field(
        default="cn-north-1",
        description="MinIO区域"
    )
    MAX_FILE_SIZE: int = Field(
        default=10 * 1024 * 1024,  # 10MB
        description="最大文件大小(字节)"
    )
    ALLOWED_EXTENSIONS: str = Field(
        default="jpg,jpeg,png,pdf",
        description="允许的文件扩展名"
    )
    
    # ============================================
    # UOM 系统对接配置
    # ============================================
    UOM_BASE_URL: Optional[str] = Field(
        default=None,
        description="UOM系统API基础URL"
    )
    UOM_APP_ID: Optional[str] = Field(
        default=None,
        description="UOM系统应用ID"
    )
    UOM_APP_SECRET: Optional[str] = Field(
        default=None,
        description="UOM系统应用密钥"
    )
    UOM_TIMEOUT: int = Field(
        default=30,
        description="UOM请求超时时间(秒)"
    )
    
    # ============================================
    # 激活码配置
    # ============================================
    ACTIVATION_CODE_LENGTH: int = Field(
        default=6,
        description="激活码长度"
    )
    ACTIVATION_CODE_EXPIRE_MINUTES: int = Field(
        default=30,
        description="激活码过期时间(分钟)"
    )
    ACTIVATION_MAX_REFRESH_COUNT: int = Field(
        default=3,
        description="激活码最大刷新次数"
    )
    
    # ============================================
    # 分页配置
    # ============================================
    DEFAULT_PAGE_SIZE: int = Field(
        default=20,
        description="默认每页数量"
    )
    MAX_PAGE_SIZE: int = Field(
        default=100,
        description="最大每页数量"
    )
    
    # ============================================
    # CORS 配置
    # ============================================
    CORS_ALLOW_ORIGINS: str = Field(
        default="http://localhost:3000,http://localhost:5173",
        description="允许的跨域源(逗号分隔)"
    )
    CORS_ALLOW_CREDENTIALS: bool = Field(
        default=True,
        description="允许跨域携带凭证"
    )
    CORS_ALLOW_METHODS: str = Field(
        default="GET,POST,PUT,DELETE,OPTIONS",
        description="允许的HTTP方法"
    )
    CORS_ALLOW_HEADERS: str = Field(
        default="Content-Type,Authorization,X-Request-Id",
        description="允许的HTTP头"
    )
    
    # ============================================
    # 日志配置
    # ============================================
    LOG_LEVEL: str = Field(
        default="INFO",
        description="日志级别"
    )
    LOG_FORMAT: str = Field(
        default="json",
        description="日志格式 (json/text)"
    )
    
    # ============================================
    # 监控配置
    # ============================================
    METRICS_ENABLED: bool = Field(
        default=True,
        description="是否启用监控指标"
    )
    METRICS_PORT: int = Field(
        default=9090,
        description="监控指标端口"
    )
    
    # ============================================
    # 验证器
    # ============================================
    @field_validator("ALLOWED_EXTENSIONS")
    @classmethod
    def parse_allowed_extensions(cls, v: str) -> List[str]:
        """
        解析允许的文件扩展名
        
        将逗号分隔的字符串转换为列表
        
        Args:
            v: 逗号分隔的扩展名字符串
            
        Returns:
            扩展名列表
        """
        return [ext.strip().lower() for ext in v.split(",")]
    
    @field_validator("CORS_ALLOW_ORIGINS", "CORS_ALLOW_METHODS", "CORS_ALLOW_HEADERS")
    @classmethod
    def parse_cors_list(cls, v: str) -> List[str]:
        """
        解析CORS配置列表
        
        Args:
            v: 逗号分隔的字符串
            
        Returns:
            字符串列表
        """
        return [item.strip() for item in v.split(",")]
    
    @property
    def allowed_extensions_list(self) -> List[str]:
        """获取允许的文件扩展名列表"""
        return self.ALLOWED_EXTENSIONS
    
    @property
    def cors_origins_list(self) -> List[str]:
        """获取允许的跨域源列表"""
        return self.CORS_ALLOW_ORIGINS
    
    @property
    def cors_methods_list(self) -> List[str]:
        """获取允许的HTTP方法列表"""
        return self.CORS_ALLOW_METHODS
    
    @property
    def cors_headers_list(self) -> List[str]:
        """获取允许的HTTP头列表"""
        return self.CORS_ALLOW_HEADERS


# 全局配置实例
# 使用单例模式，确保整个应用使用同一配置对象
settings = Settings()


def get_settings() -> Settings:
    """
    获取配置实例
    
    用于依赖注入，方便在测试中替换配置
    
    Returns:
        Settings: 配置实例
    """
    return settings
