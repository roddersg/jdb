# jdb sub commands
# called from jdb.py using deffered subcommands

import click

# from .cmds.actor import execute as actor_execute
from .cmds.add import execute as add_execute
from .cmds.status import execute as status_execute
from .cmds.update import execute as update_execute
from .strutils import strlimit


# TODO: fix strlimit to using fstrings
@click.command(name="status", help="Show database status.")
@click.option("-v", "--verbose", is_flag=True, help="Enable verbose output.")
def status(verbose: bool) -> None:
    """Database status."""
    # click.echo("Database status.")
    result = status_execute(verbose=verbose)
    # generate result string
    s = f"Total records: {result['count']}\n"
    last = result["last_record"]
    if last:
        s += f"Last record ID={last.id}  PAGE={last.page}  POST_DATE={last.post_date}\n"
        s += f"{strlimit(last.title,70)}\n"
    click.echo(s)



@click.command(name="add", help="Add csv file of records to the database.")
@click.argument(
    "csv_file", 
    type=click.Path(exists=True, 
    file_okay=True, 
    readable=True),
)
def add(csv_file: str) -> None:
    """Add csv file of records to the database."""
    click.echo(f"Adding records from '{csv_file}' to the database.")
    result = add_execute(csv_file)
    # generate result string
    added = result["added"]
    skipped = result["skipped"]
    s = f"Records Added  : {added}\n"
    s += f"Records Skipped: {skipped}\n"
    last = result["last_record"]
    if last:
        s += f'Last record ID={last["id"]}  PAGE={last["page"]}  POST_DATE={last["post_date"]}\n'
        s += f'{strlimit(last["title"],70)}\n'
    else:
        s += f'No records added.'
    click.echo(s)


@click.command(name="update")
@click.argument(
    "code_file", 
    type=click.Path(exists=True, file_okay=True, readable=True),
    default="updates.txt",
    help="Updates records from a text file (def: updates.txt) of CODE."
    )
def update(code_file) -> None:
    """Updates records in the database."""
    click.echo(f"Updates records from '{code_file}' to the database.")
    result = update_execute(code_file)
    for row in result:
        click.echo(row)

# Take out because of search.py
# @click.command(name="actor")
# @click.argument(
#     "actor_name",
#     type=click.STRING,
#     help="Search database for actor LIKE actor_name"
# )
# def actor(actor_name: str) -> None:
#     """
#     Searches database for actor LIKE actor_name.

#     Search is case-insensitive and can use wildcards ('%')
#     """
#     click.echo(f"Searches database for actor Like '{actor_name}'")
#     actor_execute(actor_name)
