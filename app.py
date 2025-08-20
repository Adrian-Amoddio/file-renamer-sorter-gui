import tkinter
import os
import pathlib
import pandas as pd



def count_files(directory):

    file_count = 0
    for item in os.scandir(directory):
        if item.is_file():
            file_count += 1

    return file_count




def create_filename_spreadsheet(directory):
    
    data = []

    for item in os.scandir(directory):
        if item.is_file():

            data.append(item.name)
           

  

    df = pd.DataFrame()

    df['#'] = []

    df['File Name'] = data

    print(df)

    df.to_excel('output.xlsx', index=False)

create_filename_spreadsheet(r'E:\C BACKUP\Desktop')


