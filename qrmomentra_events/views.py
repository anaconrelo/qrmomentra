from django.shortcuts import render, redirect

from qrmomentra.decorators import user_permission
from django.http import HttpResponseNotFound, Http404

from qrmomentra_events.forms import CreateEventForm
from qrmomentra_events.models import EventModules
from qrmomentra_package.models import ModuleTiers, Package, PackageModules
from django.db import transaction

# Create your views here.
@user_permission
def default(request):
    return redirect('customer_home')

@user_permission
def create_event(request, tier, is_package):
    if is_package == '0':
        module = ModuleTiers.objects.get(id=tier)
    else:
        module = Package.objects.get(id=tier)

    if request.method == 'POST':
        form = CreateEventForm(request.POST)
        with transaction.atomic():
            if form.is_valid():
                temp = form.save(commit=False)
                temp.user = request.user
                temp.save()
                if is_package == '0':
                    tiers = ModuleTiers.objects.get(id=tier)
                    EventModules.objects.create(event=temp, module=tiers)
                else:
                    packages = Package.objects.get(id=tier)
                    tiers = PackageModules.objects.filter(package=packages)
                    for tier in tiers:
                        EventModules.objects.create(event=temp, module=tier.tier)

                return redirect('customer_home')
    else:
        form = CreateEventForm()

    context = {
        'user': request.user,
        'module': module,
        'form': form,
        'tier': tier,
        'is_package': is_package,
    }
    return render(request, 'create_event.html', context)