import os
import json
import sec
import pandas as pd




df = pd.read_csv("sec_filling_batch1.csv",dtype=str).fillna('').drop_duplicates(subset='accessionNumber')
exist_cik_list1 = list(df['cik'].unique())

df2 = pd.read_csv("cik_forms/cik_forms.csv",dtype=str).fillna('').drop_duplicates(subset='accessionNumber')
exist_cik_list2 = list(df['cik'].unique())

exist_cik_list = exist_cik_list1 + exist_cik_list2

print("Existing cik :", len(exist_cik_list))

# with open("sample_ciks.txt", "r") as f:
#     cik_lines = f.readlines()

df_13f = pd.read_csv("form_13f_performance.csv", dtype=str)

cik_raw = list(df_13f['Filer CIK'].unique())
uniq_cik = [i.zfill(10) for i in cik_raw]

# sample_ciks = [i.strip() for i in cik_lines]


for cik in uniq_cik[500:1000]:
    if cik not in exist_cik_list:
        print("Process CIK :", cik)
        process_cik = sec.ProcessCIK(cik)
        process_cik.run()
        # df = pd.read_csv("cik_forms/cik_forms.csv",dtype=str).fillna('').drop_duplicates(subset='accessionNumber')
        # exist_cik_list = list(df['cik'].unique())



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