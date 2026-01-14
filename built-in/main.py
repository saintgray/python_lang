"""
python 제공 기본 built-in package 개요
"""

"""
1. file IO
"""
# open : open file
# args : encoding=string
readme_file = open("../README.md")

"""
2. sys - specific parameters and functions
    ㄴ stdin
      ㄴ readline
    ㄴ stdout
    ㄴ stderr
"""
from sys import stdin
x = stdin.readline() 
print(f"입력값 : {x}") # print : built-in functions (no need to be import)
