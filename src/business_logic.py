from berserk import *
from berserk.exceptions import ResponseError
import sys
from PySide6.QtWidgets import *
from json import load,dump
from typing import Callable

from .tools import *
from .config_format import ConfigFormat
from .costants import CONFIG
from .app_basic import login_with_lichess
from .input_dialogs import UserCanceledError

def load_config_with_format() -> ConfigFormat:
    return load(open(
        CONFIG,
        'r',
        encoding='utf-8',
        errors='ignore',
    ))

def login_with_wizard():
    dialog = LoginDialog()

    if dialog.exec() == QDialog.DialogCode.Accepted:
        token = login_with_lichess(dialog.get_data()['scopes'])['access_token']

        config = load_config_with_format()
        config['auto_login']['enable'] = dialog.get_data()['auto_login']
        config['auto_login']['token'] = token
        
        dump(
            config,
            open(
                CONFIG,
                'w',
                encoding='utf-8',
                errors='ignore',
            ),
            ensure_ascii=False,
            indent=4,
        )

        try:
            client = Client(TokenSession(token))
            user_info = client.account.get()
        except ResponseError as error:
            show_api_error_dialog(
                error,
                '登录失败',
            )
            return login_with_wizard()
        except Exception as error:
            show_error_dialog(*get_error_details(error),'登录失败')
            return login_with_wizard()
        else:
            if ('title' in user_info) and (user_info['title'] == 'BOT'):is_bot = True
            else:is_bot = False
            return client,is_bot
    else:exit()

def login():
    try:
        auto_login = load_config_with_format()['auto_login']['enable']
    except ResponseError as error:
        auto_login = False
        show_api_error_dialog(
            error,
            '自动登录状态加载失败',
        )
    except Exception as error:
        auto_login = False
        show_error_dialog(*get_error_details(error),'自动登录状态加载失败')

    if auto_login:
        try:
            client = Client(TokenSession(load_config_with_format()['auto_login']['token']))
            user_info = client.account.get()
            
        except ResponseError as error:
            show_api_error_dialog(
                error,
                '自动登录失败',
            )
            return login_with_wizard()
        except Exception as error:
            show_error_dialog(*get_error_details(error),'自动登录失败')
            return login_with_wizard()
        else:
            if ('title' in user_info) and (user_info['title'] == 'BOT'):is_bot = True
            else:is_bot = False
            return client,is_bot
    else:return login_with_wizard()

def run_function(func:Callable):
    def wrapper():
        try:func()
        except UserCanceledError:
            QMessageBox.information(
                None,
                '消息',
                '用户取消操作',
            )
        except ResponseError as error:
            show_api_error_dialog(
                error,
                '调用API报错',
            )
        except Exception as error:show_error_dialog(*get_error_details(error),'调用API报错')
    return wrapper

def get_error_details(e: Exception) -> tuple[str, int, str, str]:
    """
    从异常对象中提取完整的报错信息
    
    参数:
        e: except捕获的异常对象
        
    返回:
        (文件名, 行号, 错误类型, 错误提示信息)
    """
    # 1. 获取错误类型（如 ZeroDivisionError）
    error_type = type(e).__name__
    
    # 2. 获取错误提示信息（如 "division by zero"）
    error_msg = str(e)
    
    # 3. 获取当前栈帧信息（文件路径 + 行号）
    exc_type, exc_value, exc_tb = sys.exc_info()
    
    if exc_tb is not None:
        # 获取报错发生的文件路径
        filename = exc_tb.tb_frame.f_code.co_filename
        # 获取报错发生的行号
        line_number = exc_tb.tb_lineno
    else:
        # 极端情况：没有栈帧信息时给默认值
        filename = "未知文件"
        line_number = -1
    
    return filename, line_number, error_type, error_msg

def show_error_dialog(filename:str, line_number:int, error_type:str, error_message:str, title:str,parent:QWidget|None=None):
    dialog = ErrorMessageBox(filename, line_number, error_type, error_message, title,parent)
    dialog.exec()

def show_api_error_dialog(error:ResponseError, title:str,parent:QWidget|None=None):
    dialog = ApiErrorMessageBox(error, title,parent)
    dialog.exec()

def generator_to_list(generator:Generator,parent:QWidget|None=None):
    dialog = GeneratorToListDialog(generator,parent)

    if dialog.exec() == QDialog.DialogCode.Accepted:
        return dialog.get_list()
    else:return ['用户取消了操作']