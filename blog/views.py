from django.shortcuts import render, redirect
from .forms import PostModelForm

# Create your views here.
def home(request):
		return render(request, "index.html")

def create(request):
    if request.method == 'POST':
        form = PostModelForm(request.POST, request.FILES) # 입력된 데이터를 form에 저장

        if form.is_valid(): # 폼이 유효한지 검사
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            if post.category == 'cheer':
                return redirect('cheer_letter')
            elif post.category == 'exp':
                return redirect('exp_letter')
            else:
                return redirect('home')

    else:
        form = PostModelForm() # GET 요청일 경우 빈 폼을 전달

    return render(request, 'form_create.html', {'form': form})