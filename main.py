import os
import json
import sec





with open("sample_ciks.txt", "r") as f:
    cik_lines = f.readlines()

sample_ciks = [i.strip() for i in cik_lines]


print(f"this {sample_ciks[0]}")

test_cik_list = sample_ciks[:2] + ["0000914976"]

for cik in test_cik_list:
    process_cik = sec.ProcessCIK(cik)
    process_cik.run()

# cik_list = ['0000846222',
#  '0000914976',
#  '0000945631',
#  '0000949615',
#  '0001112520',
#  '0001113000',
#  '0001115373',
#  '0001317588',
#  '0001336528',
#  '0001410833',
#  '0001546531']
# for cik in cik_list:
# process_cik = sec.ProcessCIK("0000914976")
# process_cik.run()