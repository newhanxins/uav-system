"""
安全工具模块

本模块提供认证和安全相关的工具函数，包括：
- JWT Token 生成和验证
- 密码加密和验证
- 验证码生成

依赖:
    - python-jose: JWT 处理
    - passlib: 密码哈希
    - bcrypt: BCrypt 算法

使用示例:
    from app.core.security import create_access_token, verify_password
    
    # 生成Token
    token = create_access_token({"sub": user_id})
    
    # 验证密码
    is_valid = verify_password(plain_password, hashed_password)
"""

from datetime import datetime, timedelta
from typing import Any, Dict, Optional, Union

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.config import settings


# 密码哈希上下文
# 使用 BCrypt 算法，这是目前最推荐的密码哈希算法
pwd_context = CryptContext(
    schemes=["bcrypt"],  # 使用 BCrypt 算法
    deprecated="auto",    # 自动处理已弃用的算法
    bcrypt__rounds=settings.BCRYPT_ROUNDS  # 成本因子
)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证明文密码是否匹配哈希密码
    
    使用 passlib 的 verify 方法，自动处理不同算法的哈希
    
    Args:
        plain_password: 明文密码
        hashed_password: 哈希后的密码
        
    Returns:
        bool: 验证成功返回 True，否则返回 False
        
    示例:
        >>> is_valid = verify_password("password123", "$2b$12$...")
        >>> print(is_valid)  # True
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    生成密码的哈希值
    
    使用 BCrypt 算法，成本因子由配置决定
    成本因子越大，计算越慢，安全性越高
    
    Args:
        password: 明文密码
        
    Returns:
        str: 哈希后的密码
        
    示例:
        >>> hashed = get_password_hash("password123")
        >>> print(hashed)  # $2b$12$...
    """
    return pwd_context.hash(password)


def create_access_token(
    subject: Union[str, Any],
    expires_delta: Optional[timedelta] = None,
    extra_claims: Optional[Dict[str, Any]] = None
) -> str:
    """
    创建 JWT Access Token
    
    Access Token 用于验证用户身份，有效期较短（默认2小时）
    
    Args:
        subject: Token 主题，通常是用户ID
        expires_delta: 自定义过期时间，默认使用配置值
        extra_claims: 额外的声明数据
        
    Returns:
        str: 编码后的 JWT Token
        
    示例:
        >>> token = create_access_token(
        ...     subject="user_123",
        ...     extra_claims={"role": "admin"}
        ... )
    """
    # 计算过期时间
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    
    # 构建 Payload
    # sub (subject): Token 主题，通常是用户ID
    # exp (expiration): 过期时间
    # iat (issued at): 签发时间
    to_encode = {
        "sub": str(subject),  # 主题
        "exp": expire,        # 过期时间
        "iat": datetime.utcnow(),  # 签发时间
        "type": "access"      # Token 类型
    }
    
    # 添加额外声明
    if extra_claims:
        to_encode.update(extra_claims)
    
    # 编码 JWT
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,      # 密钥
        algorithm=settings.ALGORITHM  # 算法
    )
    
    return encoded_jwt


def create_refresh_token(
    subject: Union[str, Any],
    expires_delta: Optional[timedelta] = None
) -> str:
    """
    创建 JWT Refresh Token
    
    Refresh Token 用于获取新的 Access Token，有效期较长（默认7天）
    
    Args:
        subject: Token 主题，通常是用户ID
        expires_delta: 自定义过期时间，默认使用配置值
        
    Returns:
        str: 编码后的 JWT Refresh Token
        
    示例:
        >>> refresh_token = create_refresh_token("user_123")
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )
    
    to_encode = {
        "sub": str(subject),
        "exp": expire,
        "iat": datetime.utcnow(),
        "type": "refresh"  # Token 类型为 refresh
    }
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    
    return encoded_jwt


def decode_token(token: str) -> Optional[Dict[str, Any]]:
    """
    解码并验证 JWT Token
    
    验证 Token 的签名和过期时间
    
    Args:
        token: JWT Token 字符串
        
    Returns:
        Optional[Dict]: 解码后的 Payload，验证失败返回 None
        
    示例:
        >>> payload = decode_token("eyJhbGciOiJIUzI1NiIs...")
        >>> if payload:
        ...     user_id = payload.get("sub")
        ...     print(user_id)
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        # Token 无效或已过期
        return None


def generate_sms_code(length: int = 6) -> str:
    """
    生成短信验证码
    
    生成指定长度的随机数字验证码
    
    Args:
        length: 验证码长度，默认6位
        
    Returns:
        str: 数字验证码
        
    示例:
        >>> code = generate_sms_code()
        >>> print(code)  # "123456"
    """
    import random
    return "".join([str(random.randint(0, 9)) for _ in range(length)])


def generate_activation_code(length: int = 6) -> str:
    """
    生成飞行激活码
    
    生成指定长度的随机数字激活码
    
    Args:
        length: 激活码长度，默认6位
        
    Returns:
        str: 数字激活码
        
    示例:
        >>> code = generate_activation_code()
        >>> print(code)  # "654321"
    """
    import random
    # 确保激活码不以0开头，避免被当作八进制
    first_digit = random.randint(1, 9)
    other_digits = [str(random.randint(0, 9)) for _ in range(length - 1)]
    return str(first_digit) + "".join(other_digits)


def generate_unique_id(prefix: str = "") -> str:
    """
    生成唯一ID
    
    使用 shortuuid 生成短UUID，可添加前缀
    
    Args:
        prefix: ID前缀，如 "U"、"D"、"FP"
        
    Returns:
        str: 唯一ID
        
    示例:
        >>> user_id = generate_unique_id("U")
        >>> print(user_id)  # "U20240417123456"
    """
    import shortuuid
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d")
    random_part = shortuuid.ShortUUID().random(length=8)
    return f"{prefix}{timestamp}{random_part.upper()}"
