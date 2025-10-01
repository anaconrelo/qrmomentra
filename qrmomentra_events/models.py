from django.db import models

from qrmomentra_package.models import ModuleTiers
from qrmomentra_user.models import User

# Create your models here.
class Events(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    is_package = models.BooleanField(default=False)
    #modules = models.IntegerField(blank=True, null=True, default=0)
    #tier = models.ForeignKey(ModuleTiers, related_name='tiers', on_delete=models.CASCADE, blank=True, null=True)
    start_date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    edit_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)
    user = models.ForeignKey(User, related_name='user', on_delete=models.DO_NOTHING)

    class Meta:
        db_table = "events"

    def __str__(self):
        return self.name
    
class EventModules(models.Model):
    event = models.ForeignKey(Events, related_name='event_modules', on_delete=models.CASCADE)
    module = models.ForeignKey(ModuleTiers, related_name='event_module_tiers', on_delete=models.CASCADE)

    class Meta:
        db_table = "event_modules"
