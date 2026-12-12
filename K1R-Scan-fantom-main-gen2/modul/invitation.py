from random import choice
from . import theme
from . import version

arts = [


    "\033[38;2;138;43;226m┌────────────────────────────────────────────────────────┐\n"
    "│  \033[38;2;255;69;0m>> \033[1m\033[38;2;224;176;255mK1R-Scan-fantom\033[0m\033[38;2;138;43;226m :: \033[38;2;255;165;0mEndless Network Scanner \033[38;2;255;69;0m<<\033[38;2;138;43;226m      │\n"
    "└────────────────────────────────────────────────────────┘\033[0m"

]


line = ['--','::','++','==','<>','~~','**','/\\','$$','##','──','><','[]','{}']


class invit():
    def __init__(self,atrs=arts,line=line):
        self.art = choice(atrs)
        self.line = choice(line)

    def __pos__(self) -> str:
        finall = f"""
{self.line*32}
{self.art}
{theme.PURPLE}
version:\tV{version.Version.VERSION} Gen 2! {theme.UNDERLINE}by k1rpit{theme.END}
Repository:\thttps://github.com/k1rpit/K1R-Scan-fantom
{theme.END}
{theme.RED}
{self.line*32}
        {theme.END}"""
        return finall

