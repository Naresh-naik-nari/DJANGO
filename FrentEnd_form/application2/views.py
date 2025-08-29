from django.shortcuts import render
from application2.forms import customerForm
from django.http import HttpResponse,HttpResponseRedirect

# Create your views here.
arr=[{"id":1,"name":"abc", "contanet":"frozen importlib._bootstrap_external"},{"id":2,"name":"xyz","contanet":"frozen importlib._bootstrap_external"},{"id":3,"name":"pqr","contanet":"frozen importlib._bootstrap_external"}]

def sampleData(request):
    html=''
    for x in arr:
        html+=f'''
        <div>
            <a href="/post/{x["id"]}/">
            <h1>{x["name"]}</h1>
            <p>{x["contanet"]}</p>
            </a>
            <p>{x["contanet"]}</p>
        </div>
        '''
    return HttpResponse(html)

def post(request,id):
    valid_id=False
    for i in arr:
        if i["id"]==id:
            post_id=i
            valid_id=True
            break
    if valid_id==True:
        html=f'''
        <div>
            <p>{post_id["id"]}</p>
            <p>{post_id["name"]}</p>
            <p>{post_id["contanet"]}</p>
        </div>
        '''
        return HttpResponse(html)
    else:
        return HttpResponse("Invalid id user not found")

def fromData(request):
    data1=customerForm()
    if request.method=="POST":
        data1=customerForm(request.POST)
        if data1.is_valid():
            data1.save()
    context={
        'data1':data1
    }
    return render(request,"Froentend/index.html",context)

def google(request,id):
    return HttpResponseRedirect(f'/post/{id}/')
    
    