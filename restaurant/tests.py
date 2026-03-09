from django.test import TestCase
from .models import Menu

class MenuTest(TestCase):
    def test_menu_creation(self):
        item = Menu.objects.create(title="Pizza", price=10.00, inventory=10)
        self.assertEqual(item.title, "Pizza")