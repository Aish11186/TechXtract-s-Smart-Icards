import openpyxl

wb = openpyxl.load_workbook('techxtract_all_members_only.xlsx')
for sheetname in wb.sheetnames:
    sheet = wb[sheetname]
    print(f"--- Sheet: {sheetname} ---")
    for i, r in enumerate(sheet.iter_rows(values_only=True)):
        # print if mentor or previous
        r_str = " | ".join(str(x) for x in r if x is not None)
        if any(w in r_str.lower() for w in ['mentor', 'previous', '3rd', 'third', 'advisor', 'core']):
            print(f"Row {i+1}: {r_str}")
