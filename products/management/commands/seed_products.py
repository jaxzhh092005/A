from django.core.management.base import BaseCommand
from products.models import Product

DATA = [
    # Face
    ("Matte Liquid Foundation", "Face", "Full-coverage matte foundation with a 24-hour wear", 899, 60),
    ("Dewy Skin Tint", "Face", "Lightweight tint for a natural, glowing finish", 749, 55),
    ("Creamy Concealer", "Face", "Blendable concealer that covers dark circles and blemishes", 449, 80),
    ("Translucent Setting Powder", "Face", "Oil-control loose powder that sets makeup", 549, 70),
    ("Setting Spray", "Face", "Long-lasting mist that locks in makeup", 599, 65),
    ("Makeup Primer", "Face", "Smoothing primer that blurs pores and fine lines", 699, 50),
    ("Cream Blush", "Face", "Soft-focus cream blush in rosy pink", 399, 90),
    ("Powder Bronzer", "Face", "Warm bronzer for a sun-kissed look", 479, 45),
    ("Liquid Highlighter", "Face", "Champagne glow highlighter for cheekbones", 429, 75),
    # Eyes
    ("Waterproof Mascara", "Eyes", "Volumizing and lengthening smudge-proof mascara", 349, 120),
    ("Gel Eyeliner Pen", "Eyes", "Precise black liner with a 16-hour wear", 299, 140),
    ("Neutral Eyeshadow Palette", "Eyes", "12 matte and shimmer shades in warm tones", 999, 40),
    ("Brow Pencil", "Eyes", "Dual-ended pencil with a spoolie brush", 249, 150),
    ("Tinted Brow Gel", "Eyes", "Shapes and holds brows in place all day", 329, 85),
    ("False Lashes Set", "Eyes", "Natural-look reusable lashes with glue", 279, 100),
    # Lips
    ("Matte Lipstick - Ruby Red", "Lips", "Bold, long-wearing matte lipstick", 399, 110),
    ("Glossy Lip Tint", "Lips", "Hydrating tint with a juicy shine", 299, 130),
    ("Lip Liner - Nude", "Lips", "Creamy liner for defined, shaped lips", 199, 160),
    ("Lip Balm SPF 15", "Lips", "Moisturizing balm with sun protection", 179, 200),
    ("Liquid Lipstick - Rose", "Lips", "Transfer-proof liquid lipstick", 349, 95),
    # Tools & Nails
    ("Makeup Brush Set (12 pcs)", "Tools", "Soft synthetic brushes for face and eyes", 1199, 35),
    ("Beauty Blender Sponge", "Tools", "Soft sponge for flawless foundation blending", 199, 180),
    ("Nail Polish - Cherry Red", "Nails", "Quick-dry glossy nail polish", 149, 220),
    ("Makeup Remover Micellar Water", "Skincare", "Gentle cleanser that removes waterproof makeup", 379, 105),
]

class Command(BaseCommand):
    help = "Seed the database with makeup products"

    def handle(self, *args, **kwargs):
        for name, cat, desc, price, stock in DATA:
            Product.objects.update_or_create(
                name=name,
                defaults={
                    "category": cat,
                    "description": desc,
                    "price": price,
                    "stock": stock,
                },
            )
        self.stdout.write(
            self.style.SUCCESS(f"Seeded or updated {len(DATA)} makeup products")
        )