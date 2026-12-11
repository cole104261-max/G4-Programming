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
    if type(raw_data[i]) == bool:
        Bool_data.append(raw_data[i])
    if type(raw_data[i]) == int:
        Int_data.append(float(raw_data[i]))
    if type(raw_data[i]) == float:
        Int_data.append(raw_data[i])
    if type(raw_data[i]) == str:
        Str_data.append(raw_data[i])



print(Bool_data)
print(Int_data)
print(Str_data)