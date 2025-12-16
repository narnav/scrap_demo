import win32com.client as comclt

# Start Excel
excel = comclt.Dispatch("Excel.Application")
excel.Visible = True  # Make Excel visible (optional)

# Open an existing workbook or create a new one
# To create a new workbook:
wb = excel.Workbooks.Add()

# To open an existing workbook:
# wb = excel.Workbooks.Open(r"C:\path\to\your\file.xlsx")

# Select the first sheet
sheet = wb.Sheets(1)

# Send numbers to specific cells
sheet.Cells(1, 1).Value = 42       # Cell A1
sheet.Cells(2, 2).Value = 123      # Cell B2
sheet.Cells(3, 5).Value = 3.14159  # Cell E3

# Save the workbook (optional)
# wb.SaveAs(r"C:\path\to\save\file.xlsx")

# Close Excel (optional)
# wb.Close(SaveChanges=True)
# excel.Quit()
