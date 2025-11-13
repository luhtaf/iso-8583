# ISO 8583 Simulator

Aplikasi simulasi ISO 8583 yang dapat menerima input pesan ISO 8583 dan mengirimkannya ke server.

## Fitur

- **Parser ISO 8583**: Parsing pesan ISO 8583 dengan bitmap dan fields
- **Builder ISO 8583**: Membuat pesan ISO 8583 dari MTI dan fields
- **Sender**: Mengirim pesan ke server via TCP/IP
- **GUI Interface**: Interface grafis yang mudah digunakan

## Instalasi

```bash
# Install dependencies (jika ada yang ditambahkan di masa depan)
pip install -r requirements.txt
```

## Cara Penggunaan

### Menjalankan Aplikasi

```bash
python iso8583_simulator.py
```

### Menggunakan GUI

1. **Connection Settings**:
   - Host: Alamat server tujuan (default: localhost)
   - Port: Port server (default: 8583)
   - Timeout: Timeout koneksi dalam detik (default: 30)
   - Use Length Header: Centang jika server menggunakan 2-byte length header

2. **Input Message**:
   - **Raw Message**: Masukkan pesan ISO 8583 lengkap dalam format string
   - **Fields (JSON)**: Masukkan MTI dan fields dalam format JSON

3. **Actions**:
   - **Parse Message**: Parsing pesan raw ISO 8583
   - **Build Message**: Membuat pesan dari MTI dan fields
   - **Send Message**: Kirim pesan ke server
   - **Clear**: Bersihkan output

### Contoh Pesan

#### Raw Message
```
0200B238000102C080000000000000001000161234567890123456000000100000
```

#### Fields JSON
```json
{
  "2": "1234567890123456",
  "3": "000000",
  "4": "000000100000",
  "11": "123456",
  "41": "TERM0001",
  "42": "MERCHANT000001"
}
```

## Struktur File

- `iso8583_parser.py`: Class untuk parsing dan building pesan ISO 8583
- `iso8583_sender.py`: Class untuk mengirim pesan via TCP/IP
- `iso8583_simulator.py`: Aplikasi GUI utama
- `test_server.py`: Server sederhana untuk testing (opsional)

## Format ISO 8583

### Apa itu ISO 8583?

ISO 8583 adalah standar internasional untuk transaksi kartu keuangan (financial transaction card). Standar ini mendefinisikan format pesan yang digunakan untuk komunikasi antara ATM, POS (Point of Sale), dan sistem perbankan.

### Perbedaan Versi ISO 8583

#### ISO 8583:1987 (Versi 0)
- **Versi pertama** yang diterbitkan
- **Encoding**: ASCII text
- **Bitmap**: 64 atau 128 bits
- **Field definitions**: Lebih sederhana dan terbatas
- **Kelemahan**: 
  - Kurang fleksibel untuk data kompleks
  - Terbatas dalam menangani data EMV chip
  - Tidak mendukung Unicode
- **Penggunaan**: Sudah jarang digunakan, digantikan versi lebih baru

#### ISO 8583:1993 (Versi 1)
- **Perbaikan dari versi 1987**
- **Encoding**: ASCII atau EBCDIC
- **Fitur tambahan**:
  - Definisi field lebih lengkap
  - Penambahan field untuk keamanan
  - Dukungan lebih baik untuk PIN encryption
- **Bitmap**: 64 atau 128 bits (sama seperti versi 1987)
- **Field baru**: 
  - Field 53 (Security Control Info)
  - Field 96 (Message Security Code)
- **Penggunaan**: Masih banyak digunakan di sistem lama
- **Kelemahan**: 
  - Belum optimal untuk transaksi chip card (EMV)
  - Kurang mendukung data kompleks

#### ISO 8583:2003 (Versi 2)
- **Versi modern** dan paling lengkap
- **Encoding**: Binary, ASCII, atau EBCDIC
- **Fitur utama**:
  - **Full EMV support**: Field 55 untuk ICC/chip data
  - **Private fields**: Field 100-127 untuk customisasi
  - **Bitmap extension**: Mendukung hingga 192 bits (3 bitmaps)
  - **Data elements baru**: Lebih dari 200 field didefinisikan
  - **Keamanan lebih baik**: Mendukung 3D Secure, tokenization
- **Peningkatan**:
  - Dukungan contactless transactions
  - Mobile payment support
  - QR code payment integration
  - Enhanced security features
- **Penggunaan**: Standar modern, digunakan untuk sistem baru
- **Field khusus**:
  - Field 55: ICC System Related Data (EMV)
  - Field 123: POS Data Code
  - Field 127: Private data (network specific)

### Perbandingan Ringkas

| Aspek | 1987 (v0) | 1993 (v1) | 2003 (v2) |
|-------|-----------|-----------|-----------|
| **Tahun** | 1987 | 1993 | 2003 |
| **Encoding** | ASCII | ASCII/EBCDIC | Binary/ASCII/EBCDIC |
| **Max Bitmap** | 128 bits | 128 bits | 192 bits |
| **EMV Support** | ❌ Tidak | ⚠️ Terbatas | ✅ Penuh |
| **Field Count** | ~100 | ~128 | ~200+ |
| **Contactless** | ❌ Tidak | ❌ Tidak | ✅ Ya |
| **Mobile Pay** | ❌ Tidak | ❌ Tidak | ✅ Ya |
| **Security** | Basic | Medium | Advanced |
| **Penggunaan** | Legacy | Umum | Modern/Recommended |

### Rekomendasi

- **Sistem Baru**: Gunakan ISO 8583:2003 untuk fitur lengkap dan future-proof
- **Sistem Existing**: ISO 8583:1993 masih acceptable untuk backward compatibility
- **Migrasi**: Pertimbangkan upgrade ke 2003 untuk mendukung EMV dan keamanan modern

## Implementasi ISO 8583 di Indonesia

### 🏦 Industri Perbankan & Fintech

ISO 8583 adalah **tulang punggung sistem pembayaran elektronik di Indonesia**. Berikut implementasinya:

#### 1. **Jaringan ATM Nasional**

**ATM Bersama**
- Menghubungkan **100+ bank** di Indonesia
- Proses **jutaan transaksi per hari**
- Menggunakan ISO 8583:1993 dan ISO 8583:2003
- Transaksi: Tarik tunai, transfer, cek saldo, pembayaran

**PRIMA (Payment Routing and Infrastructure for Modern Transactions)**
- Jaringan switching nasional
- Menghubungkan **140+ bank** anggota
- Integrasi dengan **GPN (Gerbang Pembayaran Nasional)**
- Support: Debit card, prepaid card, e-money

**ALTO (ATM Link Tunggal Online)**
- Network sharing antar bank
- Fokus pada efisiensi infrastruktur ATM
- Menggunakan ISO 8583 untuk message switching

#### 2. **EDC/POS Terminal (Kartu Debit/Kredit)**

**Acquirer Domestik**
- **BCA**: Sistem EDC terbesar di Indonesia
- **Mandiri**: Mandiri Debit, LinkAja integration
- **BNI**: BNI e-Pay, BNI Debit
- **BRI**: BRIZZI, EDC merchant network
- Semua menggunakan ISO 8583 untuk otorisasi transaksi real-time

**Payment Gateway**
- **Midtrans (Gojek)**: ISO 8583 untuk card processing
- **Xendit**: Integration dengan acquiring bank
- **Doku**: Multi-channel payment gateway
- **Faspay**: Payment aggregator

#### 3. **E-Money & Digital Wallet**

**Uang Elektronik**
- **Flazz BCA**: Top-up, payment via ISO 8583
- **BRIZZI BRI**: Integration dengan ATM & EDC
- **TapCash BNI**: Transit payment system
- **Mandiri e-Money**: Multi-purpose e-wallet

**Digital Wallet (ISO 8583 untuk Card Linking)**
- **GoPay**: Card linking & top-up via bank
- **OVO**: Integration dengan bank issuer
- **DANA**: Transfer & payment processing
- **ShopeePay**: Card payment gateway

#### 4. **Gerbang Pembayaran Nasional (GPN)**

**Bank Indonesia Initiative**
- **Launch**: 2017 - standardisasi payment nasional
- **Protokol**: ISO 8583:2003 sebagai standard
- **Cakupan**: ATM, EDC, e-commerce, mobile banking
- **Tujuan**: 
  - Mengurangi ketergantungan pada jaringan internasional (Visa/Mastercard)
  - Efisiensi biaya transaksi domestik
  - Kedaulatan sistem pembayaran nasional
- **Implementasi**: 
  - Semua ATM wajib support GPN
  - EDC merchant wajib accept kartu GPN
  - Integrasi QRIS (QR Code Indonesian Standard)

#### 5. **Core Banking System**

**Bank Domestik**
- **Oracle FLEXCUBE**: Digunakan BCA, BNI, Mandiri
- **Temenos T24**: Bank-bank tier 2 & 3
- **Custom In-house**: Bank Mandiri (Mcashplus), BRI
- Semua menggunakan ISO 8583 untuk:
  - Inter-branch transactions
  - ATM network communication
  - Card management system
  - Real-time gross settlement (RTGS)

#### 6. **Transit Payment System**

**Transportasi Publik**
- **Transjakarta**: Flazz, BRIZZI, e-Money integration
- **MRT Jakarta**: Multi-card support via ISO 8583
- **KAI (Commuter Line)**: Multi-card payment
- **Tol (Highway)**: E-toll card interoperability

#### 7. **QRIS (Quick Response Code Indonesian Standard)**

**Integrasi dengan ISO 8583**
- Backend processing menggunakan ISO 8583
- QR code sebagai front-end interface
- Switching ke bank issuer via ISO 8583
- Merchant payment settlement

### 💡 Use Cases Nyata

| Skenario | Penjelasan ISO 8583 Flow |
|----------|---------------------------|
| **Tarik Tunai di ATM Bank Lain** | ATM → Acquiring Bank (ISO 8583) → ATM Bersama Switch (ISO 8583) → Issuing Bank → Response |
| **Bayar Pakai Kartu Debit di Merchant** | EDC → Acquiring Bank (ISO 8583) → GPN/PRIMA (ISO 8583) → Issuing Bank → Approval/Decline |
| **Transfer Antar Bank via ATM** | ATM → Bank A (ISO 8583) → Switching Network (ISO 8583) → Bank B → Confirmation |
| **Top-up E-Money di ATM** | ATM → Bank (ISO 8583) → E-Money Provider → Balance Update |
| **Card Linking di GoPay/OVO** | Wallet App → Gateway (ISO 8583) → Bank → Verification Response |

### 🎯 Kenapa Penting untuk Developer Indonesia?

1. **High Demand Skill**: 
   - Fintech companies butuh ISO 8583 developer
   - Core banking projects
   - Payment gateway integration

2. **Large Scale Systems**:
   - Handling millions of transactions daily
   - High availability & reliability requirements
   - Real-time processing

3. **Career Opportunities**:
   - Payment solution provider (Midtrans, Xendit, etc)
   - Bank IT division (BCA, Mandiri, BRI, BNI)
   - Switching company (PRIMA, ATM Bersama)
   - Fintech startups

4. **Competitive Salary**:
   - ISO 8583 specialist: 15-40 juta/bulan
   - Payment system architect: 40-80 juta/bulan
   - Rare skill dengan demand tinggi

### 📊 Market Size Indonesia

- **170+ juta kartu debit** beredar (Bank Indonesia, 2024)
- **20+ juta kartu kredit** aktif
- **100+ juta e-wallet** users
- **100+ ATM network** di seluruh Indonesia
- **Triliunan rupiah** transaksi per hari melalui ISO 8583

### Struktur Pesan ISO 8583

Setiap pesan ISO 8583 terdiri dari 3 komponen utama:

```
[MTI] [BITMAP] [DATA FIELDS]
```

#### 1. MTI (Message Type Indicator) - 4 digit

MTI menentukan jenis dan tujuan pesan. Format: `VVFF`

- **VV (Version)**: Versi ISO 8583
  - `01` = ISO 8583:1987
  - `02` = ISO 8583:1993
  - `03` = ISO 8583:2003
  
- **FF (Function)**: Fungsi pesan
  - **Digit pertama (Message Class)**:
    - `0` = Authorization (otorisasi transaksi)
    - `1` = Financial (transaksi keuangan)
    - `2` = File Action (operasi file)
    - `3` = Reversal (pembatalan)
    - `4` = Reconciliation (rekonsiliasi)
    - `5` = Chargeback (chargeback)
    - `6` = Administrative (administratif)
    - `7` = Fee Collection (pengumpulan biaya)
    - `8` = Network Management (manajemen jaringan)
    
  - **Digit kedua (Message Function)**:
    - `0` = Request (permintaan)
    - `1` = Request Response (respons permintaan)
    - `2` = Advice (notifikasi)
    - `3` = Advice Response (respons notifikasi)
    - `4` = Notification (pemberitahuan)

**Contoh MTI**:
- `0200` = Authorization Request (permintaan otorisasi)
- `0210` = Authorization Response (respons otorisasi)
- `0400` = Reversal Request (permintaan pembatalan)
- `0800` = Network Management Request

#### 2. BITMAP - 16 atau 32 hex characters

Bitmap adalah peta bit yang menunjukkan field mana saja yang ada dalam pesan.

**Primary Bitmap (64 bits = 16 hex chars)**:
- Bit 1-64 untuk field 1-64
- Bit 1 menunjukkan apakah ada Secondary Bitmap

**Secondary Bitmap (64 bits = 16 hex chars)** (opsional):
- Bit 65-128 untuk field 65-128

**Contoh**:
```
Bitmap Hex: B238000102C08000
Binary:     1011001000111000000000000000000100000010110000001000000000000000
             ^
             |-- Bit 1 = 1 (Secondary bitmap ada)
              ^
              |-- Bit 2 = 0 (Field 2 tidak ada)
               ^
               |-- Bit 3 = 1 (Field 3 ada)
```

#### 3. DATA FIELDS

Field-field data yang aktif sesuai bitmap. Setiap field memiliki format spesifik:

**Format Field**:

1. **FIXED (Panjang Tetap)**
   - Contoh: Field 3 (Processing Code) = 6 karakter
   - Data: `000000`

2. **LLVAR (Variable Length - 2 digit prefix)**
   - Prefix 2 digit menunjukkan panjang data
   - Contoh: Field 2 (PAN) max 19 karakter
   - Data: `161234567890123456` (16 = panjang, sisanya = data)

3. **LLLVAR (Variable Length - 3 digit prefix)**
   - Prefix 3 digit menunjukkan panjang data
   - Contoh: Field 48 (Additional Data) max 999 karakter
   - Data: `012Hello World!` (012 = panjang 12, sisanya = data)

### Field-field Umum ISO 8583

| Field | Nama | Type | Deskripsi |
|-------|------|------|-----------|
| 2 | PAN (Primary Account Number) | LLVAR | Nomor kartu |
| 3 | Processing Code | FIXED(6) | Kode jenis transaksi |
| 4 | Amount, Transaction | FIXED(12) | Jumlah transaksi |
| 7 | Transmission Date & Time | FIXED(10) | Waktu transmisi |
| 11 | STAN (System Trace Audit Number) | FIXED(6) | Nomor trace unik |
| 12 | Local Transaction Time | FIXED(6) | Waktu transaksi lokal |
| 13 | Local Transaction Date | FIXED(4) | Tanggal transaksi lokal |
| 18 | Merchant Type | FIXED(4) | Jenis merchant |
| 22 | POS Entry Mode | FIXED(3) | Cara input kartu |
| 25 | POS Condition Code | FIXED(2) | Kondisi POS |
| 32 | Acquiring Institution ID | LLVAR | ID institusi akuisisi |
| 35 | Track 2 Data | LLVAR | Data track 2 kartu |
| 37 | Retrieval Reference Number | FIXED(12) | Nomor referensi |
| 38 | Authorization ID Response | FIXED(6) | ID otorisasi |
| 39 | Response Code | FIXED(2) | Kode respons (00=sukses) |
| 41 | Card Acceptor Terminal ID | FIXED(8) | ID terminal |
| 42 | Card Acceptor ID Code | FIXED(15) | ID merchant |
| 43 | Card Acceptor Name/Location | FIXED(40) | Nama/lokasi merchant |
| 48 | Additional Data | LLLVAR | Data tambahan |
| 49 | Currency Code | FIXED(3) | Kode mata uang |
| 52 | PIN Data | FIXED(16) | Data PIN terenkripsi |
| 55 | ICC Data (EMV) | LLLVAR | Data chip EMV |

### Response Codes (Field 39)

| Code | Deskripsi |
|------|-----------|
| 00 | Approved/Successful |
| 01 | Refer to card issuer |
| 03 | Invalid merchant |
| 05 | Do not honor |
| 12 | Invalid transaction |
| 13 | Invalid amount |
| 14 | Invalid card number |
| 30 | Format error |
| 51 | Insufficient funds |
| 54 | Expired card |
| 55 | Incorrect PIN |
| 91 | Issuer unavailable |

### Contoh Pesan Lengkap

```
0200B238000102C080000000000000001000161234567890123456000000100000
```

**Breakdown**:
```
0200                           → MTI: Authorization Request
B238000102C08000               → Bitmap (Primary)
00000000000000001000           → Bitmap (Secondary)
161234567890123456             → Field 2: PAN (16 digits)
000000                         → Field 3: Processing Code
000000100000                   → Field 4: Amount (100000 = 1000.00)
... (fields lainnya)
```

### Field Types
- **FIXED**: Panjang tetap
- **LLVAR**: Variable dengan 2-digit length prefix
- **LLLVAR**: Variable dengan 3-digit length prefix

## Testing

Untuk testing, gunakan `test_server.py` untuk membuat server echo sederhana:

```bash
python test_server.py
```

## Catatan

- Aplikasi ini menggunakan format ISO 8583 yang disederhanakan
- Sesuaikan field formats di `iso8583_parser.py` sesuai kebutuhan
- Pastikan server tujuan sudah berjalan sebelum mengirim pesan
