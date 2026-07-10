from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product


class Command(BaseCommand):
    help = "Seed the store with sample categories and products."

    def handle(self, *args, **options):
        data = {
            "Kitchen": [
                ("Enamel Camp Mug", 14.00, "A chip-resistant enamel mug for coffee at the table or the trailhead.", 40),
                ("Cast Iron Skillet 10\"", 38.00, "Pre-seasoned cast iron, ready for the stovetop or the campfire.", 18),
                ("Linen Tea Towel Set", 22.00, "Three heavyweight linen towels, pre-washed for softness.", 25),
            ],
            "Garden": [
                ("Folding Trowel", 12.50, "A compact trowel with a locking hinge, small enough for any tote.", 30),
                ("Terracotta Planter, 6\"", 9.00, "Classic unglazed terracotta with a built-in drainage saucer.", 50),
                ("Canvas Garden Apron", 28.00, "Heavy canvas apron with four tool pockets and an adjustable strap.", 15),
            ],
            "Stationery": [
                ("Dot-Grid Notebook", 16.00, "160 pages of dot-grid paper in a stitched hardback cover.", 60),
                ("Brass Letter Opener", 18.00, "Solid brass, weighted for a satisfying letter-opening ritual.", 20),
                ("Set of 6 Pencils", 8.00, "Graphite pencils in three grades, finished in matte lacquer.", 80),
            ],
        }

        for cat_name, products in data.items():
            category, _ = Category.objects.get_or_create(
                name=cat_name, defaults={"slug": slugify(cat_name)}
            )
            for name, price, description, stock in products:
                Product.objects.get_or_create(
                    slug=slugify(name),
                    defaults={
                        "category": category,
                        "name": name,
                        "price": price,
                        "description": description,
                        "stock": stock,
                    },
                )

        self.stdout.write(self.style.SUCCESS("Seeded categories and products."))
