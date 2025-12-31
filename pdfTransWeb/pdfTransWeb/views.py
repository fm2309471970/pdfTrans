from django.shortcuts import render
from django.http import JsonResponse
from django.core.files.storage import default_storage
from django.views.decorators.csrf import csrf_exempt
from .utils import handle_translate, handle_convert_docx
import os


def index(request):
    return render(request, 'index.html')


@csrf_exempt  # 方便测试，免去处理 CSRF Token 的麻烦
def process_pdf(request):
    if request.method == 'POST':
        file_obj = request.FILES.get('file')
        action = request.POST.get('action')

        # 保存上传的文件到 media 文件夹
        file_path = default_storage.save(file_obj.name, file_obj)
        full_path = default_storage.path(file_path)

        try:
            if action == 'translate':
                mono, dual = handle_translate(full_path)
                return JsonResponse({
                    'status': 'success',
                    'mono_url': f"/media/{mono}",
                    'dual_url': f"/media/{dual}"
                })
            elif action == 'docx':
                docx_name = handle_convert_docx(full_path)
                return JsonResponse({
                    'status': 'success',
                    'docx_url': f"/media/{docx_name}"
                })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)