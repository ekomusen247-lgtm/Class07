import os, shutil

TARGET_DIR =r"C:/Users/Administrator/Downloads/Data Analysis/sortfiles/"

folder_list = os.listdir(TARGET_DIR)
folder_name = ['csv files', 'excel files', 'tableau', 'powerbi']

for folder in range(4):
    if not os.path.exists(TARGET_DIR + folder_name[folder]):
        print(TARGET_DIR + folder_name[folder])
        os.makedirs(TARGET_DIR + folder_name[folder])

# for file in folder_list:
#     if ".csv" in file and not os.path.exists(TARGET_DIR +"csv files/" + file):
#         shutil.move(TARGET_DIR + file, TARGET_DIR + "csv files/" + file)
#     elif ".xlsx" in file and not os.path.exists (TARGET_DIR +"excel files/" + file):
#         shutil.move(TARGET_DIR + file, TARGET_DIR + "excel files/" + file)
#     elif ".twb" in file and not os.path.exists (TARGET_DIR +"tableau/" + file):
#         shutil.move(TARGET_DIR + file, TARGET_DIR + "tableau/" + file)
#     elif ".pbix" in file and not os.path.exists(TARGET_DIR +"powerbi/" + file):
#         shutil.move(TARGET_DIR + file, TARGET_DIR + "powerbi/" + file)

for file in folder_list:
    dest_path = TARGET_DIR +"csv files/" + file #created variable and stored destination path
    dest_pathp = TARGET_DIR +"powerbi/" + file
    dest_patht = TARGET_DIR +"tableau/" + file 
    dest_pathe = TARGET_DIR +"excel files/" + file 
    main_path = TARGET_DIR + file #created variable and stored main path

    #for CSV files
    if ".csv" in file and os.path.exists(dest_path):
        main_path1 = TARGET_DIR + file.replace(".csv", "1.csv") #changes the main_path name
        dest_path1 = TARGET_DIR +"csv files/" + file.replace(".csv", "1.csv")
        os.rename(main_path, main_path1)
        shutil.move(main_path1, dest_path1) #moves the file from main_path1 to dest_path1
    elif ".csv" in file and not os.path.exists(dest_path):
        shutil.move(main_path, dest_path)

    #for excel
    elif ".xlsx" in file and os.path.exists(dest_pathe):
        main_path1 = TARGET_DIR + file.replace(".xlsx", "1.xlsx") #changes the main_path name
        dest_path1 = TARGET_DIR +"excel files/" + file.replace(".xlsx", "1.xlsx")
        os.rename(main_path, main_path1)
        shutil.move(main_path1, dest_path1) #moves the file from main_path1 to dest_path1
    elif ".xlsx" in file and not os.path.exists(dest_pathe):
        shutil.move(main_path, dest_pathe)
      
    #for powerbi
    elif ".pbix" in file and os.path.exists(dest_pathe):
        main_path1 = TARGET_DIR + file.replace(".pbix", "1.pbix") #changes the main_path name
        dest_path1 = TARGET_DIR +"powerbi/" + file.replace(".pbix", "1.pbix")
        os.rename(main_path, main_path1)
        shutil.move(main_path1, dest_path1) #moves the file from main_path1 to dest_path1
    elif ".pbix" in file and not os.path.exists(dest_pathe):
        shutil.move(main_path, dest_pathe)

        #for tableau
    elif ".twb" in file and os.path.exists(dest_pathe):
        main_path1 = TARGET_DIR + file.replace(".twb", "1.twb") #changes the main_path name
        dest_path1 = TARGET_DIR +"tableau/" + file.replace(".twb", "1.twb")
        os.rename(main_path, main_path1)
        shutil.move(main_path1, dest_path1) #moves the file from main_path1 to dest_path1
    elif ".twb" in file and not os.path.exists(dest_pathe):
        shutil.move(main_path, dest_pathe)
    