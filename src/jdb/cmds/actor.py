""" Searches database for actor_name."""

from typing import Sequence

import click
from sqlmodel import select, column

from jdb.config import ensure_db_exists
from jdb.database import get_engine, get_session, init_db
from jdb.javdb_model import Post


# Helper functions -----------------------------------------------------------
def _verbose_print(results: Sequence[Post]) -> None:
    """Generate a verbose string for a row object."""
    total = len(results)
    for i,row in enumerate(results):
        s = f"ID:{row.id}  PAGE:{row.page}  RLS_DATE:{row.rls_date}  "
        s+= f"POST_DATE:{row.post_date}  UNC:{row.uncensored}  SCORE:{row.score}\n"
        s += f"COVER: {row.cover}\n"
        s += f"DLINK: {row.dlink}\n"
        s += f"{row.title}\n"
        s += f"{row.actors}\n"
        click.echo(s)


def _brief_print(results: Sequence[Post], limit=10) -> None:
    """Generate a brief string for row objects."""
    # "----+----1----+----2----+----3----+----4----+----5----+----6----+----7"
    click.echo("ID        POST        RLS        CODE        ACTORS")
    click.echo("--------------------------------------------------------------------------------")
    for cnt, row in enumerate(results, start=1):
        s = f"{row.id}  {row.post_date:.10}  {row.rls_date:.10}  {row.code:<10.10}  {row.actors:<30.30}"
        click.echo(s)
        if cnt >= limit:
            click.echo(f"Stopping after {limit} records.")
            break


def _html_header() -> str:
    """Returns the HTML header."""
    return """
<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Source+Code+Pro:ital,wght@0,200..900;1,200..900&display=swap" rel="stylesheet">
    <title>Search results</title>
    <style>
        body { font-family: 'Source Code Pro'; font-size: 16px; background-color:black;color:lightgreen;}
        .mark_red { color: red; }
        .mark_lg { color: lightgrey }
        a { color: lightgrey; }
        .select :: selection { background-color: lightgrey; color: blue; }
    </style>
</head>
    """

# TODO: fix filename to reflact the search term, and make it safe for filesystem

def _html_print(results: Sequence[Post], htmlfile: str) -> None:
    """
    Generate a html file of search results.

    HTML file is generated in the current working directory.
    """
    total = len(results)
    with open(htmlfile, "w", encoding="utf-8") as f:
        f.write(_html_header())
        f.write("<body class='select'>\n")
        f.write("<p>\n")
        for i, p in enumerate(results, start=1):
            f.write(f"<p>Post {i}/{total}<br>\n")
            s = f"ID:<span class='mark_lg'>{p.id}</span>"
            s += f" POSTED:<span class='mark_lg'>{p.post_date:<10.10}</span>"
            s += " RLS:"

            yr = int(f"{p.rls_date:0.4}")
            if yr >= 2024:
                s += f"<span class='mark_red'>{p.rls_date}</span>"
            else:
                s += f"<span class='mark_lg'>{p.rls_date}</span>"

            s += f" UNC:<span class='mark_lg'>{p.uncensored}</span>"
            s += " SCORE:"
            if p.score and float(p.score) >= 8.0:
                s += f"<span class='mark_red'>{p.score}</span>"
            else:
                s += f"<span class='mark_lg'>{p.score}</span>"
            s += "<br>\n"
            f.write(s)
            f.write(f"{p.title}<br>\n")
            f.write(f"{p.actors}<br>\n")
            s = f"<a href='{p.dlink}' target='_blank'>{p.dlink}</a><br>\n"
            f.write(f"{s}\n")
            s = f"<a href='{p.cover}' target='_blank'>{p.cover}</a><br>\n"
            f.write(f"{s}<br>\n")
            f.write("</p>\n")
        f.write("</body>\n")
        f.write("</html>\n")

# Helper functions (end) -----------------------------------------------------

def execute(actor_name:str) -> None:
    """
    Searches database for actor Like actor_name.

    Allows the use of wildcards ('%') and is case-insensitive.
    """
    ensure_db_exists()
    init_db()
    engine = get_engine()
    name = f"%{actor_name}%"
    with get_session(engine) as session:
        # .like case insensitive wildcards, .contains no wildcards
        stmt = select(Post).where(Post.actors.like(name))
        stmt = stmt.where(Post.uncensored == 1)
        stmt = stmt.order_by(Post.rls_date.desc())
        results: Sequence[Post] = session.exec(stmt).all()
    if results:
        click.echo(f"Found {len(results)} records for actor LIKE '{actor_name}'")
        # _verbose_print(results[0])
        # _brief_print(results, 5)
        # html output
        htmlfile = f"j_{actor_name.replace(' ', '_').lower()}.html"
        _html_print(results, htmlfile)
        click.echo(f"HTML output written to {htmlfile}")
    else:
        click.echo("No records found.")
