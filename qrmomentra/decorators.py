from functools import wraps
from django.shortcuts import redirect

def user_permission(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):

        if request.user.is_authenticated:
            user_role = request.user.type
            if user_role == 'C':
                return function(request, *args, **kwargs)
            elif user_role == 'B':
                return redirect('customer_home')
            elif user_role == 'A':
                return redirect('customer_home')
            else:
                return redirect('error_401')
        else:
            return redirect('login')

    return wrap

def admin_permission(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):

        if request.user.is_authenticated:
            user_role = request.user.type
            if user_role == 'A':
                return function(request, *args, **kwargs)
            elif user_role == 'C':
                return redirect('customer_home')
            elif user_role == 'B':
                return redirect('customer_home')
            else:
                return redirect('error_401')
        else:
            return redirect('login')

    return 

def business_permission(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):

        if request.user.is_authenticated:
            user_role = request.user.type
            if user_role == 'B':
                return function(request, *args, **kwargs)
            elif user_role == 'C':
                return redirect('customer_home')
            elif user_role == 'A':
                return redirect('customer_home')
            else:
                return redirect('error_401')
        else:
            return redirect('login')

    return wrap