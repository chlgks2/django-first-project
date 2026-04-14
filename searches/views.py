from django.shortcuts import render

# Create your views here.

def index(req):
    return render(req, 'searches/index.html')

def result(req):
    keyword = req.GET.get('keyword')
    context = {
        'keyword' : keyword
    }

    return render(req, 'searches/result.html', context)