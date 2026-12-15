import openpyxl 
workbook=openpyxl.load_workbook("python_openpyxl.xlsx")

sheet=workbook.active

sheet.row_dimensions[1].height=20
sheet.column_dimensions["B"].width=20
sheet.insert_rows(2)
sheet.insert_cols(2,2)
sheet.row_dimensions[2].hidden=True
sheet.column_dimensions["B"].hidden=True
sheet.column_dimensions["C"].hidden=True
workbook.create_sheet("result")
workbook.create_sheet("admissions")
sheet1=workbook["result"]
sheet2=workbook["admissions"]
workbook.save("python_openxl.xlsx")
sheet2.append(["name","admission_number"])
sheet2.append(["tharun",101])
sheet2.append(["arun",102])
sheet1.append(["name","result"])
sheet1.append(["tharun","pass"])
sheet1.append(["arun","pass"])
workbook.save("python_openxl.xlsx")
source=workbook["admissions"]
copy=workbook.copy_worksheet(source)
copy.title="admissions copy"
print(copy.title)
workbook.move_sheet("admissions",offset=-1)
sheet1.sheet_properties.tabcolor="FFFF0000"
sheet2.sheet_state="hidden"
del workbook["result"]
workbook.save("python_openxlsx.xlsx")
print(workbook.active.title)

