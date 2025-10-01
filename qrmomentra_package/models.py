from django.db import models

# Create your models here.
class Modules(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField(blank=True, null=True)
    tag = models.CharField(max_length=20, blank=True, null=True)
    sequence = models.IntegerField(blank=False, null=False, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "module"

    def __str__(self):
        return self.name
    
class ModuleTiers(models.Model):
    module = models.ForeignKey(Modules, related_name='modules', on_delete=models.CASCADE)
    tier_name = models.CharField(max_length=100, blank=False, null=False)
    color = models.CharField(max_length=20, blank=True, null=True)
    sequence = models.IntegerField(blank=False, null=False, default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "module_tiers"

    def __str__(self):
        return self.tier_name
    
class ModuleDescription(models.Model):
    tiers = models.ForeignKey(ModuleTiers, related_name='module_tiers', on_delete=models.CASCADE)
    description = models.TextField(blank=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "module_description"

    def __str__(self):
        return self.description
    
class Package(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False)
    sequence = models.IntegerField(blank=False, null=False, default=0)
    color = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "package"

    def __str__(self):
        return self.name
    
class PackageDescription(models.Model):
    package = models.ForeignKey(Package, related_name='packages', on_delete=models.CASCADE)
    description = models.TextField(blank=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "package_description"

    def __str__(self):
        return self.description
    
class PackageModules(models.Model):
    package = models.ForeignKey(Package, related_name='package_modules', on_delete=models.CASCADE)
    #module = models.ForeignKey(Modules, related_name='modules_package', on_delete=models.CASCADE)
    tier = models.ForeignKey(ModuleTiers, related_name='tiers_package', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "package_modules"