from pathlib import Path

def file_organizer():
    dictory = Path("messy_downloads")
    CATEGORIES = {
        "Images": [".jpg", ".jpeg", ".png"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Music": [".mp3", ".mp4"],
        "Program": [".py", ".exe"],
        "Data and Spreadsheets": [".csv", ".xlsx"],
        "Compressed Archives": [".zip", ".gz"],
        "Other": ["README", "Makefile", ".hidden_config"]
        }
    
    for p in dictory.iterdir():
            if not p.is_file():
                 continue
            found = False
            for category, extensions in CATEGORIES.items() :
                if p.suffix.lower() in extensions:
                    print(p.name, "->", category)
                    found = True
            if not found:
                 print(p.name, "->", "Other")        
   

file_organizer()

