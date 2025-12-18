from flask import Flask, request, redirect, url_for, render_template_string
import json, os, re

app = Flask(__name__)
DATA_FILE = "students.json"

# ======================
# CLASS MAHASISWA
# ======================
class Mahasiswa:
    def __init__(self, nim, nama, prodi, semester, ipk):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.semester = semester
        self.ipk = ipk

    def to_dict(self):
        return {
            "nim": self.nim,
            "nama": self.nama,
            "prodi": self.prodi,
            "semester": self.semester,
            "ipk": self.ipk
        }

# ======================
# DEFAULT STUDENTS
# ======================
DEFAULT_STUDENTS = [
    Mahasiswa("2410114001","ABDULLAH IRFAN BUDIONO","TI",3,3.40),
    Mahasiswa("2410114015","AFIFAH HADI LESTARI","TI",3,3.70),
    Mahasiswa("2410114020","AGITSNA NAURA AZQIA","SI",2,3.60),
    Mahasiswa("2410114028","AHMAD BIMA NUSANTARA","TI",4,3.20),
    Mahasiswa("2410114015","AKHDAN MUSYAFFA","SI",3,3.10),
    Mahasiswa("2410114012","ANANDA FATHUR RIZKI","TI",2,3.55),
    Mahasiswa("2410114026","ANAS KURNIAWAN","TI",3,3.00),
    Mahasiswa("2410114001","DAFI AHMAD FAHREZI","SI",4,3.25),
    Mahasiswa("2410114014","DEVANIA AURELLA RAMADHANI","TI",3,3.80),
    Mahasiswa("2410114016","DIAN PUSPITA NOVIANTI","SI",2,3.65),
    Mahasiswa("2410114024","DIMAS FAIZ AFZAL","TI",3,3.40),
    Mahasiswa("2410114001","FAUZI SYAPUTRA","SI",4,3.15),
    Mahasiswa("2410114001","FIKRI ALFIAN ARDIANSYAH","TI",3,3.30),
    Mahasiswa("2410114001","FIRA AMANDA NURINDAH SARI","SI",2,3.70),
    Mahasiswa("2410114015","GHALI AL DAFFA","TI",4,3.05),
    Mahasiswa("2410114032","HAIDAR SYAFIQ AKMAL","TI",3,3.50),
    Mahasiswa("2410114001","IBNU SIRRISSAKTI","SI",2,3.22),
    Mahasiswa("2410114015","IKA AULIYA RUSYADAH","TI",3,3.95),
    Mahasiswa("2410114001","LYSTANTA RAMDHAN","SI",4,3.18),
    Mahasiswa("2410114001","M FAIZ DARMAWAN","TI",3,3.28),
    Mahasiswa("2410114033","MICO SETIAWAN","TI",2,3.10),
    Mahasiswa("2310114014","MUHAMAD ALFAREZA","SI",4,3.00),
    Mahasiswa("2410114026","MUHAMAD IKHWAN NUR JAMAN","TI",3,3.35),
    Mahasiswa("2410114030","MUHAMMAD FACHRI KURNIAWAN","SI",2,3.42),
    Mahasiswa("2410114015","MUHAMMAD FATHIR PERDANA TOMMY","TI",4,3.08),
    Mahasiswa("2410114026","NIFA RAKA ZIAR PURNAMA","SI",3,3.60),
    Mahasiswa("2410114001","NOER BAYU SAPUTRA","TI",2,3.20),
    Mahasiswa("2410114023","RAFLY FADHILAH","SI",3,3.33),
    Mahasiswa("2410114030","RAKHA RABBANI ADHIGUNA","TI",4,3.55),
    Mahasiswa("2410114024","RANDYNATA SAPUTRA","SI",3,3.12),
    Mahasiswa("2410114015","RASHAD DWI RESPATI","TI",2,3.40),
    Mahasiswa("2410114001","RIVAN ATHALLAH MUNZIR MOCHAMAD SAID","SI",4,3.05),
    Mahasiswa("2410114001","SATRIA BAMBANG WIJAYAKUSUMAH","TI",3,3.27),
    Mahasiswa("2410114026","TRIA HAPIFAH","SI",2,3.75),
    Mahasiswa("2410114020","YUSUF DARMAWAN","TI",4,3.48)
]

# ======================
# FILE HANDLER
# ======================
def load_students():
    if not os.path.exists(DATA_FILE):
        save_students(DEFAULT_STUDENTS)
        return DEFAULT_STUDENTS[:]
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
        return [Mahasiswa(**d) for d in data]

def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump([s.to_dict() for s in students], f, indent=4)

# ======================
# SORTING FUNCTIONS
# ======================
def bubble_sort(data, key):
    arr = data[:]
    for i in range(len(arr)):
        for j in range(0, len(arr)-i-1):
            if getattr(arr[j], key) > getattr(arr[j+1], key):
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def selection_sort(data, key):
    arr = data[:]
    for i in range(len(arr)):
        min_i = i
        for j in range(i+1, len(arr)):
            if getattr(arr[j], key) < getattr(arr[min_i], key):
                min_i = j
        arr[i], arr[min_i] = arr[min_i], arr[i]
    return arr

def insertion_sort(data, key):
    arr = data[:]
    for i in range(1, len(arr)):
        temp = arr[i]
        j = i - 1
        while j >= 0 and getattr(arr[j], key) > getattr(temp, key):
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = temp
    return arr

def shell_sort(data, key):
    arr = data[:]
    gap = len(arr) // 2
    while gap > 0:
        for i in range(gap, len(arr)):
            temp = arr[i]
            j = i
            while j >= gap and getattr(arr[j-gap], key) > getattr(temp, key):
                arr[j] = arr[j-gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr

def merge_sort(data, key):
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left = merge_sort(data[:mid], key)
    right = merge_sort(data[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if getattr(left[i], key) <= getattr(right[j], key):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ======================
# HTML TEMPLATE
# ======================
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Manajemen Mahasiswa</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins&display=swap" rel="stylesheet">
<style>
body{margin:0;font-family:Poppins;background:#3e2c23}
.header{background:#e6c3a5;padding:40px;border-radius:0 0 60px 60px}
.container{background:#f6e2d3;margin-top:-40px;padding:40px;border-radius:60px 60px 0 0}
.card{background:#fff;padding:25px;border-radius:20px;margin-bottom:30px}
input,select,button{padding:10px;border-radius:12px;border:1px solid #ccc}
button{background:#3e2c23;color:#fff;cursor:pointer}
table{width:100%;border-collapse:collapse}
th{background:#3e2c23;color:#fff;padding:10px}
td{padding:8px;text-align:center}
tr:hover{background:#f3d5c0}
a{color:#b44b3a;text-decoration:none;font-weight:600}
</style>
</head>

<body>
<div class="header">
<h2>☕ Manajemen Data Mahasiswa</h2>
</div>

<div class="container">

<div class="card">
<h3>➕ Tambah Mahasiswa</h3>
<form method="POST" action="/add">
<input name="nim" placeholder="NIM" required>
<input name="nama" placeholder="Nama" required>
<input name="prodi" placeholder="Prodi" required>
<input name="semester" type="number" placeholder="Semester" required>
<input name="ipk" step="0.01" placeholder="IPK" required>
<button>Tambah</button>
</form>
</div>

<div class="card">
<h3>🔽 Sorting</h3>
<form method="GET">
<select name="key">
<option value="nim">NIM</option>
<option value="nama">Nama</option>
<option value="semester">Semester</option>
<option value="ipk">IPK</option>
</select>

<select name="algo">
<option value="bubble">Bubble Sort</option>
<option value="selection">Selection Sort</option>
<option value="insertion">Insertion Sort</option>
<option value="shell">Shell Sort</option>
<option value="merge">Merge Sort</option>
</select>

<button>Sort</button>
</form>
</div>

<div class="card">
<h3>📋 Data Mahasiswa</h3>
<table>
<tr>
<th>NIM</th><th>Nama</th><th>Prodi</th>
<th>Semester</th><th>IPK</th><th>Aksi</th>
</tr>
{% for m in students %}
<tr>
<td>{{m.nim}}</td>
<td>{{m.nama}}</td>
<td>{{m.prodi}}</td>
<td>{{m.semester}}</td>
<td>{{m.ipk}}</td>
<td><a href="/delete/{{m.nim}}">Hapus</a></td>
</tr>
{% endfor %}
</table>
</div>

</div>
</body>
</html>
"""

# ======================
# ROUTES
# ======================
@app.route("/")
def index():
    students = load_students()
    key = request.args.get("key")
    algo = request.args.get("algo")

    if key and algo:
        if algo == "bubble":
            students = bubble_sort(students, key)
        elif algo == "selection":
            students = selection_sort(students, key)
        elif algo == "insertion":
            students = insertion_sort(students, key)
        elif algo == "shell":
            students = shell_sort(students, key)
        elif algo == "merge":
            students = merge_sort(students, key)

    return render_template_string(HTML, students=students)

@app.route("/add", methods=["POST"])
def add():
    nim = request.form["nim"]
    nama = request.form["nama"]
    prodi = request.form["prodi"]
    semester = int(request.form["semester"])
    ipk = float(request.form["ipk"])

    students = load_students()
    students.append(Mahasiswa(nim, nama, prodi, semester, ipk))
    save_students(students)

    return redirect(url_for("index"))

@app.route("/delete/<nim>")
def delete(nim):
    students = load_students()
    students = [s for s in students if s.nim != nim]
    save_students(students)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
