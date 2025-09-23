from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column

class Base(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True)
    # created_at, updated_at
    # deleted_at : soft delete vs. hard delete (delete)
    # soft_delete: bool
    # soft_deleted_at: datetime | None = None
