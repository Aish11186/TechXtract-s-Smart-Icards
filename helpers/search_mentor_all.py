import openpyxl

wb = openpyxl.load_workbook('techxtract_all_members_only.xlsx')
for s in wb.sheetnames:
    ws = wb[s]
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            val = ws.cell(row=r, column=c).value
            if val and 'mentor' in str(val).lower():
                print(f"Cell ({r}, {c}) in {s}: {val}")
