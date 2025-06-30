from django.db.models.signals import post_migrate
from django.dispatch import receiver
from Company.models import Employee
import colorama


@receiver(post_migrate)
def create_admin_user(sender, **kwargs):
    if not Employee.objects.filter(username="admin").exists():
        Employee.objects.create_superuser(username="admin", password="admin")

        print(colorama.Fore.YELLOW + "+ + + ADMIN USER CREATED + + +")
        print(colorama.Fore.GREEN  + "Username: admin")
        print(colorama.Fore.GREEN  + "Password: admin")
        print(colorama.Fore.YELLOW + "+ + + =============================== + + +" + colorama.Style.RESET_ALL)