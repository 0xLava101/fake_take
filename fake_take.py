# fake_take.py (entry point)

from rich.traceback import install

from utils.argument_parser import ArgsParser
from modules.core.faketake import FakeTake

install(show_locals=False,extra_lines=0)

if __name__ == '__main__' : 
    args = ArgsParser().get_args()
    FakeTake(args).run()