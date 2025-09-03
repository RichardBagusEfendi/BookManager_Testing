package org.example;

public class Main {
    public static void main(String[] args) {
        // Membuat objek BookManager
        BookManager manager = new BookManager();

        // Menambahkan beberapa buku
        manager.addBook(new Book("Pemrograman Java", "Andi", 2020));
        manager.addBook(new Book("Struktur Data", "Budi", 2019));
        manager.addBook(new Book("Algoritma", "Andi", 2021));
        manager.addBook(new Book("Basis Data", "Citra", 2020));

        // Menampilkan semua buku
        System.out.println("=== Daftar Semua Buku ===");
        manager.getAllBooks().forEach(System.out::println);

        // Mencari buku berdasarkan penulis
        System.out.println("\n=== Buku oleh Andi ===");
        manager.findBooksByAuthor("Andi").forEach(System.out::println);

        // Mencari buku berdasarkan tahun
        System.out.println("\n=== Buku tahun 2020 ===");
        manager.findBooksByYear(2020).forEach(System.out::println);

        // Mengecek apakah buku tertentu ada
        String judulCek = "Struktur Data";
        System.out.println("\nApakah \"" + judulCek + "\" ada? " + manager.containsBook(judulCek));

        // Menghapus buku
        System.out.println("\nMenghapus buku: " + judulCek);
        manager.removeBook(judulCek);

        // Menampilkan semua buku setelah penghapusan
        System.out.println("\n=== Daftar Buku setelah penghapusan ===");
        manager.getAllBooks().forEach(System.out::println);

        // Menampilkan jumlah buku
        System.out.println("\nJumlah buku saat ini: " + manager.getBookCount());

        // Menghapus semua buku
        manager.clearAllBooks();
        System.out.println("\nJumlah buku setelah clearAllBooks: " + manager.getBookCount());
    }
}
