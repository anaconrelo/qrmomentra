from django.shortcuts import render

from qrmomentra.decorators import user_permission
from qrmomentra_package.models import Modules, ModuleTiers, ModuleDescription, Package, PackageDescription, PackageModules
from django.db.models import Sum

# Create your views here.
@user_permission
def package(request):
    modules = Modules.objects.all().order_by('sequence')
    packages = Package.objects.all().order_by('sequence')

    for module in modules:
        tiers = ModuleTiers.objects.filter(module=module).order_by('sequence')
        module.tiers = tiers
        for tier in tiers:
            descriptions = ModuleDescription.objects.filter(tiers=tier)
            tier.descriptions = descriptions

    for package in packages:
        package_descriptions = PackageDescription.objects.filter(package=package)
        package.descriptions = package_descriptions
        total_price = PackageModules.objects.filter(package=package).aggregate(
            total=Sum('tier__price')
        )['total']
        package.saves = total_price - package.price 
        

    context = {
        'user': request.user,
        'modules': modules,
        'packages': packages,
    }
    return render(request, 'package.html', context)