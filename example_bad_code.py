#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⚠️ 这是一个故意编写得很"坏"的模块，用于演示 Agent 的代码重构能力。
包含：长函数、硬编码敏感信息、未使用的导入、重复代码。
"""

import sys
import os
import time
import random

API_KEY = "sk-12345678-abcdefgh-this-is-hardcoded"  # ⚠️ 硬编码敏感信息

def process_user_data(user_input):
    """超长的单体函数，做了太多事情"""
    print("开始处理用户数据...")
    
    # 无效的输入验证（但代码很长）
    if not user_input:
        print("输入为空!")
        return None
    if not isinstance(user_input, dict):
        print("输入类型错误!")
        return None
    
    # 这里有很多重复的逻辑
    user_id = user_input.get("id")
    user_name = user_input.get("name")
    user_email = user_input.get("email")
    
    if user_id is None:
        print("缺少用户ID")
        return None
    if user_name is None:
        print("缺少用户名")
        user_name = "未知用户"
    if user_email is None:
        print("缺少邮箱，使用默认邮箱")
        user_email = "default@example.com"
    
    # 这一大段可以抽离为数据处理函数
    processed_id = str(user_id).zfill(6)
    processed_name = user_name.strip().title()
    processed_email = user_email.lower().strip()
    
    # 重复的更新逻辑（可以合并）
    user_dict = {
        "id": processed_id,
        "name": processed_name,
        "email": processed_email
    }
    
    # 模拟数据库存储
    print(f"保存用户: {user_dict}")
    
    # 又一段重复的验证逻辑
    if "admin" in processed_name.lower():
        print("这是管理员账户")
    if processed_email.endswith("@company.com"):
        print("这是公司邮箱")
        
    # 使用硬编码的 API Key
    print(f"使用密钥 {API_KEY} 进行外部调用...")
    
    # 多余的代码
    time.sleep(0.1)
    random_val = random.randint(1, 100)
    print(f"随机数: {random_val}")
    
    return user_dict

# 未使用的函数
def old_unused_function():
    print("这个函数没人用")

# 主入口
if __name__ == "__main__":
    test_data = {"id": 123, "name": "Alice Smith", "email": "alice@example.com"}
    result = process_user_data(test_data)
    print(f"最终结果: {result}")