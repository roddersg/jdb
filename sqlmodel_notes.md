# SQLModel Notes

## Setup for testing

```python
from sqlmodel import SQLModel, Field, select, col, func, or_
import src.jdb.config as config
from src.jdb.javdb_model import Post
import src.jdb.database as db

engine = db.get_engine()
session = db.get_session(engine)

def pr(results,count=10):
    print(f"Rows: {len(results)}")
    for c, r in enumerate(results):
        if c < count:
          print(c, r.id, r.page, r.rls_date, r.post_date, r.code, r.actors)
    


```

### Working with data

- Retreiving data

  ```python
  stmt = select(Post)
  # get an iterable
  results = session.exec(stmt)
  # get all the objects as a list
  posts = results.all()
  ```

- First and last records

  Post uses id as Primary-key and is ascending in nature

  ```python
  # first record in db
  stmt = select(Post)
  first = session.exec(stmt).first()
  print(f"First record: {first.id} (Posted: {first.post_date})")
  # last record in db
  stmt = select(Post).order_by(Post.id.desc())
  last = session.exec(stmt).first()
  print(f"Last record:  {last.id} (Posted: {last.post_date})")
  ```

- Count number of records

  Use the `func.` functions. These are typically imported from sqlalchemy or sqlmodel and used within `select()` statements, such as `session.exec(select(func.sum(Model.column))).one()`.
  
  ```python
  stmt = select(func.count(Post.id))
  cnt = session.exec(stmt).one()
  print(f"Number of records: {cnt}")
  ```
  
  In addition to func.count(), SQLModel (via SQLAlchemy) provides access to standard SQL aggregation, window, and scalar functions through the func object.
  
  Commonly used functions include:
  
  - Aggregations: func.sum() for total values, func.avg() for averages, func.max() and func.min() for extreme values.
  
  - Window/Analytical: func.row_number(), func.rank(), func.dense_rank(), func.ntile(), func.lag(), and func.lead().
  String/Date: func.concat() for strings, func.now() for current timestamps, and func.coalesce() for handling nulls.
  
  - Math/Random: func.random() for random numbers, func.abs() for absolute values, and func.pow() for powers. ⁠
  
- filter using **where**

  - `.where` is a method of `select()`
  - <, >, ==, >=, <=, and != are all operators used for comparisons.
  - results in an expression object for the `.where()`
  - use `in_` to get a filter of a column in a list of values
    
    ```python
    stmt = select(Post).where(col(Post.page).in_([261001, 261003]))
    results = session.exec(stmt).all()
    ```
 
  - multiple expressions using where

    ```python
    # couple them together, equivalent to AND
    stmt = select(Post).where(Post.id > 10000).where(Post.id < 12000)

    # use the `or_()` expression, use col() to restrict the column values
    stmt = select(Post).where(or_(col(Post.id) < 2000, col(Post.id) > 50000))
    ```

- filtering

  To filter where a field contains a substring in SQLModel, you must use the `.contains()` method on the column, explicitly wrapping the column with `col()` from sqlmodel to avoid expression errors.

  ```python
  # Filter where 'actors' contains 'search_term'
  stmt = select(Post).where(col(Post.actors).contains('search_term'))
  ```

  For **case-insensitive** matching, use the `.like()` method with wildcards ('%') or the SQLAlchemy `ilike` equivalent if supported by your specific version and database dialect:

  ```python
  # case insensitve search using LIKE
  stmt = select(Post).where(col(Post.actors).like('%search_term%'))
  ```

  If you need to check if a literal string contains a column's value (reverse check), use `literal()` from SQLAlchemy:

  ```python
  from sqlalchemy import literal

  stmt = select(Post).where(literal('search_string').contains(Post.actors))
  ```

  