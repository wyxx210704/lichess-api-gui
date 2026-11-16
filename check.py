from subprocess import run,DEVNULL
from json import loads
from sys import executable
from check_dir import check_dir
    
try:
    from rich import print
    from rich.prompt import Confirm
    from rich.markdown import Markdown
except ModuleNotFoundError:
    print('正在初始化运行环境检查工具')

    result = run(
        [executable,'-m','pip','install','rich'],
        stderr=open('stderr_init_check_file.txt','w',encoding='utf-8'),
        stdout=DEVNULL,
    )
    
    if result.returncode != 0:
        print('\x1b[31m初始化运行环境检查工具的时候发生报错')
        print('详细报错信息请看stderr_init_check_file.txt文件\x1b[0m')
        exit(1)

    from rich import print
    from rich.prompt import Confirm
    from rich.markdown import Markdown

check_dir()
print(Markdown(r'''
# 运行环境检查工具
> 该程序会自动对当前环境进行检查
> 是否满足当前项目的要求

## 需要的库
- `PyQt6`
- `python-chess`
- `berserk`
- `pyqt6-webengine`

不能有`simplejson`库，因为它会出现报错，[具体报错内容请进入这个链接](https://wyxx210704.github.io/lichess-api-gui/faq.html)

这是因为`simplejson`的`JSONDecoder`兼容性问题，而`requests`只要检测到`simplejson`那么他就会重定向到`simplejson`
所以建议不要安装`simplejson`

---
'''))

print('[#00ffff]正在检查已有的库[/]')
unfinished:list[str] = []
packages:list[str] = [pkg['name'] for pkg in loads(run(
    [executable,'-m','pip','list','--format=json'],
    capture_output=True,
    text=True,
).stdout)]
print('[#00ffff]检查完成[/]')

def run_pip(args:list[str]):
    final_args = [executable,'-m','pip'] + args
    file_name = 'stderr_pip_' + '_'.join(args[:2]) + '.txt'#取前两个参数

    result = run(
        final_args,
        stderr=open(file_name,'w',encoding='utf-8'),
    )

    if result.returncode != 0:
        unfinished.append('运行' + ' '.join(final_args) + '的时候发生报错')
        print('[red]运行' + ' '.join(final_args) + '的时候发生报错[/]')
        print('[green]详细报错信息请看' + file_name + '文件[/]')

for package in [
    'PyQt6',
    'python-chess',
    'berserk',
    'PyQt6-WebEngine']:
    if not (package in packages):
        if Confirm.ask(f'[#ffff00]检测到你未安装{package}，是否安装[/]'):
            run_pip(['install',package])
        else:unfinished.append('安装' + package)

if 'simplejson' in packages:
    if Confirm.ask(f'[#ffff00]检测到你未卸载simplejson，是否卸载[/]'):
        run_pip(['uninstall','simplejson','-y'])
    else:unfinished.append('卸载simplejson')

if unfinished == []:
    print('[green]你的环境已经准备好，可以完整运行该项目[/]')
    if Confirm.ask('是否直接运行项目'):
        from main import main
        main()
else:print(('[red]你还有以下事情没做：' + '、'.join(unfinished) + '，请根据前面的文档手动检查你的环境'))