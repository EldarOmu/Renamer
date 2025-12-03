from django import forms

class UploadForm(forms.Form):
    template = forms.CharField(
        label="Шаблон имени",
        max_length=50,
        required=True,
        initial="file_"
    )
    files = forms.FileField(label="Выберите файлы")