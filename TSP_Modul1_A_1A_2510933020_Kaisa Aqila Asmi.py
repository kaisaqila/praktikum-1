input ("Nim : ")
input ("Nama : ")
input ("Kelompok : ")
input ("Asisten Pembimbing : ")

AB = int(input("nilai AB adalah ="))
CD = int(input("nilai CD adalah ="))

total_pemakaian_2_bulan = AB + CD 
print (f" Total pemakaian kWh dalam 2 bulan adalah = {total_pemakaian_2_bulan}kWh")

#biaya energi masing-masing bulan
biaya_energi = 1500
biaya_bulan1 = biaya_energi * AB
biaya_bulan2 = biaya_energi * CD
print (f" Biaya energi yang dikeluarkan pada masing-masing bulan adalah {biaya_bulan1} dan {biaya_bulan2} ")

#biaya yang dikeluarkan
biaya_beban = 20000*2
biaya_total = biaya_bulan1 + biaya_bulan2
print (f" Biaya total yang dikeluarkan selama 2 bulan sebelum adanya pajak dan administrasi adalah = {biaya_total}")

#pajak kedua bulan
pajak1 = 5/100  * biaya_bulan1
pajak2 = 5/100 * biaya_bulan2
total_pajak = pajak1 + pajak2 
print (f" Total pajak yang dikeluarkan kedua bulan adalah = {total_pajak}")

#biaya admin
total_admin = 2/100 * (biaya_total + total_pajak + biaya_beban)
print (f" Total biaya administrasi  yang dikeluarkan pada kedua bulan adalah = {total_admin}")

#total tagihan
total_tagihan = biaya_bulan1 + biaya_bulan2 + total_admin
print (f" Total tagihan dari biaya yang dikeluarkan pada total kedua bulan adalah = {total_tagihan}")
