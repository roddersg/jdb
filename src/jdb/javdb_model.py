# javdb_model.py defines the database models for the application.


from sqlmodel import SQLModel, Field
from typing import Optional

# schema of javrip.db[posts table]
# CREATE TABLE posts(
#                     id INTEGER PRIMARY KEY, 
#                     page INTEGER, 
#                     post_date TEXT, 
#                     rls_date TEXT, 
#                     title TEXT, 
#                     cover TEXT,
#                     dlink TEXT, 
#                     javlink TEXT, 
#                     code TEXT, 
#                     uncensored INTEGER DEFAULT 0, 
#                     score FLOAT DEFAULT 0.0, 
#                     actors TEXT, 
#                     comment TEXT );

class Post(SQLModel, table=True):

    __tablename__ = "posts"

    id: Optional[int] = Field(default=None, primary_key=True)
    page: Optional[int]
    post_date: Optional[str] = None
    rls_date: Optional[str] = None
    title: Optional[str] = None
    cover: Optional[str] = None
    dlink: Optional[str] = None
    javlink: Optional[str] = None
    code: Optional[str] = None
    uncensored: Optional[int] = Field(default=0)
    score: Optional[float] = Field(default=0.0)
    actors: Optional[str] = None
    comment: Optional[str] = None

    def __repr__(self) -> str:
        return f"<Post(id={self.id}, page={self.page}, post_date={self.post_date}, rls_date={self.rls_date}, title={self.title}, cover={self.cover}, dlink={self.dlink}, javlink={self.javlink}, code={self.code}, uncensored={self.uncensored}, score={self.score}, actors={self.actors}, comment={self.comment})>"

