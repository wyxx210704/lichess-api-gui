from os import getcwd
from os.path import dirname,abspath

def check_dir():
    #为啥这个文件要故意设在这里是因为它跟入口在同一个目录
    if abspath(getcwd()) != abspath(dirname(abspath(__file__))):
        print('\x1b[31m请在项目根目录运行\x1b[0m')
        exit(1)