# Step-by-Step Guide: Building the jrip CLI Application

## Project Overview

**jrip** is a command-line application for managing a video database using SQLite with SQLAlchemy ORM. It provides CRUD operations and data import/export capabilities through a clean CLI interface built with Click.

### Technology Stack
- **Python** >= 3.13
- **uv** - Fast Python package installer and resolver
- **click** - CLI framework
- **SQLAlchemy** 2.0 - ORM for database operations
- **sqlite3** - Embedded database

---

## 1. Project Structure Layout

Create a folder structure for the `jrip-cli` project:

```
jrip-cli/
├── .venv/                          # Virtual environment (created by uv)
├── src/
│   └── jrip/
│       ├── __init__.py
│       ├── cli.py                  # Main CLI entry point
│       ├── database.py             # Database models and operations
│       ├── csv_importer.py         # CSV import functionality
│       ├── display.py              # Display and HTML generation
│       ├── update.py               # Update operations
│       └── utils.py                # Utility functions
├── tests/
│   ├── __init__.py
│   ├── test_database.py
│   ├── test_csv_importer.py
│   └── test_cli.py
├── data/                           # Sample data for testing
│   └── sample.csv
├── .gitignore
├── pyproject.toml                  # Project configuration
├── README.md
└── CHANGELOG.md
```

---

## 2. Setting Up the Project with uv

### Install uv (if not already installed)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Create and Initialize the Project
```bash
# Create project directory
mkdir jrip-cli
cd jrip-cli

# Initialize uv project
uv init

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Configure pyproject.toml
Update your `pyproject.toml` file:

```toml
[project]
name = "jrip"
version = "0.1.0"
description = "CLI application for managing video database"
authors = [{name = "Your Name", email = "your.email@example.com"}]
requires-python = ">=3.13"
dependencies = [
    "click>=8.0.0",
    "sqlalchemy>=2.0.0",
    "python-dateutil>=2.8.0",
]

[project.scripts]
jrip = "jrip.cli:cli"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-cov>=5.0.0",
    "black>=24.0.0",
    "flake8>=7.0.0",
    "mypy>=1.0.0",
]
```

### Install Dependencies
```bash
uv sync
```
Note:  you will need to create src/jrip/cli.py, also __init__.py before
running uv sync, otherwise you will get errors



---

## 3. CLI Skeleton with Click

Create `src/jrip/cli.py` with the basic command structure:

```python
"""
jrip - CLI application for managing video database
"""

import click
import os
from pathlib import Path

# Define the database path
DB_PATH = Path.home() / ".jrip" / "javrip.db"

def ensure_db_directory():
    """Ensure the database directory exists"""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

@click.group()
def cli():
    """jrip - Video database management CLI"""
    ensure_db_directory()

@cli.group()
def read():
    """Read data into the database"""
    pass

@read.command()
@click.argument('filename', type=click.Path(exists=True))
def csv(filename):
    """Read CSV file into the database"""
    click.echo(f"Reading CSV file: {filename}")
    # TODO: Implement CSV import
    click.echo("CSV import command - to be implemented")

@cli.group()
def update():
    """Update database records"""
    pass

@update.command()
@click.argument('csvfile', type=click.Path(exists=True))
def score(csvfile):
    """Update scores from CSV file"""
    click.echo(f"Updating scores from: {csvfile}")
    # TODO: Implement score update
    click.echo("Score update command - to be implemented")

@update.command()
@click.argument('csvfile', type=click.Path(exists=True))
def uncensored(csvfile):
    """Update uncensored field from CSV file"""
    click.echo(f"Updating uncensored from: {csvfile}")
    # TODO: Implement uncensored update
    click.echo("Uncensored update command - to be implemented")

@cli.group()
def display():
    """Display records from the database"""
    pass

@display.command()
@click.argument('search_string')
@click.option('-p', '--print-html', is_flag=True, help='Print results to HTML file')
def actors(search_string, print_html):
    """Search actors using LIKE pattern"""
    click.echo(f"Searching actors: {search_string}")
    # TODO: Implement actor search
    click.echo("Actor search command - to be implemented")

@display.command()
@click.argument('search_string')
def code(search_string):
    """Search by code using LIKE pattern"""
    click.echo(f"Searching code: {search_string}")
    # TODO: Implement code search
    click.echo("Code search command - to be implemented")

@display.command()
@click.argument('nn', type=int)
@click.option('-p', '--print-html', is_flag=True, help='Print results to HTML file')
def last(nn, print_html):
    """Display last nn+1 records"""
    click.echo(f"Displaying last {nn+1} records")
    # TODO: Implement last records display
    click.echo("Last records command - to be implemented")

if __name__ == '__main__':
    cli()
```

### Test the CLI Skeleton
```bash
# Run the help command
uv run jrip --help

# Test each command
uv run jrip read csv data/sample.csv
uv run jrip update score data/sample.csv
uv run jrip update uncensored data/sample.csv
uv run jrip display actors "test"
uv run jrip display code "ABC123"
uv run jrip display last 5 -p
```

---

## 4. Incremental Development and Testing

### 4.1 Database Models

Create `src/jrip/database.py`:

```python
"""
Database models and operations for jrip
"""

from sqlalchemy import create_engine, Integer, String, Float, inspect
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional
from pathlib import Path

# Database path
DB_PATH = Path.home() / ".jrip" / "javrip.db"

class Base(DeclarativeBase):
    pass

class Post(Base):
    __tablename__ = 'posts'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    page: Mapped[int] = mapped_column(Integer)
    post_date: Mapped[str] = mapped_column(String)
    rls_date: Mapped[str] = mapped_column(String)
    title: Mapped[str] = mapped_column(String)
    cover: Mapped[str] = mapped_column(String)
    dlink: Mapped[str] = mapped_column(String)
    javlink: Mapped[str] = mapped_column(String)
    code: Mapped[str] = mapped_column(String)
    uncensored: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    actors: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    comment: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    def __repr__(self):
        return f"<Post(id={self.id}, code='{self.code}', title='{self.title[:30]}...')>"

def get_engine():
    """Get SQLAlchemy engine"""
    # Ensure directory exists
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return create_engine(f'sqlite:///{DB_PATH}', echo=False)

def init_db():
    """Initialize database with tables"""
    engine = get_engine()
    Base.metadata.create_all(engine)
    return engine

def get_session():
    """Get database session"""
    engine = get_engine()
    return Session(engine)
```

### 4.2 Utility Functions

Create `src/jrip/utils.py`:

```python
"""
Utility functions for jrip
"""

from datetime import datetime
import re

def generate_timestamp():
    """Generate current timestamp in YYMMDD_HHMM format"""
    return datetime.now().strftime("%y%m%d_%H%M")

def generate_html_filename(prefix="jr", suffix=""):
    """Generate HTML filename with timestamp"""
    timestamp = generate_timestamp()
    if suffix:
        return f"{prefix}_{suffix}_{timestamp}.html"
    return f"{prefix}_{timestamp}.html"

def sanitize_filename(text):
    """Remove wildcard characters and spaces from filename"""
    # Remove wildcard characters: %, ?, *, and spaces
    sanitized = re.sub(r'[%\?\*\s]', '', text)
    # Replace other problematic characters with underscore
    sanitized = re.sub(r'[<>:"/\\|]', '_', sanitized)
    return sanitized

def parse_csv_line(line):
    """Parse a CSV line with | delimiter"""
    return [field.strip() for field in line.strip().split('|')]
```

### 4.3 Display Functions

Create `src/jrip/display.py`:

```python
"""
Display and HTML generation functions
"""

from typing import List
from datetime import datetime
from .database import Post
from .utils import generate_timestamp

def display_record(record: Post):
    """Display a single record in formatted output"""
    print(f"ID: {record.id}")
    print(f"RLS_DATE: {record.rls_date}    SCORE: {record.score}    POSTED: {record.post_date}    UNCEN: {record.uncensored}")
    # Limit title to 80 characters
    title = record.title if len(record.title) <= 80 else record.title[:77] + "..."
    print(f"TITLE: {title}")
    print(f"ACTORS: {record.actors}")
    print(f"COVER: {record.cover}")
    print(f"DLINK: {record.dlink}")
    print("-" * 60)

def print_html(records: List[Post], htmlfile: str = None):
    """
    Generate HTML file with records ordered by RLS_DATE descending
    
    Args:
        records: List of Post objects to include
        htmlfile: Output filename (if None, generate automatically)
    """
    if not htmlfile:
        timestamp = generate_timestamp()
        htmlfile = f"jr_{timestamp}.html"
    
    # Sort records by rls_date descending
    sorted_records = sorted(records, key=lambda x: x.rls_date, reverse=True)
    
    with open(htmlfile, 'w', encoding='utf-8') as f:
        f.write("""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>jrip Database Export</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .record { border: 1px solid #ccc; margin: 10px 0; padding: 15px; border-radius: 5px; }
        .record-header { font-weight: bold; color: #333; }
        .record-title { font-size: 1.1em; margin: 5px 0; }
        .record-actors { color: #666; }
        .record-meta { color: #888; font-size: 0.9em; }
        .record-links { margin: 5px 0; }
        a { color: #0066cc; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>jrip Database Export</h1>
    <p>Generated: {}</p>
""".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        
        for record in sorted_records:
            f.write(f"""
    <div class="record">
        <div class="record-header">ID: {record.id}</div>
        <div class="record-meta">
            RLS_DATE: {record.rls_date} | SCORE: {record.score} | POSTED: {record.post_date} | UNCEN: {record.uncensored}
        </div>
        <div class="record-title"><strong>{record.title}</strong></div>
        <div class="record-actors">ACTORS: {record.actors}</div>
        <div class="record-links">
            <a href="{record.cover}" target="_blank">Cover</a> | 
            <a href="{record.dlink}" target="_blank">Download</a> | 
            <a href="{record.javlink}" target="_blank">JAVLink</a>
        </div>
        <div class="record-meta">CODE: {record.code}</div>
    </div>
""")
        
        f.write("""
</body>
</html>""")
    
    print(f"HTML file generated: {htmlfile}")
    return htmlfile
```

### 4.4 CSV Importer

Create `src/jrip/csv_importer.py`:

```python
"""
CSV import functionality
"""

from typing import List, Tuple, Optional
from sqlalchemy.orm import Session
from .database import Post, get_session
from .utils import parse_csv_line
from .display import print_html
import csv

class CSVImporter:
    def __init__(self, session: Session = None):
        self.session = session or get_session()
        self.added_count = 0
        self.skipped_count = 0
        self.errors = []
    
    def import_csv(self, filename: str) -> Tuple[int, int, List[str]]:
        """
        Import CSV file into database
        
        Returns:
            Tuple of (added_count, skipped_count, error_messages)
        """
        self.added_count = 0
        self.skipped_count = 0
        self.errors = []
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                # Read header
                header = f.readline().strip().split('|')
                expected_header = ['ID', 'PAGE', 'POST_DATE', 'RLS_DATE', 'TITLE', 
                                 'COVER', 'DLINK', 'JAVLINK', 'CODE', 'UNCENSORED', 
                                 'SCORE', 'ACTORS', 'COMMENT']
                
                # Validate header
                if not all(col in header for col in expected_header):
                    self.errors.append(f"Invalid CSV header: {header}")
                    return 0, 0, self.errors
                
                line_num = 1  # Header is line 1
                valid_records = []
                
                for line in f:
                    line_num += 1
                    line = line.strip()
                    if not line:
                        continue
                    
                    # Parse the line
                    fields = parse_csv_line(line)
                    if len(fields) != len(expected_header):
                        self.errors.append(f"Line {line_num}: Expected {len(expected_header)} fields, got {len(fields)}")
                        continue
                    
                    try:
                        # Extract and validate data
                        record_data = self._validate_record(fields, line_num)
                        if record_data:
                            # Check if ID already exists
                            existing = self.session.query(Post).filter(Post.id == record_data['id']).first()
                            if existing:
                                print(".", end="", flush=True)
                                self.skipped_count += 1
                            else:
                                print("#", end="", flush=True)
                                valid_records.append(record_data)
                                self.added_count += 1
                    except ValueError as e:
                        self.errors.append(f"Line {line_num}: {str(e)}")
                
                print()  # Newline after progress indicators
                
                # If no errors, commit valid records
                if not self.errors:
                    for record_data in valid_records:
                        post = Post(**record_data)
                        self.session.add(post)
                    self.session.commit()
                    
                    # Generate HTML file for added records
                    if self.added_count > 0:
                        added_posts = self.session.query(Post).filter(
                            Post.id.in_([r['id'] for r in valid_records])
                        ).all()
                        print_html(added_posts)
                    
                    print(f"Added {self.added_count} entries, skipped {self.skipped_count} existing entries")
                else:
                    print(f"Errors found in {len(self.errors)} lines. No records committed.")
                    for error in self.errors:
                        print(f"  - {error}")
                    
        except FileNotFoundError:
            self.errors.append(f"File not found: {filename}")
        except Exception as e:
            self.errors.append(f"Error reading file: {str(e)}")
        
        return self.added_count, self.skipped_count, self.errors
    
    def _validate_record(self, fields: List[str], line_num: int) -> Optional[dict]:
        """Validate and parse a record line"""
        try:
            return {
                'id': int(fields[0]),
                'page': int(fields[1]),
                'post_date': fields[2] or '',
                'rls_date': fields[3] or '',
                'title': fields[4] or '',
                'cover': fields[5] or '',
                'dlink': fields[6] or '',
                'javlink': fields[7] or '',
                'code': fields[8] or '',
                'uncensored': int(fields[9]) if fields[9] and fields[9].strip() else None,
                'score': float(fields[10]) if fields[10] and fields[10].strip() else None,
                'actors': fields[11] if fields[11] and fields[11].strip() else None,
                'comment': fields[12] if fields[12] and fields[12].strip() else None
            }
        except ValueError as e:
            raise ValueError(f"Data conversion error: {str(e)}")
```

### 4.5 Update Functions

Create `src/jrip/update.py`:

```python
"""
Update operations for jrip
"""

from typing import Tuple
from sqlalchemy.orm import Session
from .database import Post, get_session
from .utils import parse_csv_line

def update_scores(session: Session, csvfile: str) -> Tuple[int, int]:
    """
    Update scores from CSV file
    
    Returns:
        Tuple of (records_read, records_changed)
    """
    records_read = 0
    records_changed = 0
    errors = []
    
    try:
        with open(csvfile, 'r', encoding='utf-8') as f:
            header = f.readline()  # Skip header
            header_fields = parse_csv_line(header)
            
            # Find ID and SCORE columns
            try:
                id_idx = header_fields.index('ID')
                score_idx = header_fields.index('SCORE')
            except ValueError:
                print("CSV must contain 'ID' and 'SCORE' columns")
                return 0, 0
            
            for line in f:
                records_read += 1
                line = line.strip()
                if not line:
                    continue
                
                fields = parse_csv_line(line)
                if len(fields) <= max(id_idx, score_idx):
                    print(f"Line {records_read}: Insufficient fields")
                    continue
                
                try:
                    post_id = int(fields[id_idx])
                    score_str = fields[score_idx].strip()
                    
                    if not score_str:  # None value
                        continue
                    
                    score = float(score_str)
                    
                    # Check if score is valid (< 0.0)
                    if score < 0.0:
                        post = session.query(Post).filter(Post.id == post_id).first()
                        if post:
                            if post.score is None or post.score < 0.0:
                                post.score = score
                                records_changed += 1
                                print(f"Updated ID {post_id}: score -> {score}")
                            else:
                                print(f"ID {post_id}: existing score {post.score} >= 0, not updated")
                        else:
                            print(f"ID {post_id}: Not found in database")
                            
                except ValueError as e:
                    errors.append(f"Line {records_read}: {str(e)}")
                except Exception as e:
                    errors.append(f"Line {records_read}: {str(e)}")
    
    except FileNotFoundError:
        print(f"File not found: {csvfile}")
        return 0, 0
    except Exception as e:
        print(f"Error: {str(e)}")
        return 0, 0
    
    if errors:
        print("\nErrors encountered:")
        for error in errors:
            print(f"  - {error}")
    
    session.commit()
    print(f"\nRecords read: {records_read}, Records changed: {records_changed}")
    return records_read, records_changed

def update_uncensored(session: Session, csvfile: str) -> Tuple[int, int]:
    """
    Update uncensored field from CSV file
    
    Returns:
        Tuple of (records_read, records_updated)
    """
    records_read = 0
    records_updated = 0
    errors = []
    
    try:
        with open(csvfile, 'r', encoding='utf-8') as f:
            header = f.readline()  # Skip header
            header_fields = parse_csv_line(header)
            
            # Find CODE column
            try:
                code_idx = header_fields.index('CODE')
            except ValueError:
                print("CSV must contain 'CODE' column")
                return 0, 0
            
            for line in f:
                records_read += 1
                line = line.strip()
                if not line:
                    continue
                
                fields = parse_csv_line(line)
                if len(fields) <= code_idx:
                    errors.append(f"Line {records_read}: Insufficient fields")
                    continue
                
                code = fields[code_idx].strip()
                if not code:
                    continue
                
                # Search for CODE in database
                posts = session.query(Post).filter(Post.code == code).all()
                
                if posts:
                    for post in posts:
                        post.uncensored = 66
                        if post.comment:
                            if "Downloaded" not in post.comment:
                                post.comment += " Downloaded"
                        else:
                            post.comment = "Downloaded"
                        records_updated += 1
                        print(f"Updated CODE {code}: UNCENSORED=66, COMMENT appended")
                else:
                    print(f"CODE {code}: Not found in database")
    
    except FileNotFoundError:
        print(f"File not found: {csvfile}")
        return 0, 0
    except Exception as e:
        print(f"Error: {str(e)}")
        return 0, 0
    
    if errors:
        print("\nErrors encountered:")
        for error in errors:
            print(f"  - {error}")
    
    session.commit()
    print(f"\nRecords read: {records_read}, Records updated: {records_updated}")
    return records_read, records_updated
```

### 4.6 Complete CLI Implementation

Update `src/jrip/cli.py` with full implementation:

```python
"""
jrip - CLI application for managing video database
"""

import click
from pathlib import Path
from sqlalchemy import func
from .database import get_session, Post, init_db
from .display import display_record, print_html
from .csv_importer import CSVImporter
from .update import update_scores, update_uncensored
from .utils import sanitize_filename, generate_timestamp, generate_html_filename

# Initialize database on module load
init_db()

@click.group()
def cli():
    """jrip - Video database management CLI"""
    pass

@cli.group()
def read():
    """Read data into the database"""
    pass

@read.command()
@click.argument('filename', type=click.Path(exists=True))
def csv(filename):
    """Read CSV file into the database"""
    importer = CSVImporter()
    added, skipped, errors = importer.import_csv(filename)
    
    if errors:
        click.echo(f"Import completed with {len(errors)} errors")
        for error in errors:
            click.echo(f"  - {error}")
    else:
        click.echo(f"Successfully imported {added} new entries")

@cli.group()
def update():
    """Update database records"""
    pass

@update.command()
@click.argument('csvfile', type=click.Path(exists=True))
def score(csvfile):
    """Update scores from CSV file"""
    session = get_session()
    try:
        records_read, records_changed = update_scores(session, csvfile)
        click.echo(f"Score update complete: {records_changed} of {records_read} records updated")
    finally:
        session.close()

@update.command()
@click.argument('csvfile', type=click.Path(exists=True))
def uncensored(csvfile):
    """Update uncensored field from CSV file"""
    session = get_session()
    try:
        records_read, records_updated = update_uncensored(session, csvfile)
        click.echo(f"Uncensored update complete: {records_updated} of {records_read} records updated")
    finally:
        session.close()

@cli.group()
def display():
    """Display records from the database"""
    pass

@display.command()
@click.argument('search_string')
@click.option('-p', '--print-html', is_flag=True, help='Print results to HTML file')
def actors(search_string, print_html):
    """Search actors using LIKE pattern"""
    session = get_session()
    try:
        # Search for actors using LIKE (case-insensitive)
        query = session.query(Post).filter(
            Post.actors.ilike(f'%{search_string}%')
        ).order_by(Post.rls_date.desc())
        
        results = query.all()
        
        if results:
            click.echo(f"Found {len(results)} record(s)")
            for record in results:
                display_record(record)
            
            if print_html:
                # Generate sanitized filename
                safe_name = sanitize_filename(search_string)
                htmlfile = generate_html_filename(prefix="jr", suffix=safe_name)
                print_html(results, htmlfile)
        else:
            click.echo("No records found")
    finally:
        session.close()

@display.command()
@click.argument('search_string')
def code(search_string):
    """Search by code using LIKE pattern"""
    session = get_session()
    try:
        query = session.query(Post).filter(
            Post.code.ilike(f'%{search_string}%')
        ).order_by(Post.rls_date.desc())
        
        results = query.all()
        
        if results:
            click.echo(f"Found {len(results)} record(s)")
            for record in results:
                display_record(record)
        else:
            click.echo("Not-found")
    finally:
        session.close()

@display.command()
@click.argument('nn', type=int)
@click.option('-p', '--print-html', is_flag=True, help='Print results to HTML file')
def last(nn, print_html):
    """Display last nn+1 records"""
    session = get_session()
    try:
        # Get count of records
        count = session.query(func.count(Post.id)).scalar()
        
        if count == 0:
            click.echo("No records in database")
            return
        
        # Get last nn+1 records (ID descending)
        offset = max(0, count - (nn + 1))
        query = session.query(Post).order_by(Post.id.desc()).offset(0).limit(nn + 1)
        
        results = query.all()
        
        if results:
            click.echo(f"Displaying last {len(results)} records (out of {count} total)")
            for record in results:
                display_record(record)
            
            if print_html and results:
                # Use the last record's ID in filename
                last_id = results[-1].id if results else 'last'
                htmlfile = f"jr_{last_id}.html"
                print_html(results, htmlfile)
        else:
            click.echo("No records found")
    finally:
        session.close()

if __name__ == '__main__':
    cli()
```

---

## 5. Testing the Application

### 5.1 Create Sample CSV

Create `data/sample.csv`:

```csv
ID|PAGE|POST_DATE|RLS_DATE|TITLE|COVER|DLINK|JAVLINK|CODE|UNCENSORED|SCORE|ACTORS|COMMENT
1|1|2024-01-01|2024-01-15|Sample Title 1|http://example.com/cover1.jpg|http://example.com/dl1|http://example.com/jav1|ABC123|0|8.5|Actor1, Actor2|Test comment
2|2|2024-01-02|2024-01-16|Sample Title 2|http://example.com/cover2.jpg|http://example.com/dl2|http://example.com/jav2|DEF456|1|7.0|Actor3, Actor4|Another comment
3|3|2024-01-03|2024-01-17|Sample Title 3|http://example.com/cover3.jpg|http://example.com/dl3|http://example.com/jav3|GHI789||9.0|Actor5|Test comment
```

### 5.2 Run Incremental Tests

```bash
# 1. Test database initialization
python -c "from jrip.database import init_db; init_db(); print('Database initialized')"

# 2. Test CSV import
uv run jrip read csv data/sample.csv

# 3. Test display commands
uv run jrip display actors "Actor"
uv run jrip display code "ABC"
uv run jrip display last 3

# 4. Test updates
# Create score update CSV
echo "ID|SCORE" > data/score_update.csv
echo "1|-1.0" >> data/score_update.csv
echo "2|2.0" >> data/score_update.csv

uv run jrip update score data/score_update.csv

# 5. Test HTML generation with -p flag
uv run jrip display actors "Actor" -p
uv run jrip display last 2 -p
```

### 5.3 Write Unit Tests

Create `tests/test_database.py`:

```python
"""
Unit tests for database operations
"""

import pytest
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from jrip.database import Base, Post, get_engine, init_db

@pytest.fixture
def test_session():
    """Create test database session"""
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    session = Session(engine)
    yield session
    session.close()

def test_post_creation(test_session):
    """Test creating a Post record"""
    post = Post(
        id=1,
        page=1,
        post_date='2024-01-01',
        rls_date='2024-01-15',
        title='Test Title',
        cover='http://example.com/cover.jpg',
        dlink='http://example.com/dl',
        javlink='http://example.com/jav',
        code='TEST123',
        uncensored=0,
        score=8.5,
        actors='Actor1, Actor2',
        comment='Test comment'
    )
    test_session.add(post)
    test_session.commit()
    
    retrieved = test_session.query(Post).filter(Post.id == 1).first()
    assert retrieved is not None
    assert retrieved.title == 'Test Title'
    assert retrieved.code == 'TEST123'
    assert retrieved.score == 8.5
```

Create `tests/test_csv_importer.py`:

```python
"""
Unit tests for CSV importer
"""

import pytest
import tempfile
from pathlib import Path
from jrip.csv_importer import CSVImporter
from jrip.database import Post, get_session

@pytest.fixture
def sample_csv():
    """Create sample CSV content"""
    return """ID|PAGE|POST_DATE|RLS_DATE|TITLE|COVER|DLINK|JAVLINK|CODE|UNCENSORED|SCORE|ACTORS|COMMENT
1|1|2024-01-01|2024-01-15|Test Title 1|http://example.com/cover1.jpg|http://example.com/dl1|http://example.com/jav1|ABC123|0|8.5|Actor1, Actor2|Test comment
2|2|2024-01-02|2024-01-16|Test Title 2|http://example.com/cover2.jpg|http://example.com/dl2|http://example.com/jav2|DEF456|1|7.0|Actor3, Actor4|Another comment
"""

@pytest.fixture
def temp_csv_file(sample_csv):
    """Create temporary CSV file"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(sample_csv)
        return Path(f.name)

def test_csv_import(temp_csv_file):
    """Test CSV import functionality"""
    importer = CSVImporter()
    added, skipped, errors = importer.import_csv(str(temp_csv_file))
    
    assert added == 2
    assert skipped == 0
    assert len(errors) == 0
```

---

## 6. Packaging and Distribution

### 6.1 Update pyproject.toml for Distribution

```toml
[project]
name = "jrip"
version = "0.1.0"
description = "CLI application for managing video database"
readme = "README.md"
authors = [{name = "Your Name", email = "your.email@example.com"}]
license = {text = "MIT"}
requires-python = ">=3.13"
classifiers = [
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.13",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
]
dependencies = [
    "click>=8.0.0",
    "sqlalchemy>=2.0.0",
    "python-dateutil>=2.8.0",
]

[project.scripts]
jrip = "jrip.cli:cli"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project.urls]
Homepage = "https://github.com/yourusername/jrip"
Repository = "https://github.com/yourusername/jrip"
Issues = "https://github.com/yourusername/jrip/issues"

[tool.hatch.build.targets.wheel]
packages = ["src/jrip"]

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-cov>=5.0.0",
    "black>=24.0.0",
    "flake8>=7.0.0",
    "mypy>=1.0.0",
]
```

### 6.2 Create README.md

```markdown
# jrip - Video Database CLI

A command-line application for managing a video database using SQLite and SQLAlchemy.

## Features

- **CSV Import**: Import records from pipe-delimited CSV files
- **Display Records**: Search by actors, code, or view latest entries
- **Update Operations**: Update scores and uncensored fields
- **HTML Export**: Generate formatted HTML reports of database entries

## Installation

### Using pip

```bash
pip install jrip
```

### Development Installation

```bash
git clone https://github.com/yourusername/jrip
cd jrip
uv sync
```

## Usage

### Import CSV

```bash
jrip read csv data.csv
```

### Display Records

```bash
# Search by actor
jrip display actors "actor-name"

# Search by code
jrip display code "ABC123"

# Display last 10 records
jrip display last 10

# Generate HTML report
jrip display actors "actor-name" -p
```

### Update Records

```bash
# Update scores from CSV
jrip update score scores.csv

# Update uncensored field
jrip update uncensored codes.csv
```

## Database Location

- Database: `~/.jrip/javrip.db`
- HTML reports: Generated in current directory as `jr_*.html`

## CSV Format

CSV files use pipe (|) delimiter with the following columns: