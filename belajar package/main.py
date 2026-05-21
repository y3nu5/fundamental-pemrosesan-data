from operations import calculate_area

def main():

    Length = int(input("Masukkan panjang: "))
    Width = int(input("Masukkan lebar: "))
    area = calculate_area(Length, Width)
    print(f"Luas persegi panjang adalah: {area}")

# jika file ini dijalankan langsung, maka fungsi main() akan dieksekusi, kalau hanya diimport, maka fungsi main() tidak akan dieksekusi
if __name__ == "__main__":
    main()