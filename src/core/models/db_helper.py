from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from core.config import settings

# Helper class for working with async engine
class DatabaseHelper:
    def __init__(
        self,
        url: str,
        echo: bool = False,
        echo_pool: bool = False,
        max_overflow: int = 10,
        pool_size: int = 5,
    ):
        create_async_engine(url)

        self.engine = create_async_engine(
            url,
            echo=echo, # False
            echo_pool=echo_pool, # False
            max_overflow=max_overflow,
            pool_size=pool_size,
        )

        self.session_factory = async_sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    async def dispose(self) -> None:
        await self.engine.dispose()

    async def session_getter(self):
        async with self.session_factory as session:
            yield session


db_helper = DatabaseHelper(
    url=str(settings.database.url),
    echo=settings.database.echo,
    echo_pool=settings.database.echo_pool,
    max_overflow=settings.database.max_overflow,
    pool_size=settings.database.pool_size,
)
