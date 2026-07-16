import pandas as pd
import numpy as np
import random

# 1. Menentukan parameter produk ritel
kategori_list = ['Elektronik', 'Pakaian', 'Makanan & Minuman', 'Peralatan Rumah', 'Kecantikan']
produk_data = {
    'Elektronik': [('Laptop Asus', 8000000), ('Smartphone Samsung', 4000000), ('TWS Anker', 350000)],
    'Pakaian': [('Kemeja Flanel', 250000), ('Celana Chino', 300000), ('Jaket Bomber', 450000)],
    'Makanan & Minuman': [('Kopi Susu 1L', 75000), ('Camilan Keripik', 15000), ('Susu UHT Box', 20000)],
    'Peralatan Rumah': [('Blender Philips', 500000), ('Rice Cooker', 400000), ('Lampu LED 12W', 45000)],
    'Kecantikan': [('Sunscreen SPF50', 80000), ('Pelembab Wajah', 120000), ('Serum Vitamin C', 150000)]
}

# 2. Membuat 100 baris data transaksi ritel
data_list = []
random.seed(42) # Agar data yang dihasilkan selalu konsisten

for i in range(1, 101):
    kat = random.choice(kategori_list)
    prod, harga_satuan = random.choice(produk_data[kat])
    
    prod_id = f"PROD-{kat[:3].upper()}-{random.randint(10, 15)}" # Sengaja dibuat berpotensi duplikat
    jumlah_terjual = random.randint(1, 10)
    stok_gudang = random.randint(0, 150)
    
    data_list.append({
        'Transaction_ID': f"TX-{1000 + i}",
        'Product_ID': prod_id,
        'Product_Name': prod,
        'Category': kat,
        'Price_Unit': harga_satuan,
        'Quantity_Sold': jumlah_terjual,
        'Stock_Warehouse': stok_gudang,
        'Store_Region': random.choice(['Jawa Timur', 'Jawa Tengah', 'Jawa Barat', 'DKI Jakarta', 'DI Yogyakarta'])
    })

df = pd.DataFrame(data_list)

# 3. REKAYASA DATA KOTOR (Simulasi Eror Master Data untuk dibersihkan nanti)
# Membuat beberapa Product_ID memiliki nama produk atau kategori yang kosong (Missing Values)
df.loc[df.sample(frac=0.05, random_state=1).index, 'Category'] = np.nan
df.loc[df.sample(frac=0.05, random_state=2).index, 'Product_Name'] = None

# Membuat kesalahan format tipe data (mengubah angka stok menjadi teks yang kotor)
dirty_stock_indices = df.sample(frac=0.08, random_state=3).index
df.loc[dirty_stock_indices, 'Stock_Warehouse'] = df.loc[dirty_stock_indices, 'Stock_Warehouse'].apply(lambda x: f"{x} pcs")

# Menambahkan baris yang duplikat total secara sengaja
duplikat_df = df.sample(n=5, random_state=4)
df = pd.concat([df, duplikat_df], ignore_index=True)

# 4. Simpan menjadi file CSV mentah
df.to_csv('raw_retail_data.csv', index=False)
print("Berhasil men-generate data! File 'raw_retail_data.csv'.")