<div align="center">

# 🤖 Robotonio IoT: AI & Wi-Fi Weather Station 🌤️

### 🚀 An Intelligent Embedded Weather Station Powered by MicroPython

<p align="center">
  <img src="https://img.shields.io/badge/MicroPython-2b2728?style=for-the-badge&logo=micropython&logoColor=white" alt="MicroPython">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/IoT-Embedded-orange?style=for-the-badge" alt="IoT">
</p>

</div>

---

### 📝 Περιγραφή (Project Overview)

Το **Robotonio IoT** είναι ένας έξυπνος μετεωρολογικός σταθμός βασισμένος σε **MicroPython**. Η συσκευή συλλέγει δεδομένα περιβάλλοντος σε πραγματικό χρόνο, υπολογίζει τον δείκτη άνεσης (Comfort Index), ελέγχει μηχανικά και οπτικά υποσυστήματα (Servo, RGB LED, LCD), ενώ είναι σχεδιασμένη να αξιοποιεί συνδεσιμότητα **Wi-Fi** και **AI** για την έξυπνη ανάλυση και πρόγνωση των τοπικών κλιματικών συνθηκών.

---

### ⚙️ Χαρακτηριστικά (Features)

* 🌡️ **Real-time Monitoring:** Συνεχής καταγραφή θερμοκρασίας και υγρασίας με δειγματοληψία ανά 20 δευτερόλεπτα.
* 🌈 **Visual Comfort Index:** Αυτόματος υπολογισμός του επιπέδου άνεσης βάσει των τιμών και οπτική ένδειξη μέσω RGB LED.
* 📺 **Smart Display:** Δυναμική προβολή των μετρήσεων (Temp/Hum) και του Comfort Index σε οθόνη LCD.
* 📐 **Mechanical Feedback:** Έλεγχος Servo Motor μέσω PWM (50Hz), ο οποίος κινείται αναλογικά με τις μεταβολές της θερμοκρασίας.
* 🌐 **Wi-Fi & AI Integrated:** Υποδομή για ασύρματη μετάδοση δεδομένων στο cloud και επεξεργασία μέσω αλγορίθμων AI.

---

### 🛠️ Hardware & Pinout <img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbDVtcHBmdm5hZ2EwdW84aGlwZm05YWZicW5tNm8wbW42MmNpMmN4MiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/S60CrN9iHAQp29pX9m/giphy.gif" width="25">

Η συνδεσμολογία των εξαρτημάτων με τον μικροελεγκτή (Raspberry Pi Pico W) έχει οριστεί ως εξής:

| Εξάρτημα | Pin στον Κώδικα | Λειτουργία |
| :--- | :---: | :--- |
| **DHT11 Sensor** | `GPIO 15` | Αισθητήρας Θερμοκρασίας & Υγρασίας |
| **Red LED** | `GPIO 14` | Ένδειξη Comfort Index (Κόκκινο) |
| **Green LED** | `GPIO 13` | Ένδειξη Comfort Index (Πράσινο) |
| **Blue LED** | `GPIO 12` | Ένδειξη Comfort Index (Μπλε) |
| **Servo Motor** | `GPIO 10` | Μηχανικός δείκτης (PWM @ 50Hz) |
| **LCD Screen** | `I2C Pins` | Προβολή μηνυμάτων & μετρήσεων |

---

### 💻 Δομή Κώδικα (Code Structure)

Το project ακολουθεί modular αρχιτεκτονική για την καλύτερη διαχείριση του hardware. Ο κεντρικός βρόχος (`main.py`) επικοινωνεί με τα εξής υποσυστήματα:
*   `lcd.py`: Αναλαμβάνει την αρχικοποίηση (`init()`) και την εκτύπωση των μετρήσεων στην οθόνη (`puts()`).
*   `rgb.py`: Διαχειρίζεται τα pins των LED και υπολογίζει το χρώμα βάσει του δείκτη άνεσης (`comfort_color()`).
*   `servo.py`: Μετατρέπει τις τιμές της θερμοκρασίας σε μοίρες για τη μηχανική κίνηση του servo (`from_temp()`).

---

### 🚀 Οδηγίες Χρήσης (Quick Start)

1. **Συνδεσμολογία:** Συνδέστε τα hardware εξαρτήματα στις αντίστοιχες ακίδες σύμφωνα με τον πίνακα **Hardware & Pinout**.
2. **Μεταφόρτωση Αρχείων:** Ανεβάστε τα αρχεία `lcd.py`, `rgb.py`, `servo.py` και το κεντρικό script στον μικροελεγκτή σας χρησιμοποιώντας το Thonny.
3. **Εκτέλεση:** Τροφοδοτήστε τη πλακέτα. Η οθόνη θα εμφανίσει το μήνυμα `"Robotonio IoT Starting..."` και θα ξεκινήσει η καταγραφή!

---

<div align="center">

🗣️ **Αν σου φάνηκε χρήσιμο το project, κάνε ένα ⭐ στο repository!**

</div>
