from xlrd import *

def read_excel():
    wb = open_workbook(r"C:\Users\aksha\PycharmProjects\SauceDemo\generic_utilities\saucedemo.xlsx")
    sh = wb.sheet_by_name("Sheet1")
    row = sh.row_values(1)
    usn = row[0]
    pwd = row[1]
    return usn, pwd