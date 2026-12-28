# -*- coding: utf-8 -*-
"""
Created on Mon Aug 29 17:00:20 2022

the script generates odd numbers < n
"""

n=int(input("inserire n   n=..."))
i=0
a=2*i+1
while a<n:
    print(a)
    i=i+1
    a=2*i+1