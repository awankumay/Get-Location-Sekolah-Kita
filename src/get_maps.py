import requests
from bs4 import BeautifulSoup
import csv
import re
import time
from urllib.parse import urljoin

def extract_school_data_from_url(kode_kabupaten, jenis_pendidikan):
    """
    Ekstrak data sekolah langsung dari website kemendikdasmen
    
    Args:
        kode_kabupaten (str): Kode kabupaten (contoh: '020800')
        jenis_pendidikan (str): Jenis pendidikan (SD, SMP, SMA, SMK)
    """
    
    base_url = f"https://sekolah.data.kemendikdasmen.go.id/index.php/Cpetasebaran/index/{kode_kabupaten}/{jenis_pendidikan}"
    
    print(f"Mengakses URL: {base_url}")
    
    try:
        # Setup session dengan headers
        session = requests.Session()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'id-ID,id;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        
        # Lakukan request
        response = session.get(base_url, headers=headers, timeout=30)
        response.raise_for_status()
        
        print(f"Status code: {response.status_code}")
        print(f"Content length: {len(response.content)} bytes")
        
        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Ekstrak data sekolah dari JavaScript
        schools_data = []
        
        # Cari script yang mengandung data marker/sekolah
        scripts = soup.find_all('script', string=True)
        
        for script in scripts:
            script_content = script.string
            if script_content and 'L.marker' in script_content:
                # Extract school data from JavaScript
                schools_data.extend(extract_schools_from_js(script_content))
        
        if not schools_data:
            # Fallback: cari data dari elemen HTML lainnya
            print("Tidak ditemukan data dalam script JavaScript, mencoba metode alternatif...")
            schools_data = extract_schools_from_html(soup)
        
        if schools_data:
            # Simpan ke CSV
            filename = f"sekolah_data_{kode_kabupaten}_{jenis_pendidikan}.csv"
            save_to_csv(schools_data, filename)
            print(f"Data berhasil disimpan ke {filename}")
            print(f"Total sekolah ditemukan: {len(schools_data)}")
        else:
            print("Tidak ada data sekolah yang ditemukan")
            
        return schools_data
        
    except requests.exceptions.RequestException as e:
        print(f"Error saat mengakses website: {e}")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def extract_schools_from_js(script_content):
    """Ekstrak data sekolah dari konten JavaScript"""
    schools = []
    
    # Pattern untuk mencari data marker
    marker_pattern = r"L\.marker\(L\.latLng\(([-\d\.]+),([-\d\.]+)\)\)\.bindPopup\(title\)\.addTo\(map\);"
    title_pattern = r"var title = '<div class=\"no-margin\">\s*'\+\s*'<h4></h4>'\+\s*'<div id=\"bodyContent\">'\+\s*'<ul class=\"list-group list-group-unbordered\">'\+\s*'<li class=\"list-group-item text-muted\">NPSN : (\d+)</li>'\+(.*?)'</ul>'\+\s*'</div>';"
    
    # Cari semua koordinat
    coordinates = re.findall(marker_pattern, script_content)
    
    # Cari semua data sekolah
    title_matches = re.findall(title_pattern, script_content, re.DOTALL)
    
    for i, (lat, lng) in enumerate(coordinates):
        if i < len(title_matches):
            npsn, content = title_matches[i]
            
            # Ekstrak nama sekolah dan alamat dari content
            school_name = extract_school_name(content)
            address = extract_address(content)
            
            school_data = {
                'npsn': npsn,
                'nama_sekolah': school_name,
                'alamat': address,
                'latitude': float(lat) if lat and lat != '0.000000000000' else None,
                'longitude': float(lng) if lng and lng != '0.000000000000' else None,
                'koordinat': f"{lat},{lng}" if lat != '0.000000000000' and lng != '0.000000000000' else None
            }
            
            schools.append(school_data)
    
    return schools

def extract_school_name(content):
    """Ekstrak nama sekolah dari konten"""
    name_pattern = r'<li class="list-group-item text-info"><a href="[^"]*" target="_blank">([^<]+)</a></li>'
    match = re.search(name_pattern, content)
    return match.group(1) if match else ""

def extract_address(content):
    """Ekstrak alamat dari konten"""
    address_pattern = r'<li class="list-group-item text-muted"><b>Alamat</b> : ([^<]+)</li>'
    match = re.search(address_pattern, content)
    return match.group(1) if match else ""

def extract_schools_from_html(soup):
    """Metode alternatif untuk ekstrak data dari HTML"""
    schools = []
    
    # Cari tabel atau elemen lain yang mungkin mengandung data sekolah
    # Implementasi ini akan bergantung pada struktur HTML yang ditemukan
    
    return schools

def save_to_csv(schools_data, filename):
    """Simpan data sekolah ke file CSV"""
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['npsn', 'nama_sekolah', 'alamat', 'latitude', 'longitude', 'koordinat']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for school in schools_data:
            writer.writerow(school)

def get_kabupaten_info(kode_kabupaten):
    """Mendapatkan informasi kabupaten berdasarkan kode"""
    # Mapping beberapa kode kabupaten yang umum
    kabupaten_map = {
        '020800': 'Kab. Purwakarta, Prov. Jawa Barat',
        '060600': 'Kab. Aceh Barat, Prov. Aceh',
        '020500': 'Kab. Bogor, Prov. Jawa Barat',
        # Tambahkan mapping lainnya sesuai kebutuhan
    }
    
    return kabupaten_map.get(kode_kabupaten, f"Kabupaten dengan kode {kode_kabupaten}")

def main():
    """Fungsi utama"""
    # Parameter yang bisa disesuaikan
    kode_kabupaten = "020800"  # Kode untuk Kab. Purwakarta
    jenis_pendidikan = "SD"    # SD, SMP, SMA, SMK
    
    print("="*60)
    print("EKSTRAKSI DATA SEKOLAH DARI WEBSITE KEMENDIKDASMEN")
    print("="*60)
    print(f"Kode Kabupaten: {kode_kabupaten}")
    print(f"Kabupaten: {get_kabupaten_info(kode_kabupaten)}")
    print(f"Jenis Pendidikan: {jenis_pendidikan}")
    print("="*60)
    
    # Ekstrak data
    schools_data = extract_school_data_from_url(kode_kabupaten, jenis_pendidikan)
    
    if schools_data:
        print("\nContoh data yang berhasil diekstrak:")
        for i, school in enumerate(schools_data[:5]):  # Tampilkan 5 data pertama
            print(f"\n{i+1}. {school['nama_sekolah']}")
            print(f"   NPSN: {school['npsn']}")
            print(f"   Alamat: {school['alamat']}")
            if school['latitude'] and school['longitude']:
                print(f"   Koordinat: {school['latitude']}, {school['longitude']}")
            else:
                print("   Koordinat: Tidak tersedia")

if __name__ == "__main__":
    main()