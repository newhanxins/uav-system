"""
MongoDB 数据库连接管理模块

本模块负责 MongoDB 数据库的连接管理和 Beanie ODM 的初始化。
使用 Motor 作为异步驱动，Beanie 作为 ODM 框架。

依赖:
    - motor: MongoDB 异步驱动
    - beanie: MongoDB ODM 框架

使用示例:
    from app.db.mongodb import connect_to_mongo, close_mongo_connection
    
    # 在应用启动时连接
    await connect_to_mongo()
    
    # 在应用关闭时断开
    await close_mongo_connection()
"""

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from beanie import init_beanie

from app.config import settings
from app.models import (
    User,
    UserRealname,
    Device,
    FlightPlan,
    Activation,
    FlyZone,
    AuditLog,
    AdminUser,
)


class MongoDB:
    """
    MongoDB 连接管理类
    
    使用单例模式管理 MongoDB 连接，确保整个应用共享同一连接池
    
    Attributes:
        client: Motor 客户端实例
        database: 数据库实例
    """
    
    def __init__(self):
        """初始化 MongoDB 管理器"""
        self.client: AsyncIOMotorClient = None
        self.database: AsyncIOMotorDatabase = None
    
    async def connect(self) -> None:
        """
        建立 MongoDB 连接并初始化 Beanie
        
        连接步骤:
        1. 创建 Motor 客户端
        2. 获取数据库实例
        3. 初始化 Beanie ODM
        4. 创建必要的索引
        
        Raises:
            Exception: 连接失败时抛出异常
        """
        try:
            # 创建 Motor 客户端
            # 配置参数兼容 MongoDB 4.0/4.4
            self.client = AsyncIOMotorClient(
                settings.MONGODB_URL,
                maxPoolSize=settings.MONGODB_MAX_POOL_SIZE,
                minPoolSize=settings.MONGODB_MIN_POOL_SIZE,
                maxIdleTimeMS=45000,
                serverSelectionTimeoutMS=5000,
                retryWrites=settings.MONGODB_RETRY_WRITES,
            )
            
            # 获取数据库实例
            self.database = self.client[settings.MONGODB_DB_NAME]
            
            # 测试连接
            await self.client.admin.command("ping")
            print(f"[DB] MongoDB connected: {settings.MONGODB_DB_NAME}")
            
            # 初始化 Beanie ODM
            # 注册所有文档模型
            await init_beanie(
                database=self.database,
                document_models=[
                    User,
                    UserRealname,
                    Device,
                    FlightPlan,
                    Activation,
                    FlyZone,
                    AuditLog,
                    AdminUser,
                ]
            )
            print("[DB] Beanie ODM initialized")
            
            # 创建索引
            await self._create_indexes()
            
        except Exception as e:
            print(f"[DB ERROR] MongoDB connection failed: {e}")
            raise
    
    async def close(self) -> None:
        """
        关闭 MongoDB 连接
        
        在应用关闭时调用，释放连接池资源
        """
        if self.client:
            self.client.close()
            print("[DB] MongoDB connection closed")
    
    async def _ensure_collections_exist(self) -> None:
        """
        确保必要的集合存在
        
        检查并创建应用所需的所有集合，兼容 MongoDB 4.0/4.4
        """
        try:
            # 获取现有集合列表
            existing_collections = await self.database.list_collection_names()
            
            # 定义需要创建的集合
            required_collections = [
                "users",
                "user_realnames",
                "devices",
                "flight_plans",
                "activations",
                "fly_zones",
                "audit_logs",
                "admin_users"
            ]
            
            # 创建不存在的集合
            for collection_name in required_collections:
                if collection_name not in existing_collections:
                    await self.database.create_collection(collection_name)
                    print(f"[DB] Created collection: {collection_name}")
                else:
                    print(f"[DB] Collection exists: {collection_name}")
            
            print("[DB] All collections ensured")
            
        except Exception as e:
            print(f"[DB WARNING] Collection creation: {e}")
    
    async def _create_indexes(self) -> None:
        """
        创建数据库索引
        
        为常用查询字段创建索引，提高查询性能
        兼容 MongoDB 4.0/4.4
        """
        try:
            # 先确保集合存在
            await self._ensure_collections_exist()
            
            # User 集合索引
            await self.database.users.create_index("phone", unique=True)
            await self.database.users.create_index("user_no", unique=True)
            await self.database.users.create_index("create_time")
            
            # Device 集合索引
            await self.database.devices.create_index("device_no", unique=True)
            await self.database.devices.create_index("sn_code", unique=True)
            await self.database.devices.create_index("user_id")
            
            # FlightPlan 集合索引
            await self.database.flight_plans.create_index("plan_no", unique=True)
            await self.database.flight_plans.create_index("user_id")
            await self.database.flight_plans.create_index("plan_status")
            await self.database.flight_plans.create_index("start_time")
            
            # 地理空间索引 - 关键索引！
            await self.database.flight_plans.create_index(
                [("flight_area", "2dsphere")]
            )
            await self.database.flight_plans.create_index(
                [("center", "2dsphere")]
            )
            
            # Activation 集合索引
            await self.database.activations.create_index(
                "activation_code", unique=True
            )
            await self.database.activations.create_index("plan_id", unique=True)
            
            # FlyZone 集合索引
            await self.database.fly_zones.create_index(
                [("polygon", "2dsphere")]
            )
            await self.database.fly_zones.create_index(
                [("center", "2dsphere")]
            )
            
            print("[DB] Indexes created")
            
        except Exception as e:
            print(f"[DB WARNING] Index creation: {e}")
    
    def get_database(self) -> AsyncIOMotorDatabase:
        """
        获取数据库实例
        
        Returns:
            AsyncIOMotorDatabase: 数据库实例
            
        Raises:
            RuntimeError: 未连接数据库时抛出
        """
        if not self.database:
            raise RuntimeError("MongoDB 未连接")
        return self.database
    
    def get_client(self) -> AsyncIOMotorClient:
        """
        获取客户端实例
        
        Returns:
            AsyncIOMotorClient: 客户端实例
            
        Raises:
            RuntimeError: 未连接数据库时抛出
        """
        if not self.client:
            raise RuntimeError("MongoDB 未连接")
        return self.client


# 全局 MongoDB 实例
mongodb = MongoDB()


async def connect_to_mongo() -> None:
    """
    连接 MongoDB
    
    在应用启动时调用
    """
    await mongodb.connect()


async def close_mongo_connection() -> None:
    """
    关闭 MongoDB 连接
    
    在应用关闭时调用
    """
    await mongodb.close()


def get_database() -> AsyncIOMotorDatabase:
    """
    获取数据库实例
    
    用于依赖注入
    
    Returns:
        AsyncIOMotorDatabase: 数据库实例
    """
    return mongodb.get_database()


def get_client() -> AsyncIOMotorClient:
    """
    获取客户端实例
    
    Returns:
        AsyncIOMotorClient: 客户端实例
    """
    return mongodb.get_client()
