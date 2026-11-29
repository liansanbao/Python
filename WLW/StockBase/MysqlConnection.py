# _*_ coding: utf-8 _*_
# @Time : 2025/7/24 星期四 23:29
# @Author : 韦丽
# @Version: V 1.0
# @File : MysqlConnection.py
# @desc :
import os
import platform
import sys
import json

from WLW.Tools.AppPaths import installRoot, configPath
from WLW.Tools.LoggingEx import logger

# import pymysql

if platform.system() == 'Windows':
    import MySQLdb
elif platform.system() == 'Linux':
    import mysql.connector


def _read_db_config():
    """按“安装根目录 → 当前工作目录 → 打包目录”的顺序查找配置文件"""
    candidates = [
        os.path.join(installRoot(), '_internal', 'config', 'db_config.json'),
        os.path.join(os.path.dirname(configPath()), 'db_config.json'),
        os.path.join(os.getcwd(), '_internal', 'config', 'db_config.json'),
        os.path.join(getattr(sys, '_MEIPASS', ''), 'config', 'db_config.json'),
        os.environ.get('WLW_DB_CONFIG', ''),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                return json.load(f)
    logger.error('未找到 db_config.json，数据库连接不可用')
    return {}


config = _read_db_config()


# 创建db连接
def connect_to_mysql(dbname: str = None):
    """dbname 为空时使用配置文件中的库名"""
    connection = None
    database = dbname or config.get('database', {}).get('dbname')
    try:
        if platform.system() == 'Windows':
            connection = MySQLdb.connect(
                host=config['database']['Host'],
                user=config['database']['User'],
                password=config['database']['Password'],
                database=database
            )
        elif platform.system() == 'Linux':
            connection = mysql.connector.connect(
                host=config['database']['Host'],
                user=config['database']['User'],
                password=config['database']['Password'],
                database=database
            )
        else:
            logger.error(f'不支持的平台: {platform.system()}')
            return None
    except Exception as err:
        logger.error(f'MySQL连接失败(库={database}): {err}')
        return None

    return connection

# 创建数据库
def create_database(curson, database_name):
    try:
        curson.execute(f'CREATE DATABASE {database_name}')
        print(f'数据库 {database_name} 创建成功')
    except Exception as err:
        print(f'连接错误：{err}')

# 表创建
def create_table(cursor, tableSql):
    try:
        cursor.execute(tableSql)
        print(f'表 {tableSql} 创建成功')
    except Exception as err:
        print(f'表创建错误：{err}')

# 数据插入(1条)
def insert_data(cursor, insertSql, data):
    try:
        cursor.execute(insertSql, data)
        print(f'{cursor.rowcount}件数据插入成功')
    except Exception as err:
        print(f'{cursor.rowcount}件数据插入：{err}')

# 数据插入(多条)
def insert_data_list(cursor, insertSql, data_list):
    try:
        print(f'insertSql: {insertSql}')
        cursor.executemany(insertSql, data_list)
        print(f'{cursor.rowcount}件数据插入成功')
    except Exception as err:
        print(f'{cursor.rowcount}件数据插入错误：{err}')

# 无条件查询
def select_data(cursor, selectSql, params=None):
    try:
        if params:
            cursor.execute(selectSql, params)
        else:
            cursor.execute(selectSql)
        return cursor.fetchall()
    except Exception as err:
        logger.error(f'查询数据错误: {err}，SQL={selectSql}')
        raise

# 条件查询
def select_data_with_condition(cursor, selectSql, params=None):
    return select_data(cursor, selectSql, params)

# 条件更新
def update_data_with_condition(cursor, updateSql):
    try:
        return cursor.execute(updateSql)
    except Exception as err:
        logger.error(f'数据更新错误: {err}，SQL={updateSql}')
        return 0

# 条件更新
def delete_data_with_condition(cursor, deleteSql, tableName):
    try:
        rowcount = cursor.execute(deleteSql)
        logger.info(f'表{tableName}有{cursor.rowcount}件数据删除成功')
        return rowcount
    except Exception as err:
        logger.error(f'表{tableName}删除错误: {err}，SQL={deleteSql}')
        return 0

def mysqlConnection():
    return connect_to_mysql()

if __name__ == '__main__':
    connect = mysqlConnection()
    print(connect)
    if connect:
        connect.close()
