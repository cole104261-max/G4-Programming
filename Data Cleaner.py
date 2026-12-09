"""
Filename: <Data_Cleaner.py>
Author: <Schuyler, Cole>
Created: <12/7/2026>
Instructor: Burgess
"""

raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]


Bool_data = []
Int_data = []
Str_data = []

for i in range(len(raw_data)):
    if type(raw_data)