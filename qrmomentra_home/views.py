from django.shortcuts import render

from qrmomentra.decorators import user_permission

# Create your views here.
@user_permission
def home_view(request):
    context = {
        'user': request.user,
    }
    return render(request, 'customer_home.html', context)