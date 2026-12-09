# jdb with deferred subcommands
# -- commands.py

from pathlib import Path
import click

from . import commands      # Import the commands from commands.py
from . import search_cmds   # search has sub-commands

@click.version_option("0.1.0", prog_name="jdb")

@click.group()
def cli():
    pass

# allows for deferred subcommands to be added from commands.py
cli.add_command(commands.add)
cli.add_command(commands.status)
cli.add_command(commands.update)
# cli.add_command(commands.actor)
cli.add_command(search_cmds.search)    # search sub-commands, stand-alone search.py


if __name__ == "__main__":
    cli()