import shutil
import os
#   Destination Should Be exists before running a program it throws error.
# destination ="E:\Shutil_Made_Folder"
# source="E:\Cheaking_Program"
# #Copy The Whole Folder
# copy_folder=shutil.copytree(source,destination)
# print("It makes a new Folder will all content in it and works good :)")



# #Copy the file only :
# source_File="E:\#100Days\Devine1.txt"
# destination_File="E:\Shutil_Made_Folder\Shutil_Made_File.txt"
# copy_file=shutil.copy(source_File,destination_File)
# print("Sucess : ")
# print("It makes a new file will all content in it and works good :)")


#If The source and Destination is in sam Folder 
# source_file_in_same_folder="filereading.txt"
# destination_file_in_same_folder="File_Made_By_Shutil_In_Same_Folder"
# Copy_file_in_same_folder=shutil.copy2(source_file_in_same_folder,destination_file_in_same_folder)
# print("Sucess :) ")
#print("It makes a new file will all content inside same folder  and works good :)")



#Now Deleting a Entire Folder From File Manager 
#Be Careful It didnot undo or It delete it prementely
# destination ="E:\Shutil_Made_Folder"
# if os.path.exists(destination):
#     shutil.rmtree(destination)
#     print("Sucess Deleting :( ")
# else :
#     print("Path Didnot Found :( ")
#print("It makes a Deletes Entire Folder   and works good :)")




#Now Finding File Using Shutil Model
#Didnot Work os.walk is better for it 
# Find_The_File ="File_Handeling"
# Location_Of_File=shutil.which(Find_The_File)
# print(Location_Of_File)
    
    
    
    
#Now Ziping Files 
# Ziping_A_File=r"E:\Use AI"
# shutil.make_archive("Backup_By_Shutil",'zip',Ziping_A_File)
# print("Sucess :) ")
#print("It Runs Perfectely")


#Now Unzipping a File
# Un_Ziping_A_File="Backup_By_Shutil.zip"
# Exercted_By_Shutil="E:\#100Days\Exercted_By_Shutil"
# shutil.unpack_archive(Un_Ziping_A_File,Exercted_By_Shutil)
# print("Sucess :) ")
# print("It Runs Perfectely")



#Now Renaming A file By using Shutil 
Name_That_Is_To_Rename="I will rename it.txt"
New_Name="New_Name.txt"
shutil.move(Name_That_Is_To_Rename,New_Name)
print("Sucess :> ")
# print("It Runs Perfectely")
