import openpyxl
from openpyxl.styles import Font,PatternFill,Border,Side,Alignment
workbook=openpyxl.load_workbook("python_openpyxl.xlsx")
sheet=workbook.active
sheet["A1"].font=Font(
    bold=True,
    size=14,
    italic=True,
    color="FFFF0000")
sheet["B1"].font=Font(bold=True,
    size=14,
    italic=True,
    color="FFFF0000")
sheet["C1"].font=Font(
    bold=True,
    size=14,
    italic=True,
    color="FFFF0000")
sheet["D1"].font=Font(
    bold=True,
    size=14,
    italic=True,
    color="FFFF0000")
sheet["E1"].font=Font(
    bold=True,
    size=14,
    italic=True,
    color="FFFF0000")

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
for row in sheet.iter_rows():
    for cell in row:
        cell.alignment=Alignment(
            horizontal="center",
            vertical="center"
            
        )

workbook.save("python_openpyxl.xlsx")