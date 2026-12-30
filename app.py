from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, query, execute

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-secret-key"

@app.before_request
def prepare_database():
    init_db()

@app.route("/")
def dashboard():
    stats = {
        "students": query("SELECT COUNT(*) n FROM students", one=True)["n"],
        "teachers": query("SELECT COUNT(*) n FROM teachers", one=True)["n"],
        "classes": query("SELECT COUNT(DISTINCT class_name) n FROM students", one=True)["n"],
        "fees": query("SELECT COALESCE(SUM(amount),0) n FROM fees", one=True)["n"],
    }
    recent = query("SELECT * FROM students ORDER BY id DESC LIMIT 5")
    return render_template("dashboard.html", stats=stats, recent=recent)

@app.route("/students", methods=["GET", "POST"])
def students():
    if request.method == "POST":
        values = [request.form.get(k, "").strip() for k in ("name","class_name","roll_no","guardian","phone")]
        if not all(values[:3]):
            flash("Name, class and roll number are required.", "error")
        else:
            try:
                execute("INSERT INTO students(name,class_name,roll_no,guardian,phone) VALUES(?,?,?,?,?)", values)
                flash("Student added successfully.", "success")
                return redirect(url_for("students"))
            except Exception:
                flash("Could not add student. Roll number must be unique.", "error")
    return render_template("students.html", students=query("SELECT * FROM students ORDER BY class_name,roll_no"))

@app.post("/students/delete/<int:sid>")
def delete_student(sid):
    execute("DELETE FROM students WHERE id=?", (sid,))
    flash("Student deleted.", "success")
    return redirect(url_for("students"))

@app.route("/teachers", methods=["GET","POST"])
def teachers():
    if request.method == "POST":
        name, subject, phone = (request.form.get(k,"").strip() for k in ("name","subject","phone"))
        if not name or not subject:
            flash("Teacher name and subject are required.", "error")
        else:
            execute("INSERT INTO teachers(name,subject,phone) VALUES(?,?,?)",(name,subject,phone))
            flash("Teacher added.", "success")
            return redirect(url_for("teachers"))
    return render_template("teachers.html", teachers=query("SELECT * FROM teachers ORDER BY name"))

@app.route("/attendance", methods=["GET","POST"])
def attendance():
    if request.method == "POST":
        sid, day, status = (request.form.get(k,"") for k in ("student_id","attendance_date","status"))
        if sid and day and status in ("Present","Absent","Late"):
            execute("""INSERT INTO attendance(student_id,attendance_date,status) VALUES(?,?,?)
              ON CONFLICT(student_id,attendance_date) DO UPDATE SET status=excluded.status""",(sid,day,status))
            flash("Attendance saved.", "success")
        else: flash("Complete all attendance fields.", "error")
        return redirect(url_for("attendance"))
    return render_template("attendance.html",
        students=query("SELECT id,name,class_name FROM students ORDER BY name"),
        records=query("""SELECT a.*,s.name,s.class_name FROM attendance a JOIN students s ON s.id=a.student_id
                         ORDER BY attendance_date DESC,s.name LIMIT 100"""))

@app.route("/fees", methods=["GET","POST"])
def fees():
    if request.method == "POST":
        try:
            amount = float(request.form.get("amount","0"))
            if amount <= 0: raise ValueError()
            execute("INSERT INTO fees(student_id,amount,paid_on,note) VALUES(?,?,?,?)",
                    (request.form["student_id"],amount,request.form["paid_on"],request.form.get("note","").strip()))
            flash("Fee payment recorded.", "success")
            return redirect(url_for("fees"))
        except (ValueError, KeyError):
            flash("Enter a valid amount and complete all required fields.", "error")
    return render_template("fees.html",
        students=query("SELECT id,name,class_name FROM students ORDER BY name"),
        fees=query("SELECT f.*,s.name,s.class_name FROM fees f JOIN students s ON s.id=f.student_id ORDER BY paid_on DESC"),
        total=query("SELECT COALESCE(SUM(amount),0) n FROM fees",one=True)["n"])

if __name__ == "__main__":
    app.run(debug=True)
