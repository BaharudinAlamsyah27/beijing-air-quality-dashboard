# Beijing Air Quality Dashboard ✨

Dashboard interaktif berbasis Streamlit untuk mengeksplorasi kualitas udara (PM2.5), pola musiman, korelasi meteorologi, klasterisasi kategori AQI (standar US EPA), dan sebaran geospasial di 12 stasiun pemantauan Beijing (Maret 2013 – Februari 2017).

## Struktur Direktori
```text
submission/
├── dashboard/
│   ├── main_data.csv      # Data bersih agregasi harian per stasiun
│   └── dashboard.py       # Aplikasi dashboard Streamlit
├── data/                  # 12 file CSV Air Quality Dataset mentah
├── notebook.ipynb         # Notebook analisis data lengkap
├── README.md              # Panduan setup & menjalankan dashboard
├── requirements.txt       # Daftar dependensi Python
└── url.txt                # Tautan Streamlit Cloud
```

## Setup Environment - Anaconda
```bash
conda create --name main-ds python=3.11
conda activate main-ds
pip install -r requirements.txt
```

## Setup Environment - Shell/Terminal
```bash
mkdir proyek_analisis_data
cd proyek_analisis_data
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate
pip install -r requirements.txt
```

## Run Streamlit App
Jalankan perintah berikut dari direktori root `submission/`:
```bash
streamlit run dashboard/dashboard.py
```
Atau dari dalam direktori `dashboard/`:
```bash
cd dashboard
streamlit run dashboard.py
```
