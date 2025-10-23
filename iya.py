nama = input("masukkan nama karyawan : ")
gol_jab = input("masukkan golongan jabatan : [1/2/3] ")
pen = input("masukkan pendidikan : [SMA/D1/D3/S1] ")
jumlah_jamker = int(input("masukkan jumlah jam kerja : "))

gaji = 300000

if gol_jab == "3":
    hasilJ = (15/100) * gaji
    if pen == "S1" or pen == "s1":
        hasilP = (30/100) * gaji
    elif pen == "D3" or pen == "d3":
        hasilP = (20/100) * gaji
    elif pen == "D1" or pen == "d1":
        hasilP = (5/100) * gaji
    elif pen == "SMA" or pen == "sma":
        hasilP = (2.5/100) * gaji
elif gol_jab == "2":
    hasilJ = (10/100) * gaji
    if pen == "S1" or pen == "s1":
        hasilP = (30/100) * gaji
    elif pen == "D3" or pen == "d3":
        hasilP = (20/100) * gaji
    elif pen == "D1" or pen == "d1":
        hasilP = (5/100) * gaji
    elif pen == "SMA" or pen == "sma":
        hasilP = (2.5/100) * gaji
elif gol_jab == "1":
    hasilJ = (5/100) * gaji
    if pen == "S1" or pen == "s1":
        hasilP = (30/100) * gaji
    elif pen == "D3" or pen == "d3":
        hasilP = (20/100) * gaji
    elif pen == "D1" or pen == "d1":
        hasilP = (5/100) * gaji
    elif pen == "SMA" or pen == "sma":
        hasilP = (2.5/100) * gaji
else:
    hasilP = 0
    hasilJ = 0

if jumlah_jamker >= 8 :
    hasilL = (3500 * jumlah_jamker) - (3500 * 8)
else:
    hasilL = 0

print("Nama Karyawan : " ,nama)
print("Honor yang diterima : ")
print("Tunjangan Jabatan : ",+int(hasilJ))
print("Tunjangan Pendidikan : ",+int(hasilP))
print("Tunjangan Lembur : ", +int(hasilL))
print("Total Gaji : ",int(hasilJ + hasilP + hasilL))