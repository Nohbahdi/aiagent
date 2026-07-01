import os
from functions.get_files_info import get_files_info

'''
print(get_files_info("calculator", "."))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
print(get_files_info("calculator", "main.py"))
'''

print(f"Results for current directory:\n{get_files_info("calculator", ".")}")
print(f"Results for 'pkg' directory:\n{get_files_info("calculator", "pkg")}")
print(f"Results for '/bin' directory:\n{get_files_info("calculator", "/bin")}")
print(f"Results for '../' directory:\n{get_files_info("calculator", "../")}")