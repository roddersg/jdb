"""Output functions for search results."""

from collections.abc import Sequence
from pathlib import Path

import click

# from sqlmodel import select, column
# from jdb.config import ensure_db_exists
# from jdb.database import get_engine, get_session, init_db
from jdb.javdb_model import Post


def verbose_print(results: Sequence[Post]) -> None:
    """Generate a verbose print for each row object."""
    total = len(results)
    for i, row in enumerate(results):
        s = f"Record: {i}/{total}\n"
        s += f"ID:{row.id}  PAGE:{row.page}  RLS_DATE:{row.rls_date}  "
        s += f"POST_DATE:{row.post_date}  UNC:{row.uncensored}  SCORE:{row.score}\n"
        s += f"COVER: {row.cover}\n"
        s += f"DLINK: {row.dlink}\n"
        s += f"{row.title}\n"
        s += f"{row.actors}\n"
        click.echo(s)


def brief_print(results: Sequence[Post]) -> None:
    """Generate a brief string for row objects."""
    click.echo(f"Displaying {len(results)} records.")
    # "----+----1----+----2----+----3----+----4----+----5----+----6----+----7"
    click.echo("ID        POST        RLS         CODE        ST  ACTORS")
    click.echo(
        "--------------------------------------------------------------------------------"
    )
    for cnt, row in enumerate(results, start=1):
        s = f"{row.id}  {row.post_date:.10}  {row.rls_date:.10}  {row.code:<10.10}  "
        s += f"{row.uncensored:2}  {row.actors:<30.30}"
        click.echo(s)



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


def html_print(results: Sequence[Post], html_path: Path) -> None:
    """
    Generate a html file of search results.

    HTML file is generated in the current working directory.
    """
    # check and expand html_path
    if html_path.suffix == '' or html_path.suffix != ".html":
        html_path = html_path.with_suffix(".html")
    # fix path for ~ and links
    html_path = html_path.expanduser().resolve()
    click.echo(f"Writing results to {html_path}.")

    total = len(results)
    # with open(htmlfile, "w", encoding="utf-8") as f:
    with open(str(html_path), "w", encoding="utf-8") as f:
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


