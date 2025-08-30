file = open("text.txt", "r")
file.read()
file.close()

file = open("random.docx" , "w")
file.write("Welcome to this word (docx) file !!!")
file.close()

file = open("Data.XLSX" , "x")
file.write("THIS IS AN EXCEL FILE ......................... ")
file.close()

import os 

if os.path.exists("random.docx") :
    print("------- This file exists -------")
else :
    print("--------- This file is not available -------- ")

