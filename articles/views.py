from django.shortcuts import redirect, render

# Create your views here.
def index(req):
    context = {
        'numbers' : list(range(1, 11)),
    }
    return render(req, 'articles/index.html',context)

def new(req):
    return render(req, 'articles/new.html')

def create(req):
    return redirect('articles:index')

def detail(req, num):
    context = {
        'show_num' : num
    }

    return render(req, 'articles/detail.html', context)