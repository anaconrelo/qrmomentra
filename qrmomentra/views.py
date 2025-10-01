from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.contrib.auth import authenticate, login, logout, get_user_model
import secrets
from qrmomentra.forms import LoginForm, RegisterForm



def show_error(request, message):

    login_form = LoginForm()
    register_form = RegisterForm()

    context = {
        'message': message,
        'login_form': login_form,
        'register_form': register_form,
    }

    return render(request,"login.html",context)

def landing_page(request):
    return redirect('login')

@never_cache
def login_view(request):
    #Check if user is authenticated or not
    if request.user.is_authenticated:
        #if authenticated then redirect to dashboard
        return redirect('customer_home')
    else:
        # Check is the request method is POST
        if request.method == 'POST':
            #try to get the user submitted in the login form
            form = LoginForm(request.POST)
            if form.is_valid():
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']

                user = authenticate(request, username=username, password=password)
                
                if user is not None:
                    if user.is_active == False:
                        return show_error(request, message="Account have not been activated yet.")
                    else:
                        login(request, user)
                        return redirect('customer_home')
                else:
                    return show_error(request, message="E-Mail or Password is incorrect.")
            else:
                return show_error(request, message="Fill in all fields correctly.")
        else:
            return show_error(request, message=None)
        
@never_cache
def register_view(request):
    message = None

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            temp = form.save(commit=False)  # Create the user without saving to DB yet

            temp.is_active = False  # Set user as inactive until email confirmation
            temp.confirmation_token = secrets.token_urlsafe()

            # Save the user to the database
            temp.save()

            # confirmation_link = request.build_absolute_uri(
            #     reverse('confirm_email', args=[temp.uuid, temp.confirmation_token])
            # )

            # Send confirmation email
            # try:
            #     email = EmailMessage(
            #         subject='Sahkan Pendaftaran Anda',
            #         body=f'Sila sahkan pendaftaran akaun eYPJ anda dengan menekan pautan ini: <a href="{confirmation_link}">pautan ini</a>.',
            #         from_email='from@example.com',  # Replace with your email or use settings.DEFAULT_FROM_EMAIL
            #         to=[form.cleaned_data['email']],
            #     )

            #     # Set the content type to HTML
            #     email.content_subtype = 'html'

            #     # Send the email
            #     email.send(fail_silently=False)
            #     temp.email_sucessful = True
            #     temp.email_fail = False
            # except Exception as e:
            #     temp.email_sucessful = False
            #     temp.email_fail = True

            return show_error(request, message="Sign Up Successful")  # Redirect to success page
        else:
            message = form.errors  # Capture form errors to display
            return show_error(request, message=message)
    else:
        register_form = RegisterForm()  # Create an empty form for GET requests
        login_form = LoginForm()  # Create an empty login form


    return show_error(request, message=None)