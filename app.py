import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Konfigurasi Halaman & Tema Dasar
st.set_page_config(page_title="Corporate Supply Chain Analytics", layout="wide")

# Menggunakan CSS kustom untuk mengubah gaya visual agar berbeda dari dashboard tambang
st.markdown("""
    <style>
    .main-header { font-size:32px !important; font-weight: bold; color: #1E4620; }
    .sub-header { font-size:20px !important; font-weight: 600; color: #2E6930; margin-top: 15px; }
    .report-card { background-color: #F4F7F4; padding: 20px; border-radius: 10px; border-left: 5px solid #1E4620; }
    </style>
""", unsafe_allow_html=True)

# 2. Fungsi Pembersihan Data Utama (Core Validation & Cleansing Logic)
def clean_master_data(df_raw):
    df_clean = df_raw.copy()
    
    total_awal = len(df_clean)
    jumlah_duplikat = df_clean.duplicated().sum()
    missing_cat = df_clean['Category'].isna().sum()
    missing_name = df_clean['Product_Name'].isna().sum()
    
    # Eksekusi Pembersihan
    df_clean = df_clean.drop_duplicates()
    df_clean['Category'] = df_clean['Category'].fillna('Uncategorized')
    df_clean['Product_Name'] = df_clean['Product_Name'].fillna('Unknown Product')
    
    # Standardisasi Tipe Data
    df_clean['Stock_Warehouse'] = df_clean['Stock_Warehouse'].astype(str).str.replace(' pcs', '', case=False)
    df_clean['Stock_Warehouse'] = pd.to_numeric(df_clean['Stock_Warehouse'], errors='coerce').fillna(0).astype(int)
    
    df_clean['Total_Sales_Value'] = df_clean['Price_Unit'] * df_clean['Quantity_Sold']
    
    report = {
        "Raw Rows": total_awal,
        "Duplicates Removed": jumlah_duplikat,
        "Imputed Categories": missing_cat,
        "Imputed Names": missing_name,
        "Clean Rows": len(df_clean)
    }
    return df_clean, report

# Fungsi Analisis ABC untuk Manajemen Material (MM)
def hitung_abc_analysis(df):
    df_produk = df.groupby(['Product_ID', 'Product_Name', 'Stock_Warehouse'])['Total_Sales_Value'].sum().reset_index()
    df_produk = df_produk.sort_values(by='Total_Sales_Value', ascending=False).reset_index(drop=True)
    
    df_produk['Kumulatif_Sales'] = df_produk['Total_Sales_Value'].cumsum()
    total_revenue = df_produk['Total_Sales_Value'].sum()
    df_produk['Persen_Kumulatif'] = (df_produk['Kumulatif_Sales'] / total_revenue) * 100
    
    def klasifikasi(persen):
        if persen <= 70: return 'A (High Value)'
        elif persen <= 90: return 'B (Medium Value)'
        else: return 'C (Low Value)'
            
    df_produk['ABC_Class'] = df_produk['Persen_Kumulatif'].apply(klasifikasi)
    return df_produk

# 3. STRUKTUR SIDEBAR NAVIGATION (Berbeda dari Sistem Tab Proyek Tambang)
st.sidebar.markdown("<h2 style='color:#1E4620;'>🗂️ Operations Control</h2>", unsafe_allow_html=True)
uploaded_file = st.sidebar.file_uploader("Upload Raw Retail Dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    raw_data = pd.read_csv(uploaded_file)
    cleaned_data, cleansing_report = clean_master_data(raw_data)
    df_abc = hitung_abc_analysis(cleaned_data)
    
    # Menu Navigasi Menggunakan Radio Button di Sidebar
    menu_pilihan = st.sidebar.radio(
        "Pilih Menu Dashboard:",
        ["🛡️ Data Quality Gatekeeper", "📈 Commercial Performance", "📦 Inventory & Asset Control"]
    )
    
    st.sidebar.markdown("---")
    # Filter Wilayah yang berlaku untuk seluruh dashboard
    wilayah_list = ['Semua Wilayah'] + list(cleaned_data['Store_Region'].unique())
    selected_region = st.sidebar.selectbox("Filter Data Wilayah:", wilayah_list)
    
    # Menerapkan Filter Wilayah pada Data
    if selected_region != 'Semua Wilayah':
        filtered_data = cleaned_data[cleaned_data['Store_Region'] == selected_region]
    else:
        filtered_data = cleaned_data

    # --- MENU 1: DATA QUALITY GATEKEEPER ---
    if menu_pilihan == "🛡️ Data Quality Gatekeeper":
        st.markdown("<p class='main-header'>🛡️ Master Data Quality Gatekeeper</p>", unsafe_allow_html=True)
        st.markdown("Halaman ini mendemonstrasikan penyaringan otomatis untuk mendeteksi anomali sebelum masuk ke sistem ERP.")
        
        # Menggunakan struktur grid Box kustom, bukan metrik bawaan standar
        st.markdown(f"""
        <div class='report-card'>
            <h4>📋 LOG REPORT OPERASI DATA QUALITY (QA):</h4>
            <ul>
                <li><b>Total Data Mentah Masuk:</b> {cleansing_report['Raw Rows']} baris</li>
                <li><b>Data Duplikat Ditemukan & Dihapus:</b> {cleansing_report['Duplicates Removed']} baris</li>
                <li><b>Anomali Kolom Kosong Berhasil Di-imputasi:</b> {cleansing_report['Imputed Categories'] + cleansing_report['Imputed Names']} entri</li>
                <li><b>Status Integritas Akhir:</b> <span style='color:green; font-weight:bold;'>100% Bersih & Valid ({cleansing_report['Clean Rows']} baris)</span></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<p class='sub-header'>Pratinjau Master Data Pasca Validasi</p>", unsafe_allow_html=True)
        st.dataframe(filtered_data, use_container_width=True, height=350)
        
        csv_download = filtered_data.to_csv(index=False).encode('utf-8')
        st.download_button(label="📥 Export Cleaned Master Data to CSV", data=csv_download, file_name="cleaned_operational_data.csv", mime="text/csv")

    # --- MENU 2: COMMERCIAL PERFORMANCE ---
    elif menu_pilihan == "📈 Commercial Performance":
        st.markdown("<p class='main-header'>📈 Commercial & Sales Distribution Performance</p>", unsafe_allow_html=True)
        
        total_rev = filtered_data['Total_Sales_Value'].sum()
        total_qty = filtered_data['Quantity_Sold'].sum()
        
        col_m1, col_m2 = st.columns(2)
        col_m1.metric(label="Total Generated Revenue", value=f"Rp {total_rev:,.0f}")
        col_m2.metric(label="Total Volume Sold", value=f"{total_qty:,} units")
        
        st.markdown("---")
        
        col_g1, col_g2 = st.columns([6, 4])
        with col_g1:
            st.write("### Kategori Produk Terlaris (Berdasarkan Nilai Penjualan)")
            rev_by_cat = filtered_data.groupby('Category')['Total_Sales_Value'].sum().reset_index()
            # Mengubah skema warna menjadi Emerald
            fig_bar = px.bar(rev_by_cat, x='Total_Sales_Value', y='Category', orientation='h',
                             color_discrete_sequence=['#2E6930'], template="plotly_white")
            st.plotly_chart(fig_bar, use_container_width=True)
            
        with col_g2:
            st.write("### Kontribusi Wilayah Distribusi")
            rev_by_region = filtered_data.groupby('Store_Region')['Total_Sales_Value'].sum().reset_index()
            # Mengubah skema warna grafik lingkaran menjadi sekuensial hijau-emas
            fig_pie = px.pie(rev_by_region, values='Total_Sales_Value', names='Store_Region',
                             color_discrete_sequence=px.colors.sequential.Greens_r)
            st.plotly_chart(fig_pie, use_container_width=True)

    # --- MENU 3: INVENTORY & ASSET CONTROL ---
    elif menu_pilihan == "📦 Inventory & Asset Control":
        st.markdown("<p class='main-header'>📦 Material Management & Inventory Optimization</p>", unsafe_allow_html=True)
        
        # Peringatan dini di bagian atas halaman dengan gaya visual yang mencolok
        st.write("### 🚨 Emergency Restock Alerts (Prioritas A)")
        stok_kritis = df_abc[(df_abc['ABC_Class'].str.contains('A')) & (df_abc['Stock_Warehouse'] < 20)]
        
        if not stok_kritis.empty:
            for _, row in stok_kritis.iterrows():
                st.markdown(f"""
                <div style='background-color:#FDE8E8; padding:12px; border-radius:5px; border-left:6px solid #E02424; margin-bottom:10px;'>
                    <span style='color:#9B1C1C; font-weight:bold;'>⚠️ STOCK CRITICAL:</span> 
                    Produk <b>{row['Product_Name']}</b> ({row['Product_ID']}) tergolong aset vital Kelas A, sisa stok gudang kritis tinggal <b>{row['Stock_Warehouse']} unit!</b>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("✅ Level stok untuk seluruh produk kategori prioritas tinggi (Kelas A) saat ini berada di batas aman.")
            
        st.markdown("---")
        st.write("### 🗂️ Tabel Klasifikasi Inventaris (ABC Analysis)")
        
        # Menambahkan filter interaktif untuk memilih kelas produk langsung di halaman utama
        filter_kelas = st.multiselect("Filter Berdasarkan Kelas Prioritas:", 
                                      options=['A (High Value)', 'B (Medium Value)', 'C (Low Value)'],
                                      default=['A (High Value)', 'B (Medium Value)', 'C (Low Value)'])
        
        df_abc_filtered = df_abc[df_abc['ABC_Class'].isin(filter_kelas)]
        st.dataframe(df_abc_filtered[['Product_ID', 'Product_Name', 'Stock_Warehouse', 'Total_Sales_Value', 'ABC_Class']], use_container_width=True)

else:
    st.markdown("<p class='main-header'>📦 Supply Chain Master Data Platform</p>", unsafe_allow_html=True)
    st.info("💡 Hubungkan dengan data operasional Anda. Silakan unggah file 'raw_retail_data.csv' melalui panel kontrol di sebelah kiri untuk mengaktifkan sistem automasi.")