## JDB 2026-11-27

Notes on how this project is created.

Ref: [RealPython working with click](https://realpython.com/python-click/)

**jdb** is a click cli to add, update and provide status of the JAVRIP database.

Execute using `uv run jdb` or `jdb`

```bash
Usage: jdb [OPTIONS] COMMAND [ARGS]...

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  add     Add csv file of records to the database.
  status  Show database status.
  update  Updates records in the database.
```

## Project structure

<pre>
project_folderu (jbd2)
├── src
│   └── jdb
│       ├── cmds
│       │   ├── __init__.py
│       │   └── add.py
│       │   └── status.py
│       ├── __init__.py
│       ├── commands.py
│       ├── config.py
│       ├── csv_parser.py
│       ├── database.py
│       ├── javdb_model.py
│       ├── main.py
│       └── strutils.py
├── _main.py
├── pyproject.toml
├── README.md
└── uv.lock
</pre>

## `pyproject.toml`

```bash
[project]
name = "jdb"
version = "2.1.0"
description = "JAVRIP database add, update and status operations"
readme = "README.md"
# python version required
requires-python = ">=3.13"
# library dependencies
dependencies = [
    "click>=8.5.1",
    "sqlmodel>=0.0.50",
]

# uv sync will create the execuable jdb
# The executable is called `jdb`
# The code can be found in location `/src/jdb' in the module main.py
# and entry function is cli().
[project.scripts]
jdb = "jdb.main:cli"

[build-system]
requires = ["uv_build>=0.13.9,<0.14"]
build-backend = "uv_build"
```

Key points to remember:

- `[project.scripts]` is the bridge between "Python function" and "terminal command". 
- What you write is `command-name = "module:function"`, 
  and after installation the system generates an executable script, which is essentially equivalent to `import module; sys.exit(module.function())`.



## files

Found in src/jdb/

- `main.py`
  This is the entry point of the app through the function cli()

- `commands.py`
  These are the click commands, one function for each operation:
  - `status` show the status of the database
  - `add` adds records using a csv file
  - `update` updates the UNCENSORED field 66=downloaded

- `search_cmds.py`
  Search has sub-commands to allow seacrhing different fields.  It has a common
  option pool and allows output to the terminal or html file.  The sub-commands are:

  - CODE : search CODE using LIKE 'keyword'
  - ACTOR : search ACTOR using LIKE 'keyword'
  - TITLE ; search TITLE using LIKE 'keyword'
  - POSTED : search POST_DATE using LIKE 'keyword'

  The default search options are:
  - UNCEN allows filtering to be 0=all, 1=available (default), 66=downloaded

  The output is ordered by ID (descending) which displays the newest posts first.  You
  can change the order using
  - RLS order by release date descending
  - CODE order by code
  
  The output is always displayed on the terminal, however you can create a HTML file or control the type of output using options
  - HTML create html file (default: output.html) in current folder.
  - VERBOSE have a verbose output similar to HTML on the terminal
  - the default is a summary output

  You can limit the amout of records displayed.  The default is to show all records that match.
  - LIMIT number of records to be displayed.

- `output.py`
  Holds the output functions for terminal (brief, verbose) or file (html) generation.

- `csv_parser.py`
  Parses the CSV_file and adds new records to the db.  Duplicate records based on ID are not added.

- `update.py`
  Reads a text file holding the CODE and updates the UNCENSORED field to 66 (indicating downloaded).  All matching Posts with similar CODE values are updated if the UNCENSORED field does not match.

### Support modules

- `config.py`
  Holds the physical location where the database is located.  This is hard
  coded into the program.  

- `database.py`
  functions to create and access the database

- `jav_models.py`
  The SQLModel class defining the table in the javrip.db








- `strutils.py` (not required)
  String utilities used to aid in scripting.


