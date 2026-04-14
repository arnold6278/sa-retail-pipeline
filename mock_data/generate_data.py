import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os
import uuid
 
fake = Faker('en_ZA')   # South African locale for realistic names
random.seed(42)
np.random.seed(42)
 
OUTPUT_DIR = 'mock_data/output'
os.makedirs(OUTPUT_DIR, exist_ok=True)
 
# ── STORES ───────────────────────────────────────────────────────
STORES = [
    {'store_id': 'STR001', 'store_name': 'Joburg Central',
     'city': 'Johannesburg', 'province': 'Gauteng',
     'store_type': 'flagship', 'weight': 0.35},
    {'store_id': 'STR002', 'store_name': 'Cape Town Waterfront',
     'city': 'Cape Town', 'province': 'Western Cape',
     'store_type': 'standard', 'weight': 0.28},
    {'store_id': 'STR003', 'store_name': 'Durban Gateway',
     'city': 'Durban', 'province': 'KwaZulu-Natal',
     'store_type': 'standard', 'weight': 0.22},
    {'store_id': 'STR004', 'store_name': 'Pretoria Menlyn',
     'city': 'Pretoria', 'province': 'Gauteng',
     'store_type': 'express', 'weight': 0.15},
]
stores_df = pd.DataFrame(STORES)
stores_df.drop('weight', axis=1).to_csv(
    f'{OUTPUT_DIR}/stores.csv', index=False)
 
# ── PRODUCTS ─────────────────────────────────────────────────────
PRODUCTS = []
groceries = [
    ('Sunlight Dishwashing Liquid 750ml', 29.99),
    ('Albany Superior White Bread', 24.99),
    ('Clover Full Cream Milk 2L', 39.99),
    ('Tastic Rice 2kg', 59.99),
    ('Nescafe Classic 200g', 89.99),
    ('Jungle Oats 1kg', 44.99),
    ('Lucky Star Pilchards 400g', 22.99),
    ('Frisco Coffee 250g', 79.99),
    ('Five Roses Teabags 100s', 54.99),
    ('Milo 500g', 69.99),
    ('All Gold Tomato Sauce 700ml', 39.99),
    ('Spar Maize Meal 5kg', 79.99),
    ('Enterprise Viennas 500g', 64.99),
    ('Parmalat Yoghurt 1kg', 54.99),
    ('Simba Chips 150g', 19.99),
    ('Oros Orange 2L', 34.99),
    ('Knorr Chicken Noodle Soup', 14.99),
    ('Sasko Self Raising Flour 2kg', 49.99),
    ('Lifebuoy Soap 4 Pack', 34.99),
    ('Black Cat Peanut Butter 400g', 64.99),
]
clothing = [
    ('Foschini Slim Fit Chino', 499.00),
    ('Exact Classic T-Shirt', 199.00),
    ('Sportscene Running Vest', 299.00),
    ('Woolworths Polo Shirt', 449.00),
    ('Truworths Cotton Dress', 649.00),
    ('Mr Price Denim Jeans', 399.00),
    ('Ackermans School Shirt 2 Pack', 249.00),
    ('Jet Fleece Hoodie', 349.00),
    ('Dunns Leather Belt', 179.00),
    ('Markham Formal Shirt', 549.00),
    ('Identity Bomber Jacket', 799.00),
    ('Totalsports Shorts', 299.00),
    ('Fabiani Oxford Shoes', 1299.00),
    ('Poetry Linen Trousers', 699.00),
    ('Cape Union Mart Fleece Jacket', 899.00),
]
electronics = [
    ('Samsung Galaxy A15 Phone', 4999.00),
    ('Hisense 43-inch Smart TV', 8999.00),
    ('JBL Clip 4 Speaker', 1299.00),
    ('Volkano Earbuds', 499.00),
    ('Eufy Smart Plug 2 Pack', 349.00),
    ('Xiaomi Power Bank 20000mAh', 699.00),
    ('Mecer Chromebook 11-inch', 5999.00),
    ('Nintendo Switch Lite', 5499.00),
    ('Eufy C1 Robot Vacuum', 5999.00),
    ('Volkano USB-C Hub', 549.00),
    ('Hisense Split Unit 9000 BTU', 12999.00),
    ('Casio FX-82 Calculator', 299.00),
    ('TP-Link Wi-Fi Router', 799.00),
    ('Lenovo Tab M9 Tablet', 3999.00),
    ('Philips Air Fryer 4.1L', 2499.00),
]
pid = 1
for name, price in groceries:
    PRODUCTS.append({'product_id': f'PRD{pid:04d}', 'product_name': name,
                     'category': 'Groceries', 'unit_price': price})
    pid += 1
for name, price in clothing:
    PRODUCTS.append({'product_id': f'PRD{pid:04d}', 'product_name': name,
                     'category': 'Clothing', 'unit_price': price})
    pid += 1
for name, price in electronics:
    PRODUCTS.append({'product_id': f'PRD{pid:04d}', 'product_name': name,
                     'category': 'Electronics', 'unit_price': price})
    pid += 1
products_df = pd.DataFrame(PRODUCTS)
products_df.to_csv(f'{OUTPUT_DIR}/products.csv', index=False)
 
# ── CUSTOMERS ────────────────────────────────────────────────────
TIERS = ['Bronze', 'Silver', 'Gold', 'Platinum']
TIER_WEIGHTS = [0.50, 0.30, 0.15, 0.05]
customers = []
for i in range(1, 501):
    customers.append({
        'customer_id': f'CUST{i:05d}',
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'loyalty_tier': random.choices(TIERS, weights=TIER_WEIGHTS)[0],
        'join_date': fake.date_between('-3y', '-6m').isoformat(),
    })
customers_df = pd.DataFrame(customers)
customers_df.to_csv(f'{OUTPUT_DIR}/customers.csv', index=False)
 
# ── TRANSACTIONS ─────────────────────────────────────────────────
START_DATE = datetime(2024, 1, 1)
END_DATE   = datetime(2024, 6, 30)
 
# Monthly sales multiplier (December peaks, Jan quiet)
MONTH_WEIGHTS = {1:0.7, 2:0.75, 3:0.8, 4:0.85, 5:0.9, 6:0.95}
 
# Day-of-week multiplier (0=Mon ... 6=Sun)
DOW_WEIGHTS = {0:1.0, 1:1.0, 2:1.0, 3:1.1, 4:1.3, 5:1.4, 6:0.9}
 
# Category quantity ranges
QTY_RANGE = {'Groceries': (1, 8), 'Clothing': (1, 3), 'Electronics': (1, 2)}
 
BASE_DAILY_TX = 100   # base transactions per store per day
store_weights = [s['weight'] for s in STORES]
store_ids     = [s['store_id'] for s in STORES]
product_ids   = products_df['product_id'].tolist()
product_cats  = dict(zip(products_df['product_id'], products_df['category']))
product_prices= dict(zip(products_df['product_id'], products_df['unit_price']))
 
# Category weights (groceries bought most frequently)
CAT_PRODS = {
    'Groceries':   [p for p in product_ids if product_cats[p] == 'Groceries'],
    'Clothing':    [p for p in product_ids if product_cats[p] == 'Clothing'],
    'Electronics': [p for p in product_ids if product_cats[p] == 'Electronics'],
}
CAT_WEIGHTS = {'Groceries': 0.60, 'Clothing': 0.30, 'Electronics': 0.10}
customer_ids = customers_df['customer_id'].tolist()
 
transactions = []
current_date = START_DATE
while current_date <= END_DATE:
    month = current_date.month
    dow   = current_date.weekday()
    multiplier = MONTH_WEIGHTS[month] * DOW_WEIGHTS[dow]
    daily_tx = int(BASE_DAILY_TX * multiplier)
 
    for _ in range(daily_tx):
        store_id = random.choices(store_ids, weights=store_weights)[0]
        # Flagship store gets more traffic
        if store_id == 'STR001':
            extra = random.randint(0, 30)
        else:
            extra = 0
 
        # Pick category then product
        cat = random.choices(
            list(CAT_WEIGHTS.keys()),
            weights=list(CAT_WEIGHTS.values()))[0]
        product_id = random.choice(CAT_PRODS[cat])
        unit_price = product_prices[product_id]
        min_q, max_q = QTY_RANGE[cat]
        quantity = random.randint(min_q, max_q)
        amount = round(unit_price * quantity, 2)
 
        # Introduce ~3% null customer_id (anonymous shoppers)
        cust_id = None if random.random() < 0.03 else random.choice(customer_ids)
 
        # Random time during store hours 08:00 – 21:00
        hour = random.randint(8, 20)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        ts = current_date.replace(hour=hour, minute=minute, second=second)
 
        transactions.append({
            'transaction_id': str(uuid.uuid4()),
            'store_id': store_id,
            'product_id': product_id,
            'customer_id': cust_id,
            'quantity': quantity,
            'unit_price': unit_price,
            'amount': amount,
            'transaction_timestamp': ts.isoformat(),
            'ingestion_date': current_date.strftime('%Y-%m-%d'),
        })
 
    current_date += timedelta(days=1)
 
# Introduce ~1% duplicate rows (simulating source system bugs)
n_dupes = int(len(transactions) * 0.01)
dupes = random.choices(transactions, k=n_dupes)
transactions.extend(dupes)
random.shuffle(transactions)
 
txn_df = pd.DataFrame(transactions)
txn_df.to_csv(f'{OUTPUT_DIR}/transactions.csv', index=False)
 
# Also write per-day Parquet files (mimics Bronze landing zone)
txn_df['ingestion_date'] = pd.to_datetime(txn_df['ingestion_date'])
for date, group in txn_df.groupby('ingestion_date'):
    year  = date.year
    month = f'{date.month:02d}'
    day   = f'{date.day:02d}'
    path  = f'{OUTPUT_DIR}/bronze/year={year}/month={month}/day={day}'
    os.makedirs(path, exist_ok=True)
    group.to_parquet(f'{path}/transactions.parquet', index=False)
 
print(f'Generated {len(txn_df):,} transaction rows')
print(f'Date range: {txn_df.ingestion_date.min()} to {txn_df.ingestion_date.max()}')
print(f'Stores: {txn_df.store_id.nunique()}')
print(f'Products: {txn_df.product_id.nunique()}')
print(f'Null customer_ids: {txn_df.customer_id.isna().sum()} ({txn_df.customer_id.isna().mean()*100:.1f}%)')