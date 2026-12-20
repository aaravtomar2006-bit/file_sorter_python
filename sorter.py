# file sorter

print("....Welcome to file sorter by name....")

print("Select from the given options : ")
print("1. Enter files till they are available")
print("2. Exit (no more files to sort)")
files = []

Choice = int(input("Enter your choice (1 or 2): "))

while Choice==1:
    file_name = input("Enter file name : ")
    files.append(file_name)
    Choice = int(input("Enter your choice (1 or 2): "))
    print("File saved : ", file_name)
    if Choice==2:
        print("All files saved : ", files)
        break

for file_name in files:
    if file_name.lower().endswith((".jpg", ".jpeg", ".png", ".gif")):
        print(f"{file_name} -> Image file")
    elif file_name.lower().endswith((".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".mpeg", ".3gp", ".m4v")):
        print(f"{file_name} -> Video file")
    elif file_name.lower().endswith((".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md")):
        print(f"{file_name} -> Document file")
    elif file_name.lower().endswith((".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma", ".opus")):
        print(f"{file_name} -> Audio file")
    elif file_name.lower().endswith((".xls", ".xlsx", ".csv", ".ods", ".tsv")):
        print(f"{file_name} -> Spreadsheet file")
    elif file_name.lower().endswith((".ppt", ".pptx", ".odp", ".key")):
        print(f"{file_name} -> Presentation file")
    elif file_name.lower().endswith((".py", ".c", ".cpp", ".h", ".hpp", ".java", ".js", ".ts", ".html", ".css", ".php", ".go", ".rs", ".ipynb", ".cs", ".swift", ".sql", ".sh")):
        print(f"{file_name} -> Code file")
    elif file_name.lower().endswith((".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz")):
        print(f"{file_name} -> Compressed file")
    elif file_name.lower().endswith((".exe", ".msi", ".apk", ".dmg", ".deb", ".rpm", ".pkg")):
        print(f"{file_name} -> Executable file")
    elif file_name.lower().endswith((".db", ".sqlite", ".sqlite3", ".mdb", ".accdb")):
        print(f"{file_name} -> Database file")
    elif file_name.lower().endswith((".json", ".xml", ".yaml", ".yml", ".ini", ".cfg", ".toml")):
        print(f"{file_name} -> Configuration file")
    elif file_name.lower().endswith((".ttf", ".otf", ".woff", ".woff2")):
        print(f"{file_name} -> Font file")
    elif file_name.lower().endswith((".epub", ".mobi", ".azw", ".azw3")):
        print(f"{file_name} -> eBook file")
    elif file_name.lower().endswith((".iso", ".img", ".vhd", ".vhdx", ".vmdk")):
        print(f"{file_name} -> Disk image file")
    elif file_name.lower().endswith((".psd", ".ai", ".fig", ".xd", ".sketch", ".xcf")):
        print(f"{file_name} -> Design file")
    elif file_name.lower().endswith((".obj", ".stl", ".fbx", ".blend", ".gltf", ".glb", ".step")):
        print(f"{file_name} -> 3D model file")
    elif file_name.lower().endswith((".torrent", ".magnet")):
        print(f"{file_name} -> Torrent file")
    elif file_name.lower().endswith((".srt", ".vtt", ".ass", ".sub")):
        print(f"{file_name} -> Subtitle file")
    elif file_name.lower().endswith((".lnk", ".url")):
        print(f"{file_name} -> Shortcut file")
    else:
        print(f"{file_name} -> Unknown file type")



    