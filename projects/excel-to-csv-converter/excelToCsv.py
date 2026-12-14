import os
import csv


import openpyxl


def excelToCsv(folder):
    """converts sheets in every excel file in a folder to csv
    Args:
        folder (str): folder containing excel files
    Returns:
        None
    """
    for excelFile in os.listdir(folder):        #翻遍文件夹
        # Skip non-xlsx files, load the workbook object.
        if not excelFile.endswith("xlsx"):
            continue
        wb = openpyxl.load_workbook(excelFile)

        for sheetName in wb.get_sheet_names():  #一xlsx文件内可以有多个sheet，一个csv只能存一个表
            # Loop through every sheet in the workbook.
            sheet = wb.get_sheet_by_name(sheetName)

            # Create the CSV filename from the Excel filename and sheet title.
            csvFilename = excelFile.split(".")[0] + "_" + sheet.title + ".csv"#excelFile.split(".")：按点号 . 把 "grades.xlsx" 切开，变成一个包含两段文字的列表：["grades", "xlsx"]
            csvFileObj = open(csvFilename, "w", newline="")

            # Create the csv.writer object for this CSV file.
            csvWriter = csv.writer(csvFileObj)

            # Loop through every row in the sheet.
            for rowObj in sheet.rows:
                rowData = []  # append each cell to this list
                # Loop through each cell in the row.
                for cellObj in rowObj:
                    # Append each cell's data to rowData.
                    rowData.append(cellObj.value)
                # Write the rowData list to the CSV file.
                csvWriter.writerow(rowData)

            csvFileObj.close()


if __name__ == "__main__":
    excelToCsv(".")
