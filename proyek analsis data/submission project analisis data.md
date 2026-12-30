submission project analisis fdata 
1. pengantar 
Selamat! Akhirnya Anda telah sampai di penghujung pembelajaran pada kelas ini. Sejauh ini, Anda telah mempelajari berbagai topik mengenai proses analisis data seperti berikut.

Dasar-Dasar Analisis Data
Penerapan Dasar-Dasar Descriptive Statistics
Pertimbangan dalam Pengolahan Data
Data Wrangling
Exploratory Data Analysis
Data Visualization
Pengembangan Dashboard
Tentu Anda juga sudah mengerjakan seluruh latihan yang diberikan pada materi tersebut.

Nah, untuk lulus dari kelas ini, Anda harus mengerjakan sebuah proyek akhir sesuai kriteria yang akan disampaikan nanti. Pada proyek akhir ini Anda akan diminta untuk melakukan proses analisis menggunakan salah satu dari beberapa dataset berikut.

Bike Sharing Dataset (Sumber)
E-Commerce Public Dataset (Sumber) 
Air Quality Dataset (Sumber) kita pakai yang ini

Seperti biasa, nantinya Tim Reviewer akan memeriksa pekerjaan Anda serta memberikan review pada proyek yang dibuat. Untuk melihat apa saja kriteria pada proyek akhir ini, silahkan lanjut ke tab berikutnya.


B. kriteria 

Terdapat 4 kriteria utama yang harus Anda penuhi dalam mengerjakan proyek akhir ini.

Kriteria 1: Menggunakan Salah Satu dari Dataset yang Telah Disediakan
Pada proyek ini, Anda harus melakukan proses analisis menggunakan salah satu dari beberapa dataset berikut.

Bike Sharing Dataset (Sumber)
E-Commerce Public Dataset (Sumber)
Air Quality Dataset (Sumber)
Kriteria 2: Melakukan Seluruh Proses Analisis Data
Mirip seperti berbagai materi latihan yang telah dibahas sebelumnya, Anda harus melakukan seluruh proses analisis data mulai dari mendefinisikan pertanyaan hingga membuat rekomendasi action item dari hasil analisis.

Proyek analisis data yang Anda buat harus memenuhi ketentuan berikut.

1. Menentukan Pertanyaan Bisnis

Minimal terdapat 2 buah pertanyaan bisnis (pertanyaan analisis) yang ingin dijawab melalui proses analisis data.
Pertanyaan tersebut haruslah menerapkan metode SMART Question.
Spesific (Spesifik)
Pertanyaan Anda harus jelas, fokus pada sebuah topik tertentu, dan tidak bermakna ganda. Hindari pertanyaan yang terlalu luas.
Salah: Bagaimana cara meningkatkan penjualan?
Benar: Faktor apa saja yang memengaruhi penurunan penjualan produk kategori elektronik di wilayah Jakarta selama kuartal terakhir?
Measurable (Terukur)
Pertanyaan Anda harus bisa dijawab dengan angka atau matrixyang konkret. Anda harus tahu apa yang akan dihitung.
Salah: Apakah pelanggan senang dengan layanan kita?
Benar: Berapa skor rata-rata Customer Satisfaction untuk layanan purna jual bulan ini dibandingkan bulan lalu?
Action-Oriented (Berorientasi Aksi)
Hasil dari pertanyaan Anda harus bisa memberikan arahan untuk melakukan tindakan nyata. Jika pertanyaan terjawab, stakeholder harus tahu apa langkah selanjutnya.
Salah: Mengapa orang suka berbelanja?
Benar: Fitur apa pada aplikasi yang paling sering digunakan sebelum pengguna memutuskan untuk melakukan checkout?
Relevant (Relevan)
Hasil dari pertanyaan Anda harus sejalan dengan tujuan utama bisnis atau masalah yang sedang dihadapi.
Salah: Menanyakan tentang stok gudang saat masalah utamanya adalah efektivitas kampanye media sosial.
Benar: Apakah kampanye iklan di Instagram memberikan Return on Ad Spend (ROAS) yang lebih tinggi dibandingkan iklan di TikTok?
Time-bound (Terikat Waktu)
Pertanyaan Anda harus ada batasan waktu yang jelas agar analisis memiliki konteks yang tepat.
Salah: Berapa banyak pengguna baru kita?
Benar: Berapa tingkat pertumbuhan pengguna baru secara bulanan (Month-over-Month) sepanjang tahun 2025?
Contoh pertanyaan bisnis yang memenuhi seluruh elemen SMART

"Faktor apa saja yang memengaruhi penurunan conversion rate pada pengguna aplikasi Android di wilayah Jabodetabek sebesar 5% selama periode Flash Sale Maret 2026?"

Keterangan:

Specific: Fokus pada "penurunan conversion rate" untuk "aplikasi Android" di "Jabodetabek". Bukan sekadar penjualan turun.
Measurable: Ada angka konkret yang ingin dianalisis, yaitu penurunan sebesar "5%".
Action-Oriented: Dengan mengetahui faktor penyebabnya misalnya bug pada versi Android tertentu atau kendala logistik di Jabodetabek, tim bisa langsung melakukan perbaikan teknis atau operasional.
Relevant: Penurunan konversi saat Flash Sale adalah masalah kritis bagi bisnis retail/e-commerce.
Time-bound: Dibatasi pada periode spesifik "Flash Sale Maret 2026".
2. Data Wrangling

Gathering Data
Pada tahap ini, Anda harus mengumpulkan dan memuat semua data yang dibutuhkan ke dalam format DataFrame.
Assessing Data
Pada tahap ini, Anda harus menilai kualitas dari data yang akan digunakan.
Minimal Anda mampu mengidentifikasi 2 dari beberapa permasalahan yang dapat muncul dalam data, seperti:
Missing value
Invalid value
Duplicate data 
Inaccurate value
Inconsistent value
Outlier, dan lain sebagainya.
Anda dapat menggunakan berbagai method dan function dalam library Python untuk menemukan permasalahan tersebut.
Setelah itu, Anda perlu menyebutkan solusi atau tindakan yang harus dilakukan di tahap selanjutnya, yakni cleaning data.
Cleaning Data
Pada tahap ini, Anda harus melakukan pembersihan data dari masalah yang Anda temukan di tahap Assessing Data.
3. Exploratory Data Analysis (EDA)

Anda harus melakukan eksplorasi data guna menjawab pertanyaan bisnis.

Minimal terdapat 2 pertanyaan bisnis yang ingin diselesaikan melalui proses EDA.
Anda dapat menggunakan berbagai method dan function dalam library Python untuk memahami data, seperti melihat rangkuman statistik, melakukan grouping dan agregasi untuk mendapatkan informasi tertentu, dan sebagainya.
Tahap selanjutnya ditujukan untuk melengkapi dan memperkuat proses eksplorasi Anda, yaitu melalui visualisasi data.

4. Visualization & Explanatory Analysis

Minimal terdapat 2 buah visualisasi data untuk menjawab pertanyaan bisnis yang telah dibuat.
Pastikan setiap pertanyaan bisnis terjawab oleh minimal 1 visualisasi.
5. Conclusion & Recommendation

Minimal terdapat 2 buah kesimpulan dari hasil visualisasi data yang sekaligus menjawab pertanyaan bisnis yang telah dibuat.
Pastikan ada kesimpulan untuk setiap pertanyaan bisnis.
Buat minimal 1 rekomendasi akhir berupa action item dari kesimpulan yang telah didapatkan.

Kriteria 3: Proses Analisis Dibuat dalam Notebook yang Rapi
Pada submission ini, Anda harus mengerjakan proyek analisis data menggunakan template proyek yang telah disediakan. Tujuannya supaya proyek yang dibuat terdokumentasi dengan rapi. Template yang dimaksud dapat diakses pada tautan berikut: templat notebook.
https://colab.research.google.com/drive/144WFnMMqvTAnGG-Qj5pUuVAYtCHGJbcp

Kriteria 4: Membuat Dashboard Sederhana Menggunakan Streamlit
Setelah melakukan proses analisis, selanjutnya Anda wajib membuat dashboard sebagai media untuk menyampaikan hasil analisis data secara interaktif. Pada proyek ini, Anda dapat membuat dashboard dengan streamlit mirip seperti materi latihan sebelumnya. Selain itu, pastikan bahwa dashboard Anda buat dapat berjalan dengan lancar di local.


c. penilaian 

Submission Anda akan dinilai oleh Reviewer guna menentukan kebenaran submission yang dikerjakan. Supaya bisa lulus dari kelas ini, proyek Anda mesti memenuhi seluruh kriteria yang ada. Apabila ada ketentuan dalam kriteria yang belum terpenuhi, proyek Anda akan kami tolak.

Submission Anda akan dinilai oleh Reviewer dengan penilaian bintang berskala 1-5. Untuk mendapatkan nilai tinggi, Anda bisa menerapkan beberapa saran berikut:

Memberikan dokumentasi menggunakan markdown/text cell pada notebook (.ipynb) untuk menjelaskan setiap tahapan analisis data. 
Membuat visualisasi data yang baik dan efektif dengan menerapkan prinsip desain dan integritas.
Deploy dashboard ke dalam streamlit cloud.
Menerapkan teknik analisis lanjutan seperti RFM analysis, geospatial analysis, clustering, dll. (Tanpa menggunakan algoritma machine learning).
Catatan: Pastikan teknik analisis lanjutan yang dilakukan relevan dengan datasetyang digunakan.
RFM Analysis, bertujuan mengelompokkan pelanggan berdasarkan perilaku pembelian mereka dengan memperhatikan tiga faktor utama:
Recency: Menghitung jumlah hari sejak terakhir kali pelanggan melakukan pembelian.
Frequency: Menghitung jumlah total transaksi yang dilakukan oleh pelanggan dalam periode tertentu.
Monetary: Menghitung total pengeluaran pelanggan dalam periode tersebut.
Anda dapat melihat contoh implementasi kodenya pada submodul Latihan Membuat Visualisasi Data.
Geospatial Analysis, bertujuan menganalisis data berdasarkan lokasi geografis untuk mengidentifikasi tren atau pola tertentu di suatu wilayah. Anda bisa menggunakan package seperti GeoPandas atau folium untuk membuat peta yang menampilkan distribusi data berdasarkan lokasi.
Clustering, bertujuan mengelompokkan data ke dalam grup berdasarkan karakteristik tertentu tanpa menggunakan algoritma machine learning. Berikut adalah beberapa metode clusteringyang bisa diterapkan:
Manual Grouping: Menentukan kriteria pengelompokan berdasarkan aturan bisnis atau pemahaman domain, seperti mengelompokkan pelanggan berdasarkan rentang usia, pendapatan, atau jumlah transaksi.
Binning: Menggunakan teknik binning untuk membagi data ke dalam interval atau kategori tertentu.
Berikut adalah detail penilaian submission:

Semua ketentuan wajib terpenuhi, tetapi terdapat indikasi kecurangan atau plagiasi dalam mengerjakan submission.
Semua ketentuan wajib terpenuhi, tetapi tidak menerapkan saran sama sekali.
Semua ketentuan wajib terpenuhi dan menerapkan minimal 1 saran di atas.
Semua ketentuan wajib terpenuhi dan menerapkan minimal 3 saran di atas.
Semua ketentuan wajib terpenuhi dan menerapkan semua saran di atas.

D. ketentuan berkas submission 
Berikut merupakan beberapa poin yang perlu diperhatikan ketika mengirimkan submission.

Berkas submission yang dikirim merupakan folder proyek analisis data dalam format ZIP. Pastikan di dalamnya terdapat berkas-berkas berikut.
Dataset yang digunakan dalam proses analisis data.
Berkas Jupyter Notebook atau Colab Notebook (.ipynb). Pastikan berkas notebook tersebut sudah dijalankan.
Berkas Python (.py) yang digunakan untuk membuat dashboard dengan streamlit.
Berkas requirements.txt yang berisi berbagai library yang digunakan dalam proses analisis data. 
Berkas Markdown (README.md) yang berisi cara menjalankan dashboard (contoh: dicoding collection dashboard).
Jika Anda menerapkan saran pertama, pastikan Anda memberikan rangkuman berupa insight yang diperoleh dari setiap tahapan analisis yang telah dilakukan, mulai dari Gathering Data hingga Explanatory Analysis.
Jika Anda menerapkan saran kedua, pastikan seluruh visualisasi yang dibuat telah menerapkan prinsip desain dan integritas.
Jika Anda menerapkan saran ketiga, tuliskan tautan untuk dashboard tersebut dalam berkas url.txt.
Jika Anda menerapkan saran keempat, pastikan untuk menulis penjelasan atau tujuan dari teknik analisis yang dilakukan dalam markdown/text cell pada berkas Jupyter Notebook atau Colab Notebook.
Berikut merupakan struktur direktori submissionyang kami sarankan.
submission
├───dashboard
| ├───main_data.csv
| └───dashboard.py
├───data
| ├───data_1.csv
| └───data_2.csv
├───notebook.ipynb
├───README.md
└───requirements.txt
└───url.txt


E. Tips 
Tips
Berikut beberapa tips yang perlu Anda perhatikan.

Berikut merupakan beberapa cheat sheet yang dapat membantu Anda dalam mengerjakan proyek ini.
Pandas cheat sheet
Matplotlib cheat sheet
Seaborn cheat sheet
Streamlit cheat sheet
Berikut merupakan panduan dalam pembuatan berkas markdown (.md): Github Guides: Mastering Markdown.
Berikut merupakan panduan dalam membuat akun streamlit: Sign up for Streamlit Community Cloud. 
Berikut merupakan panduan dalam men-deploy streamlit app: Deploy a streamlit app.
Untuk membuat file requirements.txt terdapat beberapa cara, bisa menggunakan pip freeze atau pipreqs. Berikut cara penggunaan dan perbedaannya.

pip freeze
pip freeze menghasilkan daftar semua libraryPython yang diinstal di lingkungan saat ini beserta versinya.
 pip freeze requirements.txt
pipreqs
pipreqs menghasilkan file requirements.txt yang hanya mencantumkan library yang digunakan dalam proyek berdasarkan impor yang ada dalam file kode.
pipreqs /path/to/your/project
Tentunya kedua cara tersebut memiliki kelebihan dan kekurangan, untuk mengetahui lebih lengkap terkait freeze dan pipreqs Anda dapat membaca di tautan berikut: Ternyata Mengelola Dependensi Proyek Python Semudah Ini, lo!.


Submission Anda akan Ditolak bila
Kriteria wajib tidak terpenuhi.
Ketentuan berkas submission tidak terpenuhi.
Melakukan kecurangan seperti tindakan plagiarisme.


Forum Diskusi
Jika mengalami kesulitan, Anda bisa menanyakan langsung ke forum diskusi https://www.dicoding.com/academies/555/discussions. 



Ketentuan Proses Review
Beberapa hal yang perlu Anda ketahui mengenai proses review:

Tim Reviewer akan mengulas submission Anda dalam waktu selambatnya 3 (tiga) hari kerja (tidak termasuk Sabtu, Minggu, dan hari libur nasional).
Tidak disarankan untuk melakukan submit berkali-kali karena akan memperlama proses penilaian.
Anda akan mendapatkan notifikasi hasil review submission via email. Status submission juga bisa dilihat dengan mengecek di halaman submission.
