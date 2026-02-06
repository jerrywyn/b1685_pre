import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./devmanager.db")


def _create_engine():
    connect_args = {}
    # SQLite 需要关闭同线程检查，其它数据库（如 PostgreSQL）不需要
    if DATABASE_URL.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
    return create_engine(DATABASE_URL, connect_args=connect_args)


engine = _create_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_db():
    """
    初始化数据库（在应用启动或第一次使用时调用）。
    默认使用 PostgreSQL（通过 DATABASE_URL 配置），
    若未配置则回退到本地 SQLite 文件，方便本地开发与测试。
    """
    from storage import models  # noqa: F401  导入以注册所有模型

    Base.metadata.create_all(bind=engine)

