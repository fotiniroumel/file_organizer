# 📁 Python File Organizer

A simple Python automation project that automatically organizes files into folders based on their file type and category.

## 🚀 Features

- Automatically sorts files into categories based on their file extension.
- Creates folders automatically if they do not already exist.
- Supports multiple file types, including:
  - 🖼️ Images (`.jpg`, `.jpeg`, `.png`)
  - 📄 Documents (`.pdf`, `.docx`)
  - 📊 Spreadsheets (`.xlsx`)
  - ⚙️ Executables (`.exe`)
- Uses Python's built-in `os` and `shutil` modules for file management.

## 🛠️ Technologies

- Python
- os
- shutil

## ▶️ How to Run

1. Open a terminal or command prompt.
2. Navigate to the folder where the script is saved.
3. Run the script:

```bash
python file_organizer.py
```

4. When prompted, enter the full path of the folder you want to organize.

Example:

```text
Enter the folder path: C:\Users\YourName\Downloads
```

The script will automatically organize the files into folders based on their category, such as **Images**, **Documents**, **Spreadsheets**, and **Executables**.
```

## 📂 Example

Before:

```
Downloads/
├── photo.jpg
├── image.png
├── report.pdf
├── resume.docx
├── budget.xlsx
├── installer.exe
```

After:

```
Downloads/
├── jpg Images/
│   ├── photo.jpg
│   ├── image.png
│
├── pdf files/
│   ├── report.pdf
│  
│
├── Spreadsheets-xlsx/
│   └── budget.xlsx
│
└── Executables/
    └── installer.exe
```
## 🎯 Purpose

This project was built to practice Python automation by creating a tool that keeps folders organized automatically based on file categories.
