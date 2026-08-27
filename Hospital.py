import sqlite3

connection = sqlite3.connect("HospitalManagement.db")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("DROP TABLE IF EXISTS TableName;")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Doctors (
        doctorid INTEGER PRIMARY KEY AUTOINCREMENT,
        doctorname TEXT NOT NULL,
        specialization TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Patients (
        patientid INTEGER PRIMARY KEY AUTOINCREMENT,
        patientname TEXT NOT NULL,
        disease TEXT NOT NULL,
        assigneddoctor INTEGER,
        FOREIGN KEY (assigneddoctor) REFERENCES Doctors(doctorid)
    )
""")

doctors_data = [
    ("Dr. Smith", "Cardiology"),
    ("Dr. Adams", "Neurology"),
    ("Dr. Baker", "Pediatrics")
]
cursor.executemany("""
    INSERT OR IGNORE INTO Doctors(doctorname, specialization)
    VALUES (?, ?)
""", doctors_data)

patients_data = [
    ("John Doe", "Hypertension", 1),
    ("Jane Smith", "Migraine", 2),
    ("Baby Doe", "Fever", 3)
]
cursor.executemany("""
    INSERT OR IGNORE INTO Patients(patientname, disease, assigneddoctor)
    VALUES (?, ?, ?)
""", patients_data)

connection.commit()

cursor.execute("""
    SELECT Patients.patientname, Patients.disease, Doctors.doctorname, Doctors.specialization
    FROM Patients
    INNER JOIN Doctors ON Patients.assigneddoctor = Doctors.doctorid
""")

print("\n--- Hospital Patient & Doctor Assignment Report ---")
for row in cursor.fetchall():
    print(f"Patient: {row[0]} | Condition: {row[1]} | Doctor: {row[2]} ({row[3]})")

connection.close()