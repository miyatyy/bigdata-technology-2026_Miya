from pymongo import MongoClient

# Pastikan PASTE_CONNECTION_STRING_DI_SINI sudah diganti dengan string dari Atlas
uri = "mongodb+srv://miyatyy:miya140203@cluster0.muvshl9.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(uri)
    # Perintah ini akan memaksa koneksi untuk melakukan pengecekan ke server
    client.admin.command('ping') 
    print("Koneksi berhasil!")
    print("Daftar Database:", client.list_database_names())
except Exception as e:
    print("Koneksi gagal karena:", e)