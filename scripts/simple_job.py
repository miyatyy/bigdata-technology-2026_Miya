from pyspark.sql import SparkSession

# Membuat session Spark tanpa menggunakan tanda backslash (\) untuk menghindari error spasi
spark = SparkSession.builder.appName("SimpleJob").getOrCreate()

# Data sederhana untuk diuji
data = [("A", 10), ("B", 20), ("A", 30)]
columns = ["category", "value"]

# Membuat DataFrame
df = spark.createDataFrame(data, columns)

# Melakukan agregasi (menjumlahkan nilai berdasarkan kategori)
print("HASIL AGREGASI SPARK:")
df.groupBy("category").sum("value").show()

# Menutup session
spark.stop()