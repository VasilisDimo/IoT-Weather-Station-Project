<div align="center">

# 🤖 Robotonio IoT: AI & Wi-Fi Weather Station 🌤️

### 🚀 An Intelligent Embedded Weather Station Powered by MicroPython

<p align="center">
  <img src="https://img.shields.io/badge/MicroPython-2b2728?style=for-the-badge&logo=micropython&logoColor=white" alt="MicroPython">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="MIT License">
</p>

</div>

---

### 📝 Περιγραφή (Project Overview)

Το **Robotonio IoT** είναι ένας έξυπνος μετεωρολογικός σταθμός βασισμένος σε **MicroPython**. Η συσκευή συλλέγει δεδομένα περιβάλλοντος σε πραγματικό χρόνο (Θερμοκρασία/Υγρασία), διαχειρίζεται εξωτερικά hardware modules και είναι έτοιμη για σύνδεση σε **Wi-Fi** και **AI** υπηρεσίες για έξυπνη επεξεργασία των μετρήσεων.

---

### ⚙️ Χαρακτηριστικά (Features)

* 🌡️ **Real-time Monitoring:** Συνεχής καταγραφή δεδομένων μέσω του αισθητήρα DHT11 ανά 20 δευτερόλεπτα.
* 🧩 **Modular Architecture:** Ο κώδικας είναι πλήρως οργανωμένος σε ανεξάρτητα custom modules για κάθε hardware εξάρτημα.
* 🌐 **Wi-Fi & AI Ready:** Υποδομή για ασύρματη μετάδοση δεδομένων και ανάλυση καιρού.

---

### 🛠️ Hardware & Pinout

| Εξάρτημα | Pin στον Κώδικα | Λειτουργία |
| :--- | :---: | :--- |
| **DHT11 Sensor** | `GPIO 15` | Αισθητήρας Θερμοκρασίας & Υγρασίας |
| **Red LED** | `GPIO 14` | Ένδειξη Comfort Index (Κόκκινο) |
| **Green LED** | `GPIO 13` | Ένδειξη Comfort Index (Πράσινο) |
| **Blue LED** | `GPIO 12` | Ένδειξη Comfort Index (Μπλε) |
| **Servo Motor** | `GPIO 10` | Μηχανικός δείκτης (PWM @ 50Hz) |

---

### 💻 Δομή Custom Modules (Code Structure)

Για την καλύτερη οργάνωση και επαναχρησιμοποίηση του κώδικα, η διαχείριση του hardware έχει σπαστεί στα εξής modules:

* 📦 **`lcd` module**: Αναλαμβάνει την αρχικοποίηση και την εκτύπωση των μετρήσεων στην οθόνη.
* 📦 **`servo` module**: Μετατρέπει τις τιμές της θερμοκρασίας σε μοίρες για τη μηχανική κίνηση του servo.
* 📦 **`rgb` module**: Διαχειρίζεται τα pins των LED και υπολογίζει το χρώμα βάσει του δείκτη άνεσης (Comfort Index).

---

### 🚀 Οδηγίες Χρήσης (Quick Start)

1. **Συνδεσμολογία:** Συνδέστε τα εξαρτήματα στις αντίστοιχες ακίδες σύμφωνα με τον πίνακα **Hardware & Pinout**.
2. **Μεταφόρτωση:** Ανεβάστε τα modules `lcd.py`, `rgb.py`, `servo.py` μαζί με το κεντρικό script (`main.py`) στον μικροελεγκτή σας (Raspberry Pi Pico W).
3. **Εκτέλεση:** Μόλις τροφοδοτηθεί η πλακέτα, το project ξεκινά αυτόματα τη δειγματοληψία.

---

### 📜 Άδεια Χρήσης (License)

Αυτό το project προστατεύεται από την άδεια χρήσης **MIT License**.
