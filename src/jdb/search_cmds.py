""" Search sub-commands """

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import click
from sqlmodel import select

from .config import ensure_db_exists
from .database import get_engine, get_session, init_db
from .javdb_model import Post
from .output import brief_print, html_print, verbose_print

if TYPE_CHECKING:
    from sqlalchemy import Select


# ---------------------------------------------------------------
# Shared options for search commands
# ---------------------------------------------------------------
def search_options(fn):
    """Attach --uncen, --limit, --html, --verbose, --sort"""
    # NOTE: decorators apply bottom-up, so the option closes to the fn
    # ends up "leftmost" to '--help'.  Order below is display order.

    # sort choice only [rls, code] not included: None
    fn = click.option(
        "--sort",
        type=click.Choice(["rls", "code"], case_sensitive=False),
        help="Sort results by the given field.",
    )(fn)
    # if flag then verbose mode activated
    fn = click.option(
        "-v", "--verbose",
        is_flag=True,
        default=False,
        help="Enable verbose output.",
    )(fn)
    # html if provided, must have Path, else output.html
    fn = click.option(
        "--html",
        "html_path",
        type=click.Path(dir_okay=False, writable=True, path_type=Path),
        is_flag = False,
        flag_value = "output.html",
        default = None,
        help="Write results to a HTML file [default: None].",
    )(fn)
    # limit not present=None, --limit "" 10, --limit int where int .= 5
    fn = click.option(
        "--limit",
        type=click.IntRange(min=5),
        is_flag = False,
        flag_value=10,
        default=None,
        help="Limit the number of results returned.",
    )(fn)
    # uncensored code, 0=all, 1=unc, 66=down
    fn = click.option(
        "--uncen",
        type=click.Choice([0, 1, 66, 99]), 
        is_flag = False,
        flag_value = 1,
        default = 1,
        show_default=True,
        help="Filter results by uncen code. [0:all,1:unc,66=down,99:other]",
    )(fn)
    return fn


# show the options in the query string (for checking only)
def _show_options(query: str,
    uncen: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Print out options as check."""
    s = "Options ------------------------------------\n"
    s += f"{query     = }\n"
    s += f"{uncen     = }\n"
    s += f"{html_path = }\n"
    s += f"{limit     = }\n"
    s += f"{verbose   = }\n"
    s += f"{sort      = }\n"
    click.echo(s)

# ----------------------------------------------------------------------------
# stmt modifiers
# ----------------------------------------------------------------------------

def apply_uncen_filter(stmt: Select[tuple[Post]], uncen: int) -> Select[tuple[Post]]:
    """Add uncensored filter when uncen != 0."""
    if uncen != 0:
        stmt = stmt.where(Post.uncensored == uncen)
    # else
    # omit filter if 0, i.e. show everything
    return stmt


def apply_sort(stmt: Select[tuple[Post]], sort: str | None) -> Select[tuple[Post]]:
    """Apply sort option, default to id descending i.e. newest"""
    if sort == "rls":
        stmt = stmt.order_by(Post.rls_date.desc())
    elif sort == "code":
        stmt = stmt.order_by(Post.code)
    else:
        pass
    # finally, id
    stmt = stmt.order_by(Post.id.desc())
    return stmt


def apply_limit(stmt: Select[tuple[Post]], limit: int | None) -> Select[tuple[Post]]:
    """Apply LIMIT if provided"""
    if limit:
        stmt = stmt.limit(limit)
    return stmt

# End of stmt modifiers ------------------------------------------------------


# ----------------------------------------------------------------------------
# Search and its sub-commands
# ----------------------------------------------------------------------------

@click.group(name="search")
def search() -> None:
    """Search has sub-commands using different criteria."""
    pass



# Search by code ------------------------------------------------------------
@search.command(name="code")
@click.argument("query")
@search_options
def search_code(
    query: str,
    uncen: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search by code."""
    _show_options(query, uncen, limit, html_path, verbose, sort)

    # prepare the database
    init_db()
    ensure_db_exists()
    engine = get_engine()
    with get_session(engine) as session:
        # create search stmt
        code_str = f"%{query.strip().lower()}%"
        stmt = select(Post).where(Post.code.like(code_str))

        # reusable options
        stmt = apply_uncen_filter(stmt, uncen)
        stmt = apply_sort(stmt,sort)
        stmt = apply_limit(stmt, limit)
        # display SQL statement for checking
        click.echo(stmt.compile(compile_kwargs={"literal_binds": True}))

        results = session.exec(stmt).all()

    # output options
    if len(results):
        # output options
        if html_path is not None:
            # output to a html file
            html_print(results, html_path)
        elif verbose:
            verbose_print(results)
        else:
            brief_print(results)
    else:
        click.echo("No records found.")


# Search by actor ------------------------------------------------------------
@search.command(name="actor")
@click.argument("query")
@search_options
def search_actor(
    query: str,
    uncen: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search by actor."""
    _show_options(query, uncen, limit, html_path, verbose, sort)

    # prepare the database
    init_db()
    ensure_db_exists()
    engine = get_engine()
    with get_session(engine) as session:
        # create search stmt
        actor_str = f"%{query.strip().lower()}%"
        stmt = select(Post).where(Post.actors.like(actor_str))

        # reusable options
        stmt = apply_uncen_filter(stmt, uncen)
        stmt = apply_sort(stmt, sort)
        stmt = apply_limit(stmt, limit)
        # display SQL statement for checking
        click.echo(stmt.compile(compile_kwargs={"literal_binds": True}))

        results = session.exec(stmt).all()

    # output options
    if len(results):
        # output options
        if html_path is not None:
            # output to a html file
            html_print(results, html_path)
        elif verbose:
            verbose_print(results)
        else:
            brief_print(results)
    else:
        click.echo("No records found.")


# Search by post_date --------------------------------------------------------
@search.command(name="posted")
@click.argument("query")
@search_options
def search_posted(
    query: str,
    uncen: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search by Post_date."""
    _show_options(query, uncen, limit, html_path, verbose, sort)

    # prepare the database
    init_db()
    ensure_db_exists()
    engine = get_engine()
    with get_session(engine) as session:
        # create search stmt
        pd_str = f"%{query.strip().lower()}%"
        stmt = select(Post).where(Post.post_date.like(pd_str))

        # reusable options
        stmt = apply_uncen_filter(stmt, uncen)
        stmt = apply_sort(stmt, sort)
        stmt = apply_limit(stmt, limit)
        # display SQL statement for checking
        click.echo(stmt.compile(compile_kwargs={"literal_binds": True}))

        results = session.exec(stmt).all()

    # output options
    if len(results):
        # output options
        if html_path is not None:
            # output to a html file
            html_print(results, html_path)
        elif verbose:
            verbose_print(results)
        else:
            brief_print(results)
    else:
        click.echo("No records found.")


# Search by title --------------------------------------------------------
@search.command(name="title")
@click.argument("query")
@search_options
def search_posted(
    query: str,
    uncen: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search by Post_date."""
    _show_options(query, uncen, limit, html_path, verbose, sort)

    # prepare the database
    init_db()
    ensure_db_exists()
    engine = get_engine()
    with get_session(engine) as session:
        # create search stmt
        t_str = f"%{query.strip().lower()}%"
        stmt = select(Post).where(Post.title.like(t_str))

        # reusable options
        stmt = apply_uncen_filter(stmt, uncen)
        stmt = apply_sort(stmt, sort)
        stmt = apply_limit(stmt, limit)
        # display SQL statement for checking
        click.echo(stmt.compile(compile_kwargs={"literal_binds": True}))

        results = session.exec(stmt).all()

    # output options
    if len(results):
        # output options
        if html_path is not None:
            # output to a html file
            html_print(results, html_path)
        elif verbose:
            verbose_print(results)
        else:
            brief_print(results)
    else:
        click.echo("No records found.")
