import os 

#Variavel com nome da pasta onde os arquivos estão localizados
folder = "downloads"


#Dicionário com os tipos de arquivos e suas respectivas extensões 
file_types = {
    "imagens" : [".jpg", ".png", ".png", ".gif"],
    "docs": [".txt", ".csv", ".doc", ".pdf"],
    "videos": [".mp4", ".mov"],
    "software": [".exe", ".msi"],
    "others": []
}

#Separa o nome do arquivo da extensão
def folder_to_move(file):
    ext = os.path.splitext(file)[1]  
    for folder_name in file_types:
        for allowed_extension in file_types[folder_name]:
            if allowed_extension == ext:
                return folder_name
    return "others"



#Cria as pastas para cada tipo de arquivo, caso elas não existam
for folder_name in file_types:
    if os.path.exists(os.path.join(folder, folder_name)) == False:
        os.mkdir(os.path.join(folder, folder_name))

#Lista os arquivos no diretorio 
list = os.listdir(folder)

#Percorre os arquivos no diretório e move para a pasta correspondente 
for file in list:
    origin_path = os.path.join(folder, file)
    if os.path.isfile(os.path.join(folder, file)):
        destiny_fodler = folder_to_move(file)
        destiny_path = os.path.join(folder, destiny_fodler, file)
        os.rename(origin_path, destiny_path)