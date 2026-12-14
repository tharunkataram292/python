from openpyxl  import Workbook
workbook=Workbook()
sheet=workbook.active
sheet.title="students report"
sheet.append(["name","python","mysql","ml"])
sheet["A2"]="tharun"
sheet["B2"]=56
sheet["C2"]=48
sheet["d2"]=50
sheet["A3"]="arun"
sheet["B3"]=79
sheet["C3"]=59
sheet["D3"]=30

print("xl file created successfully")
sheet["C3"]=49
workbook.save("python_openpyxl.xlsx")
print("updated successfully")
sheet["E1"]="result"
for row in sheet.iter_rows(min_row=2,values_only=False):
    total=row[1].value+row[2].value+row[3].value
    if total>=100:
        row[4].value="pass"
    else:
        row[0].value="fail"
workbook.save("python_openpyxl.xlsx")
print("result added successfully")
print(max(["B1"]))