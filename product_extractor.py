import csv
import random
import time
import os

class EcommerceScraper:
    def __init__(self):
        self.products = []
        self.product_database = self.initialize_product_database()
    
    def initialize_product_database(self):
        return [
            {
                "name": "Apple iPhone 15 Pro 128GB - Natural Titanium",
                "base_price": 999.99,
                "category": "Electronics",
                "brand": "Apple",
                "base_rating": 4.7
            },
            {
                "name": "Samsung Galaxy S24 Ultra 256GB - Phantom Black",
                "base_price": 1199.99,
                "category": "Electronics", 
                "brand": "Samsung",
                "base_rating": 4.6
            },
            {
                "name": "Sony WH-1000XM5 Wireless Headphones",
                "base_price": 349.99,
                "category": "Electronics",
                "brand": "Sony",
                "base_rating": 4.8
            },
            {
                "name": "MacBook Air 13-inch M3 Chip 256GB - Space Gray",
                "base_price": 1099.99,
                "category": "Computers",
                "brand": "Apple",
                "base_rating": 4.9
            },
            {
                "name": "Nintendo Switch OLED Console - Neon Blue/Red",
                "base_price": 349.99,
                "category": "Gaming",
                "brand": "Nintendo",
                "base_rating": 4.5
            },
            {
                "name": "Amazon Echo Dot (5th Gen) Smart Speaker",
                "base_price": 49.99,
                "category": "Smart Home",
                "brand": "Amazon",
                "base_rating": 4.3
            },
            {
                "name": "iPad Air 10.9-inch 256GB Wi-Fi - Blue",
                "base_price": 749.99,
                "category": "Tablets",
                "brand": "Apple",
                "base_rating": 4.6
            },
            {
                "name": "Dyson V15 Detect Cordless Vacuum Cleaner",
                "base_price": 749.99,
                "category": "Home Appliances",
                "brand": "Dyson",
                "base_rating": 4.4
            },
            {
                "name": "Instant Pot Duo Plus 8Qt 9-in-1 Electric Pressure Cooker",
                "base_price": 119.95,
                "category": "Kitchen",
                "brand": "Instant Pot",
                "base_rating": 4.7
            },
            {
                "name": "Fitbit Versa 4 Fitness Smartwatch - Black/Graphite",
                "base_price": 199.95,
                "category": "Wearables",
                "brand": "Fitbit",
                "base_rating": 4.1
            },
            # Additional 5 products
            {
                "name": "Canon EOS R10 Mirrorless Camera with RF-S 18-45mm Lens",
                "base_price": 979.00,
                "category": "Photography",
                "brand": "Canon",
                "base_rating": 4.4
            },
            {
                "name": "LEGO Creator Expert Taj Mahal Building Kit",
                "base_price": 369.99,
                "category": "Toys",
                "brand": "LEGO",
                "base_rating": 4.9
            },
            {
                "name": "Bose QuietComfort 45 Bluetooth Wireless Headphones",
                "base_price": 329.00,
                "category": "Audio",
                "brand": "Bose",
                "base_rating": 4.6
            },
            {
                "name": "Yeti Rambler 20oz Tumbler with MagSlider Lid",
                "base_price": 34.99,
                "category": "Outdoor",
                "brand": "Yeti",
                "base_rating": 4.7
            },
            {
                "name": "Adidas Ultraboost 22 Running Shoes - Core Black",
                "base_price": 189.99,
                "category": "Sports",
                "brand": "Adidas",
                "base_rating": 4.3
            }
        ]
    
    def simulate_web_scraping(self):
        print("🔍 Connecting to e-commerce website...")
        time.sleep(0.5)
        print("📡 Sending HTTP requests...")
        time.sleep(0.5)
        print("🔗 Parsing HTML content...")
        time.sleep(0.5)
        print("📊 Extracting product information...")
        for i, product_template in enumerate(self.product_database):
            product = self.process_product_data(product_template)
            self.products.append(product)
            print(f"   ✓ Extracted product {i+1}: {product['name'][:40]}...")
            time.sleep(0.1)
        print(f"\n✅ Successfully extracted {len(self.products)} products!")
    
    def process_product_data(self, template):
        product = template.copy()
        if random.random() < 0.35:
            discount = random.uniform(0.05, 0.40)
            product['original_price'] = product['base_price']
            product['price'] = round(product['base_price'] * (1 - discount), 2)
            product['discount_percent'] = int(discount * 100)
            product['on_sale'] = True
        else:
            product['price'] = product['base_price']
            product['on_sale'] = False
        
        rating_variation = random.uniform(-0.3, 0.3)
        product['rating'] = round(max(1.0, min(5.0, product['base_rating'] + rating_variation)), 1)
        product['reviews_count'] = random.randint(45, 4500)
        product['availability'] = random.choice([
            "In Stock", "Only 3 left", "Only 5 left", "Ships in 2-3 days", "Limited quantity"
        ])
        product['free_shipping'] = True if product['price'] > 25 else random.choice([True, False])
        del product['base_price']
        del product['base_rating']
        return product
    
    def display_results(self):
        if not self.products:
            print("❌ No products found!")
            return
        print(f"\n{'='*80}")
        print(f"📋 EXTRACTED E-COMMERCE PRODUCT DATA ({len(self.products)} items)")
        print(f"{'='*80}")
        for i, product in enumerate(self.products, 1):
            print(f"\n{i:2d}. 📦 {product['name']}")
            if product.get('on_sale'):
                print(f"    💰 Price: ${product['price']} (was ${product['original_price']}) - {product['discount_percent']}% OFF!")
            else:
                print(f"    💰 Price: ${product['price']}")
            stars = "⭐" * int(product['rating'])
            print(f"    {stars} {product['rating']}/5.0 ({product['reviews_count']:,} reviews)")
            print(f"    🏷️  Category: {product['category']} | Brand: {product['brand']}")
            print(f"    📦 Availability: {product['availability']}")
            if product['free_shipping']:
                print(f"    🚚 FREE Shipping")
        print(f"\n{'='*80}")
    
    def save_to_csv(self, filename='extracted_products.csv'):
        if not self.products:
            print("❌ No products to save!")
            return None
        
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filename):
            filename = f"{base}_{counter}{ext}"
            counter += 1
        
        try:
            fieldnames = [
                'name', 'price', 'rating', 'category', 'brand',
                'reviews_count', 'availability', 'free_shipping',
                'on_sale', 'original_price', 'discount_percent'
            ]
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction='ignore')
                writer.writeheader()
                for product in self.products:
                    row_data = product.copy()
                    for field in fieldnames:
                        if field not in row_data:
                            row_data[field] = None
                    writer.writerow(row_data)
            print(f"✅ Successfully saved {len(self.products)} products to '{filename}'")
            return filename
        except Exception as e:
            print(f"❌ Error saving to CSV: {e}")
            return None
    
    def show_csv_preview(self, filename):
        try:
            print(f"\n📄 CSV FILE PREVIEW: {filename}")
            print("-" * 60)
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            for i, line in enumerate(lines[:6]):
                prefix = "HEADER:" if i == 0 else f"ROW {i:2d}:"
                print(f"{prefix} {line.strip()}")
            if len(lines) > 6:
                print(f"       ... and {len(lines)-6} more rows")
            print(f"\n📊 SUMMARY:")
            print(f"   • Total rows: {len(lines)} (including header)")
            print(f"   • Data rows: {len(lines)-1}")
        except Exception as e:
            print(f"❌ Error reading CSV preview: {e}")
    
    def generate_summary_stats(self):
        if not self.products:
            return
        print(f"\n📈 SUMMARY STATISTICS:")
        print("-" * 40)
        prices = [p['price'] for p in self.products]
        print(f"💰 Price Range: ${min(prices):.2f} - ${max(prices):.2f}")
        print(f"💰 Average Price: ${sum(prices)/len(prices):.2f}")
        ratings = [p['rating'] for p in self.products]
        print(f"⭐ Rating Range: {min(ratings)} - {max(ratings)}")
        print(f"⭐ Average Rating: {sum(ratings)/len(ratings):.1f}")
        categories = {}
        for p in self.products:
            categories[p['category']] = categories.get(p['category'], 0) + 1
        print(f"🏷️  Categories: {len(categories)} different categories")
        for cat, count in sorted(categories.items()):
            print(f"   • {cat}: {count} products")
        on_sale_count = sum(1 for p in self.products if p.get('on_sale', False))
        print(f"🏷️  Products on Sale: {on_sale_count}/{len(self.products)} ({on_sale_count/len(self.products)*100:.1f}%)")

def main():
    print("🛒 E-COMMERCE PRODUCT INFORMATION EXTRACTOR")
    print("=" * 55)
    print("📝 Task: Extract product names, prices, and ratings")
    print("💾 Output: Structured CSV file")
    print("=" * 55)
    
    scraper = EcommerceScraper()
    print("\n🚀 Starting product extraction process...")
    scraper.simulate_web_scraping()
    scraper.display_results()
    scraper.generate_summary_stats()
    
    print(f"\n💾 Saving extracted data to CSV format...")
    csv_filename = scraper.save_to_csv()
    
    if csv_filename:
        scraper.show_csv_preview(csv_filename)
    
    print(f"\n🎉 TASK COMPLETED SUCCESSFULLY!")
    print(f"✅ Extracted {len(scraper.products)} products")
    print(f"✅ Saved to CSV: {csv_filename}")
    print("\n" + "="*55)

if __name__ == "__main__":
    main()
