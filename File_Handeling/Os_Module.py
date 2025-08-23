import os 
import random
# #Handling the Current Working Directory
# print(os.getcwd())

# #making a file 
# # new_folder=os.mkdir("asmits")
# # path="E:\Cheaking_Program"
# paths=os.stat("E:\Cheaking_Program")
# # print(os.listdir(path))
# # os.removedirs("asmits") //removes asmits folder
# # print(paths.st_size) # Size of folder or path item
# # print(paths.st_mtime) #last modified date 
# # print(oct(paths.st_mode)[-3:])#see permission in file

# print(os.name)
#creating a file 
# new_file=os.path.join(os.getcwd() ,"Devine1.txt")
# open(new_file,"w").close
# print(f"File created in {new_file}")
# Data_in_Devine1 =open("Devine1.txt","w")
# with open ("Devine1.txt","w"):
#  Data_in_Devine1.write("Hello Public \nGully Gang Boltey \n")
#  #Addig Data inside The File 
# with open("Devine1.txt","a"):
#     Data_in_Devine1.write("One of the good artist in DHH seance \n one of the finnest in India ")
#     Data_in_Devine1.write("He have many good Song \n He is Mumbai Based Person.")

#os.rename("Devine1.txt","artist")#renamed the name to artist for devine1.txt
# os.remove("Devine.txt")
# print(os.path.exists("artist")) # To find thre is file of certan name or not 
# print(os.path.exists("Music"))
# print(os.path.getsize("filereading.txt"))






#Now get all file ends with .mp3 inside pc looking 


# file_path=r"E:\Cheaking_Program"
# png_Files=[]
# for root,dirs,files in os.walk(file_path):
#     for file in files:
#         if file.endswith(".png"):
#             png_Files.append(os.path.join(root,file))
            
# for image in png_Files:
#     print(image )

    
    
    
    
    
    
# Now renaming a files in bulk 


# Renameing_mp3=r"E:\Cheaking_Program"
# i=1
# for Music in os.listdir(Renameing_mp3):
#     if Music.endswith(".mp3"):
#         old_path=os.path.join(Renameing_mp3,Music)
#         i=i+1
        
#         Music= f"{i}"+ ".mp3"
        
        
#         new_path=os.path.join(Renameing_mp3,Music)
        
#         os.rename(old_path,new_path)
#         print(f"{Music} -> {Music}")
        


        
# print(random.choice([song for song in os.listdir(Renameing_mp3)if song.endswith(".mp3")]))





#Now Deletig the same file name 
# Renameing_mp3=r"E:\Cheaking_Program"
# alredy=set()

# for name in os.listdir(Renameing_mp3):
#     path=os.path.join(Renameing_mp3,name)
    
#     if os.path.isfile(path):
#         if name in alredy:
#             os.remove(path)
#             print(f"Deleted Duplicated Files {path}")
#         else:
#             alredy.add(name)
#             print("Not Found The Duplicate Files ")





#To rename some word by some in file 

# counting=r"E:\Cheaking_Program"
# word_to_replace=input("Enter to replace word : ")
# i=1
# for file_name in os.listdir(counting):
#     m_path=os.path.join(counting,file_name)
    
    
#     if os.path.isfile(m_path) and word_to_replace in file_name:
#         new_name=file_name.replace(word_to_replace,f"{i}")
        
        
#         new_path=os.path.join(counting,new_name)
        
#         os.rename(m_path,new_path)
        
#         print(f"Renamed names are ->{new_name}")
#         i+=1
#         print(i)

