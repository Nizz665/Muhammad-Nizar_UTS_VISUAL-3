import mysql.connector

class crud_jenis:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='dbvisual3_2310010247'
        )

    def simpanJenisikan(self, id_jenis, nama_jenis):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO jenis_ikan(id_jenisikan, nama_jenisikan) VALUES (%s, %s)",
            (id_jenis, nama_jenis)
        )
        self.koneksi.commit()
        aksi.close()

    def ubahJenisikan(self, id_jenis, nama_jenis):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE jenis_ikan SET nama_jenisikan=%s WHERE id_jenisikan=%s",
            (nama_jenis, id_jenis)
        )
        self.koneksi.commit()
        aksi.close()

    def hapusJenisikan(self, id_jenis):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM jenis_ikan WHERE id_jenisikan=%s",
            (id_jenis,)
        )
        self.koneksi.commit()
        aksi.close()

    def tampilJenisikan(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM jenis_ikan")
        hasil = aksi.fetchall()
        aksi.close()
        return hasil



class crud_ikan:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='dbvisual3_2310010247'
        )
    def simpanIkan(self, id_ikan, id_jenisikan, nama_ikan):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO ikan (id_ikan, id_jenisikan, nama_ikan) VALUES (%s, %s, %s)",
        (id_ikan, id_jenisikan, nama_ikan))
        self.koneksi.commit()
        aksi.close()

    def ubahIkan(self, id_ikan, id_jenisikan, nama_ikan):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE ikan SET id_jenisikan=%s, nama_ikan=%s WHERE id_ikan=%s",
        (id_jenisikan, nama_ikan, id_ikan))
        self.koneksi.commit()
        aksi.close()

    def hapusIkan(self, id_ikan):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM ikan WHERE id_ikan=%s", (id_ikan,))
        self.koneksi.commit()
        aksi.close()

    def tampilIkan(self):
        aksi = self.koneksi.cursor()
        aksi.execute("""
            SELECT ikan.id_ikan, ikan.nama_ikan, jenis_ikan.nama_jenisikan
            FROM ikan
            JOIN jenis_ikan ON ikan.id_jenisikan = jenis_ikan.id_jenisikan
            """)
        hasil = aksi.fetchall()
        aksi.close()
        return hasil

class crud_alattangkap:
    def __init__(self):
        # Koneksi ke database
        self.koneksi = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='dbvisual3_2310010247'  # ganti sesuai nama database kamu
        )

        # === FUNGSI SIMPAN DATA =======
    def simpanAlatTangkap(self, id_alat, nama_alat, jumlah):
        aksi = self.koneksi.cursor()
        sql = "INSERT INTO alat_tangkap (id_alattangkap, nama_alattangkap, jumlah) VALUES (%s, %s, %s)"
        val = (id_alat, nama_alat, jumlah)
        aksi.execute(sql, val)
        self.koneksi.commit()
        aksi.close()

        # === FUNGSI UBAH DATA =========
    def ubahAlatTangkap(self, id_alat, nama_alat, jumlah):
        aksi = self.koneksi.cursor()
        sql = "UPDATE alat_tangkap SET nama_alattangkap=%s, jumlah=%s WHERE id_alattangkap=%s"
        val = (nama_alat, jumlah, id_alat)
        aksi.execute(sql, val)
        self.koneksi.commit()
        aksi.close()

        # === FUNGSI HAPUS DATA ========
    def hapusAlatTangkap(self, id_alat):
        aksi = self.koneksi.cursor()
        sql = "DELETE FROM alat_tangkap WHERE id_alattangkap=%s"
        val = (id_alat,)
        aksi.execute(sql, val)
        self.koneksi.commit()
        aksi.close()

        # === FUNGSI TAMPIL DATA =======
    def tampilAlatTangkap(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT id_alattangkap, nama_alattangkap, jumlah FROM alat_tangkap ORDER BY id_alattangkap ASC")
        hasil = aksi.fetchall()
        aksi.close()
        return hasil

class crud_kawasan:
    def __init__(self):
        # sesuaikan koneksi dengan database kamu
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual3_2310010247",
        )
        self.cursor = self.conn.cursor()

    def simpanKawasan(self, id_kawasan, nama, luas, jenis):
        sql = "INSERT INTO kawasan_budidaya (id_kawasanbudidaya, nama_kawasanbudidaya, luas_kawasanbudidaya, jenis_budidaya) VALUES (%s, %s, %s, %s)"
        val = (id_kawasan, nama, luas, jenis)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def ubahKawasan(self, id_kawasan, nama, luas, jenis):
        sql = "UPDATE kawasan_budidaya SET nama_kawasanbudidaya=%s, luas_kawasanbudidaya=%s, jenis_budidaya=%s WHERE id_kawasanbudidaya=%s"
        val = (nama, luas, jenis, id_kawasan)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def hapusKawasan(self, id_kawasan):
        sql = "DELETE FROM kawasan_budidaya WHERE id_kawasanbudidaya=%s"
        val = (id_kawasan,)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def tampilKawasan(self):
        sql = "SELECT * FROM kawasan_budidaya"
        self.cursor.execute(sql)
        return self.cursor.fetchall()
