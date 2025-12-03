import os
import zipfile
from io import BytesIO

def rename_files(files, template):
    memory_zip = BytesIO()

    with zipfile.ZipFile(memory_zip, "w") as z:
        for i, f in enumerate(files, start=1):
            ext = os.path.splitext(f.name)[1]  # расширение с точкой
            new_name = f"{template}{i}{ext}"   # шаблон + номер + расширение
            file_content = f.read()
            if not file_content:
                file_content = b""  # на случай пустого файла
            z.writestr(new_name, file_content)

    memory_zip.seek(0)
    return memory_zip