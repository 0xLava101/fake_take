# utils/console_manager.py

import os

from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme
from rich.prompt import Prompt
from rich.text import Text

tool_theme = Theme({
    'info'    : 'blue',
    'succes'  : 'bright_green',
    'warnn'   : 'yellow',
    'error'   : 'red'
})

class ConsoleManager:
    _instance = None
    def __new__(cls):
        if cls._instance is None : 
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False

        return cls._instance

    def __init__(self):
        if self._initialized : 
            return
        
        self.console = Console(theme=tool_theme)
        self._initialized = True
    
    def print_logo(self):
        logo = r""" 
[bright_yellow]╔═╗┌─┐┬┌─┌─┐ ╔╦╗┌─┐┬┌─┌─┐[/]
[bright_red]╠╣ ├─┤├┴┐├┤   ║ ├─┤├┴┐├┤ [/]
[dark_orange]╚  ┴ ┴┴ ┴└─┘  ╩ ┴ ┴┴ ┴└─┘[/]
   Coded By [b bright_red]0xLava[/] :fire:
"""
        cam_icon = """ 
 _n_|_|_,_
|===.-.===|
|  ((_))  |
'==='-'==='
"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.console.print(logo,justify="center")
        self.console.print(Text(cam_icon),justify="center",style="bright_red")
    
    def print_message(self,type,msg,start='',end='\n'):
        msg_types = {
            'error'  : 'ERROR',
            'info'   : '*',
            'succes' : '+',
            'warnn'  : 'WARNN'
        }
        
        symbol = msg_types[type]
        self.console.print(f"{start}[[{type}]{symbol}[/]] [b]{msg}[/]{end}")


    def print_profile_data(self , profile):
        profile_data = f"\n[b]Profile Name : [/] '[i]{profile.ProfileName}[/]'\n\n" 

        if profile.ProfileDescription is not None: 
            profile_data += f"[b]Description : [/] [i]{profile.ProfileDescription}[/]\n"
        else :
            profile_data += "[b]There Is No Description [/]\n"

        data_panel = Panel(profile_data,title="Profile Data",border_style="dark_orange")
        
        self.console.print(data_panel,justify="center")

    def get_accept(self,quastion) -> bool:
        answer = Prompt.ask(
            rf"{quastion} \[y/n] ", 
            choices=['y','n',''], 
            default="y",
            show_default=False,
            show_choices=False
        )
        return answer == 'y'