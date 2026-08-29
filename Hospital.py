import sqlite3

connection=sqlite3.connect("LUTH.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""DROP TABLE IF EXISTS Patients""")
cursor.execute("""DROP TABLE IF EXISTS Doctors""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Doctors(
    DoctorID INTEGER PRIMARY KEY AUTOINCREMENT,
    DoctorName TEXT NOT NULL,
    Specialty TEXT NOT NULL,
    PhoneNumber TEXT UNIQUE)
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Patients(
    PatientID INTEGER PRIMARY KEY AUTOINCREMENT,
    PatientName TEXT NOT NULL,
    Age INTEGER NOT NULL,
    DoctorID INTEGER,

    FOREIGN KEY(DoctorID) REFERENCES Doctors(DoctorID));
""")

# b. Insert at least 8 doctors.
personels = [
    ('Dr.Ade', 'PEDIATRICS','070656'),
    ('Dr.Felix', 'OBGYN','097389'),
    ('Dr.Mofe','OPTOMETRY','078456'),
    ('Dr.Olamide', 'PHYSIOTHERAPY','098763'),
    ('Dr.Bayo','ENT','089356'),
    ('Dr.Barry','AIDS', '081712'),
    ('Dr.West','DENTISTRY' ,'093454'),
    ('Dr.Obaloluwa','NEUROLOGY', '091456')
]
cursor.executemany("""
    INSERT OR IGNORE INTO Doctors(DoctorName, Specialty, PhoneNumber)
    VALUES(?,?,?) 
    """, personels)

# c. Insert at least 15 patients.
sicklers = [
    ('Azariah', 23, 1),
    ('Abimelech', 25, 2),
    ('Ananias', 21, 1),
    ('Adam', 25, 3),
    ('Aaron', 20, 4),
    ('Ahimelech', 26, 2),
    ('Ahasuerus', 28, 3),
    ('Boaz', 19, 4),
    ('Balak', 21, 6),
    ('Balam', 32, 7),
    ('Basheba', 35, 3),
    ('Cain', 37, 8),
    ('Daniel', 43, 4),
    ('David', 50, 1),
    ('Elijah', 22, 4),
    ('Elisha', 17, 5)          
]
cursor.executemany("""
    INSERT OR IGNORE INTO Patients(PatientName, Age, DoctorID)
    VALUES(?,?,?)
    """, sicklers)


print("---Display all doctors (not embedded in a tuple).---")
print()
cursor.execute("""
    select * FROM Doctors
""")
for d_id, d_name, d_type, d_num in cursor.fetchall():
    print(f"{d_id} | {d_name} ~ {d_type} ~ {d_num}")

#e
print()
print("---Display all patients (not embedded in a tuple).---")
print()

cursor.execute("""
    SELECT * FROM Patients
""")
for p_id, p_name, p_age, d_id in cursor.fetchall():
    print(f" {p_id} | {p_name} ~ {p_age} ~ {d_id}")
print()

print("---Print only the names of every patient.---")
print()
cursor.execute("""
    SELECT * FROM Patients
""")
for p_id, p_name, p_age, d_id in cursor.fetchall():
    print(f"{p_name}")
print()

print("---Display all patients who are above 30 years old.---")
print()

cursor.execute("""
    SELECT PatientID, PatientName 
    FROM Patients
    WHERE Age > 30;
""")
for row in cursor.fetchall():
    print(f"{row[0]} ~ {row[1]}")
print()

print("---Display each patient's name together with the doctor's name.\n (e.g James Ade is assigned to Dr. Mercy Johnson.---")
print()

cursor.execute("""
    SELECT PatientName || ' is assigned to '  || DoctorName || '.'
    FROM Patients
    INNER JOIN Doctors ON Patients.DoctorID = Doctors.DoctorID;
""")
for  row in cursor.fetchall():
    print(row[0])
print()

#i
cursor.execute("""
    ALTER TABLE Patients ADD COLUMN Address TEXT           
               """)

#J
cursor.execute("""
    ALTER TABLE Patients RENAME COLUMN PatientName TO FullName          
               """)

cursor.execute("""
    UPDATE Doctors SET PhoneNumber = '081734'
    WHERE DoctorName = 'Dr.Obaloluwa'
               """)
address= [
    ('Akobo', 'Boaz'),
    ('Monatan', 'Balak'),
    ('Iwo Road', 'Balam')
]
cursor.executemany("""
    UPDATE Patients
    SET Address = ? 
    WHERE FullName = ?
    """, address)


cursor.execute("""
    DELETE FROM Patients
    WHERE FullName = 'Cain'
               """)

cursor.execute("""
    SELECT COUNT(*) FROM Patients           
               """)
counta = cursor.fetchone()[0]
print(f"Total number of patients are: {counta}")
print()    

cursor.execute("""
    SELECT COUNT(*) FROM Doctors           
               """)
countb = cursor.fetchone()[0]
print(f"Total number of Doctors are : {countb}")
print()



connection.commit()
connection.close()

print("Ts successful")


