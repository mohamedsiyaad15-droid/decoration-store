from django.core.management.base import BaseCommand
from apps.products.models import Category


class Command(BaseCommand):
    help = 'Seed product categories for home décor and household essentials'

    def handle(self, *args, **options):
        categories = [
            # Home Décor
            {'name': 'Wall Art', 'main_category': 'home_decor', 'description': 'Paintings, prints, and wall decorations'},
            {'name': 'Mirrors', 'main_category': 'home_decor', 'description': 'Decorative and functional mirrors'},
            {'name': 'Wall Clocks', 'main_category': 'home_decor', 'description': 'Analog and digital wall clocks'},
            {'name': 'Artificial Flowers', 'main_category': 'home_decor', 'description': 'Silk and artificial floral arrangements'},
            {'name': 'Vases', 'main_category': 'home_decor', 'description': 'Decorative vases for flowers'},
            {'name': 'Decorative Bowls', 'main_category': 'home_decor', 'description': 'Ornamental bowls and dishes'},
            {'name': 'Candle Holders', 'main_category': 'home_decor', 'description': 'Candle accessories and holders'},
            {'name': 'Candles', 'main_category': 'home_decor', 'description': 'Scented and decorative candles'},
            {'name': 'Picture Frames', 'main_category': 'home_decor', 'description': 'Frames for photos and artwork'},
            {'name': 'Rugs', 'main_category': 'home_decor', 'description': 'Area rugs and carpets'},
            {'name': 'Curtains', 'main_category': 'home_decor', 'description': 'Window curtains and drapes'},
            {'name': 'Cushions', 'main_category': 'home_decor', 'description': 'Decorative pillows and cushions'},
            {'name': 'Blankets', 'main_category': 'home_decor', 'description': 'Throw blankets and quilts'},
            {'name': 'Indoor Plants', 'main_category': 'home_decor', 'description': 'Potted plants and planters'},
            {'name': 'Home Fragrances', 'main_category': 'home_decor', 'description': 'Diffusers, sprays, and room scents'},
            
            # Kitchenware
            {'name': 'Cooking Pots', 'main_category': 'kitchenware', 'description': 'Various sizes of cooking pots'},
            {'name': 'Frying Pans', 'main_category': 'kitchenware', 'description': 'Skillets and frying pans'},
            {'name': 'Pressure Cookers', 'main_category': 'kitchenware', 'description': 'Pressure cooking vessels'},
            {'name': 'Kettles', 'main_category': 'kitchenware', 'description': 'Electric and stovetop kettles'},
            {'name': 'Mixing Bowls', 'main_category': 'kitchenware', 'description': 'Mixing and prep bowls'},
            {'name': 'Baking Trays', 'main_category': 'kitchenware', 'description': 'Baking sheets and trays'},
            {'name': 'Kitchen Utensils', 'main_category': 'kitchenware', 'description': 'Spatulas, ladles, and utensils'},
            {'name': 'Knives', 'main_category': 'kitchenware', 'description': 'Kitchen knives and knife sets'},
            {'name': 'Cutting Boards', 'main_category': 'kitchenware', 'description': 'Wood and plastic cutting boards'},
            {'name': 'Colanders', 'main_category': 'kitchenware', 'description': 'Strainers and colanders'},
            {'name': 'Measuring Cups', 'main_category': 'kitchenware', 'description': 'Measuring cups and spoons'},
            {'name': 'Dish Racks', 'main_category': 'kitchenware', 'description': 'Dish drying racks'},
            
            # Food Storage & Containers
            {'name': 'Airtight Containers', 'main_category': 'food_storage', 'description': 'Sealed food storage containers'},
            {'name': 'Plastic Containers', 'main_category': 'food_storage', 'description': 'Reusable plastic containers'},
            {'name': 'Glass Containers', 'main_category': 'food_storage', 'description': 'Glass food storage jars'},
            {'name': 'Lunch Boxes', 'main_category': 'food_storage', 'description': 'Portable lunch containers'},
            {'name': 'Rice Containers', 'main_category': 'food_storage', 'description': 'Rice storage dispensers'},
            {'name': 'Flour Containers', 'main_category': 'food_storage', 'description': 'Flour storage canisters'},
            {'name': 'Spice Jars', 'main_category': 'food_storage', 'description': 'Spice storage containers'},
            {'name': 'Water Bottles', 'main_category': 'food_storage', 'description': 'Reusable water bottles'},
            {'name': 'Vacuum Flasks', 'main_category': 'food_storage', 'description': 'Insulated flasks and thermoses'},
            {'name': 'Thermos Bottles', 'main_category': 'food_storage', 'description': 'Temperature-controlled bottles'},
            {'name': 'Storage Baskets', 'main_category': 'food_storage', 'description': 'Organizational baskets'},
            {'name': 'Food Canisters', 'main_category': 'food_storage', 'description': 'General food canisters'},
            
            # Dining & Tableware
            {'name': 'Plates', 'main_category': 'dining', 'description': 'Dinner and dessert plates'},
            {'name': 'Bowls', 'main_category': 'dining', 'description': 'Soup and cereal bowls'},
            {'name': 'Cups', 'main_category': 'dining', 'description': 'Drinking cups and mugs'},
            {'name': 'Mugs', 'main_category': 'dining', 'description': 'Coffee and tea mugs'},
            {'name': 'Glasses', 'main_category': 'dining', 'description': 'Drinking glasses and tumblers'},
            {'name': 'Cutlery Sets', 'main_category': 'dining', 'description': 'Knife, fork, and spoon sets'},
            {'name': 'Serving Trays', 'main_category': 'dining', 'description': 'Serving and display trays'},
            {'name': 'Serving Bowls', 'main_category': 'dining', 'description': 'Serving dishes and bowls'},
            {'name': 'Tea Sets', 'main_category': 'dining', 'description': 'Tea pots and cup sets'},
            {'name': 'Coffee Sets', 'main_category': 'dining', 'description': 'Coffee service sets'},
            {'name': 'Tablecloths', 'main_category': 'dining', 'description': 'Table coverings and cloths'},
            {'name': 'Table Mats', 'main_category': 'dining', 'description': 'Place mats and coasters'},
            
            # Household Essentials
            {'name': 'Laundry Baskets', 'main_category': 'household', 'description': 'Laundry hampers and baskets'},
            {'name': 'Clothes Hangers', 'main_category': 'household', 'description': 'Clothing hangers'},
            {'name': 'Shoe Racks', 'main_category': 'household', 'description': 'Shoe storage organizers'},
            {'name': 'Storage Boxes', 'main_category': 'household', 'description': 'General storage containers'},
            {'name': 'Shelving', 'main_category': 'household', 'description': 'Shelving units and racks'},
            {'name': 'Trash Bins', 'main_category': 'household', 'description': 'Waste bins and trash cans'},
            {'name': 'Cleaning Brushes', 'main_category': 'household', 'description': 'Cleaning brushes and tools'},
            {'name': 'Buckets', 'main_category': 'household', 'description': 'Cleaning and utility buckets'},
            {'name': 'Mops', 'main_category': 'household', 'description': 'Floor mops and brooms'},
            {'name': 'Brooms', 'main_category': 'household', 'description': 'Sweeping brooms'},
            {'name': 'Bathroom Accessories', 'main_category': 'household', 'description': 'Bathroom organizers'},
            {'name': 'Soap Dispensers', 'main_category': 'household', 'description': 'Soap and lotion dispensers'},
            {'name': 'Tissue Holders', 'main_category': 'household', 'description': 'Tissue box holders'},
            
            # Furniture
            {'name': 'Coffee Tables', 'main_category': 'furniture', 'description': 'Living room coffee tables'},
            {'name': 'Side Tables', 'main_category': 'furniture', 'description': 'End tables and side tables'},
            {'name': 'TV Stands', 'main_category': 'furniture', 'description': 'Television stands and consoles'},
            {'name': 'Cabinets', 'main_category': 'furniture', 'description': 'Storage cabinets'},
            {'name': 'Bookshelves', 'main_category': 'furniture', 'description': 'Book storage shelves'},
            {'name': 'Wardrobes', 'main_category': 'furniture', 'description': 'Clothing storage wardrobes'},
            {'name': 'Storage Organizers', 'main_category': 'furniture', 'description': 'Storage furniture pieces'},
            
            # Seasonal & Gift Items
            {'name': 'Gift Boxes', 'main_category': 'seasonal_gifts', 'description': 'Decorative gift packaging'},
            {'name': 'Gift Baskets', 'main_category': 'seasonal_gifts', 'description': 'Pre-made gift baskets'},
            {'name': 'Holiday Decorations', 'main_category': 'seasonal_gifts', 'description': 'Seasonal decorations'},
            {'name': 'Party Decorations', 'main_category': 'seasonal_gifts', 'description': 'Party supplies and decor'},
            {'name': 'Greeting Cards', 'main_category': 'seasonal_gifts', 'description': 'Cards for all occasions'},
            {'name': 'Wrapping Paper', 'main_category': 'seasonal_gifts', 'description': 'Gift wrapping materials'},
        ]

        created_count = 0
        for category_data in categories:
            category, created = Category.objects.get_or_create(
                name=category_data['name'],
                defaults=category_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Category already exists: {category.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\nSuccessfully created {created_count} categories')
        )
