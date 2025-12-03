from django.shortcuts import render
from django.http import HttpResponse
from .forms import UploadForm
from .utils import rename_files

def upload_view(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            template = form.cleaned_data['template']  # шаблон от пользователя
            files = request.FILES.getlist("files")    # все загруженные файлы
            zip_file = rename_files(files, template)

            # имя ZIP по шаблону + 1 (номер первого файла)
            zip_name = f"{template}1.zip"

            response = HttpResponse(zip_file, content_type="application/zip")
            response['Content-Disposition'] = f'attachment; filename="{zip_name}"'
            return response
    else:
        form = UploadForm()

    return render(request, "main/upload.html", {"form": form})