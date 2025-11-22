import pandas as pd
import json

# --- PENGATURAN ---
# Pastikan nama file ini sesuai dengan nama file CSV Anda.
NAMA_FILE_CSV = 'buat pengumuman ehe - Sheet3.csv'
# Nama file JSON yang akan dihasilkan.
NAMA_FILE_OUTPUT = 'hasil_data_final.json'

def proses_data_csv(nama_file_input, nama_file_output):
    """
    Fungsi utama untuk membaca file CSV, memprosesnya sesuai aturan,
    dan menyimpannya sebagai file JSON.
    """
    print(f"Membaca file: {nama_file_input}...")
    
    try:
        # Membaca file CSV tanpa baris header.
        # Memberi nama pada setiap kolom agar mudah diakses.
        df = pd.read_csv(
            nama_file_input, 
            header=None,
            names=[
                'ID_Pendaftaran', 'Nama', 'Kelas', 'Status_Lulus', 'Divisi', 
                'CO_Check', 'Col_G', 'Col_H', 'Col_I', 'Col_J', 'Col_K', 'Col_L'
            ]
        )
        print("File CSV berhasil dibaca.")
    except FileNotFoundError:
        print(f"ERROR: File tidak ditemukan! Pastikan file '{nama_file_input}' ada di folder yang sama dengan program ini.")
        return

    output_data = []
    print("Memulai pemrosesan data...")
    
    for index, row in df.iterrows():
        
        # 1. Mengambil dan menggabungkan divisi
        divisi = row['Divisi'] if pd.notna(row['Divisi']) else ''
        co_check_value = str(row['CO_Check']).strip()
        if co_check_value == 'CO':
            divisi = f"{divisi} CO".strip()

        # 2. Menentukan status
        status = bool(divisi)

        # 3. Membuat ID sekuensial
        current_id = index + 1
        
        # 4. Mengambil NISN dari kolom pertama ('ID_Pendaftaran')
        nisn_val = str(row['ID_Pendaftaran'])

        # 5. Menyusun data ke dalam format JSON
        output_data.append({
            'id': current_id,
            'nama': row['Nama'],
            'nisn': nisn_val,
            'status': status,
            'divisi': divisi,
            'created_at': "2024-01-01T00:00:00Z"
        })

    print(f"Total {len(output_data)} baris data berhasil diproses.")
    
    json_output = json.dumps(output_data, indent=4, ensure_ascii=False)

    with open(nama_file_output, 'w', encoding='utf-8') as f:
        f.write(json_output)
        
    print(f"Program selesai! Hasil telah disimpan di file: '{nama_file_output}'")

# --- Menjalankan Program ---
if __name__ == "__main__":
    proses_data_csv(NAMA_FILE_CSV, NAMA_FILE_OUTPUT)