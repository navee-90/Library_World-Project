from django.shortcuts import render

# Create your views here.
def base(request):
    return render(request,"base.html")
def ait(request):
    products=[
        {"id":1,"name":"Product 1","Price":45,"url":"https://picsum.photos/id/1/400/300"},
        {"id":2,"name":"Product 2","Price":55,"url":"https://picsum.photos/id/2/200/300"},
        {"id":3,"name":"Product 3","Price":75,"url":"https://picsum.photos/id/3/300/300"},
        {"id":4,"name":"Product 4","Price":65,"url":"https://picsum.photos/id/4/200/300"},
    ]
    data={'products':products}
    return render(request,"ait.html",data)
def about(request):
    return render(request,"about.html")
def services(request):
    return render(request,"services.html")