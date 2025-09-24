from colorama import Fore,Style,Back

def goinfo(string:str):
    print(f"{Style.BRIGHT}{Fore.WHITE}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.WHITE}{Style.BRIGHT}{Fore.WHITE}[INFO]>{Style.RESET_ALL}" + Fore.LIGHTWHITE_EX + string + Style.RESET_ALL)
    
def gowarn(string:str):
    print(f"{Style.BRIGHT}{Fore.WHITE}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.YELLOW}{Style.BRIGHT}{Fore.WHITE}[WARN]>{Style.RESET_ALL}" + Fore.LIGHTYELLOW_EX + string + Style.RESET_ALL)
    
def goerror(string:str):
    print(f"{Style.BRIGHT}{Fore.WHITE}{Back.LIGHTBLUE_EX}[HVGUIHelper]{Style.RESET_ALL}" \
        + f"{Back.RED}{Style.BRIGHT}{Fore.WHITE}[ERROR]>{Style.RESET_ALL}" + Fore.LIGHTRED_EX + string + Style.RESET_ALL)

# 测试函数，用于验证HTML日志功能
def test_html_log():
    goinfo("这是一条信息日志")
    gowarn("这是一条警告日志")
    goerror("这是一条错误日志")