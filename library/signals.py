from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import IssueRecord

@receiver(post_save, sender=IssueRecord)
def calculate_fine(sender, instance, created, **kwargs):
    # sirf return hone par fine calculate
    if instance.return_date and instance.fine == 0:

        if instance.return_date > instance.due_date:
            late_days = (instance.return_date - instance.due_date).days
            fine = late_days * 10

            # direct update karo, save() nahi call karna
            IssueRecord.objects.filter(id=instance.id).update(fine=fine)
