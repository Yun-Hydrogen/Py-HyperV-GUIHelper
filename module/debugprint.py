from colorama import Fore,Style,Back
def goinfo(string:str):
    print(f"{Style.BRIGHT}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.WHITE}{Style.BRIGHT}[INFO]>{Style.RESET_ALL}" + Fore.LIGHTWHITE_EX + string + Style.RESET_ALL)
    
def gowarn(string:str):
    print(f"{Style.BRIGHT}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.YELLOW}{Style.BRIGHT}[WARN]>{Style.RESET_ALL}" + Fore.LIGHTYELLOW_EX + string + Style.RESET_ALL)
    
def goerror(string:str):
    print(f"{Style.BRIGHT}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.RED}{Style.BRIGHT}[ERROR]>{Style.RESET_ALL}" + Fore.LIGHTRED_EX + string + Style.RESET_ALL)