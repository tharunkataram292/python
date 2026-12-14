import openpyxl
from openpyxl.styles import Font,PatternFill
workbook=openpyxl.load_workbook("python_openpyxl.xlsx")
sheet=workbook.active
sheet["A1"].font=Font(bold=True)
sheet["B1"].font=Font(bold=True)
sheet["C1"].font=Font(bold=True)
sheet["D1"].font=Font(bold=False)
sheet["A1"].fill=PatternFill(
    fgColor="FFFFFF00",
    fill_type="solid"
)
sheet["B1"].fill=PatternFill(
    fill_type="solid",
    fgColor="FFFFFF00"
)
sheet["C1"].fill=PatternFill(
    fill_type="solid",
    fgColor="FFFFFF00"
)
sheet["D1"].fill=PatternFill(
    fill_type="solid",
    fgColor="FFFFFF00"
)

sheet["E1"].fill=PatternFill(
    fill_type="solid",
    fgColor="FFFFFF00"
)

workbook.save("python_openpyxl.xlsx")