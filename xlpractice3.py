import openpyxl
workbook=openpyxl.load_workbook("python_openxl.xlsx")
sheet=workbook.active
workbook.create_sheet("reports")
sheet3=workbook["reports"]
sheet3.append(["name","python","java","total","average"])
sheet3.append(["tharun",34,56,None,None])
sheet3.append(["arun",45,65,None,None])
sheet3["D2"]="=SUM(B2:C2)"
sheet3["D3"]="=SUM(B3:C3)"
sheet3["E2"]="=AVERAGE(B2:C2)"
sheet3["E3"]="=AVERAGE(B3:C3)"
sheet3["A6"]="=COUNTA(A2:A3)"
sheet3["F1"]="result"
sheet3["F2"]="=IF D2>50 pass else fail"
sheet3["F3"]="==IF D3>50 pass else fail"

workbook.save("python_openpyxl.xlsx")