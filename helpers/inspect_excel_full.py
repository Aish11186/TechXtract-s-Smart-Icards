import openpyxl

wb = openpyxl.load_workbook('techxtract_all_members_only.xlsx')
print("Sheet names:", wb.sheetnames)
sheet = wb.active
print(f"Active sheet: {sheet.title}, rows: {sheet.max_row}, cols: {sheet.max_column}")
for i in range(1, 20):
    print(sheet.cell(row=i, column=1).value, sheet.cell(row=i, column=2).value, sheet.cell(row=i, column=3).value, sheet.cell(row=i, column=4).value)
