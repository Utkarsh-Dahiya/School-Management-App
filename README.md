# 🎓 SchoolSync — School Management System

A clean, dark-themed **School Management System** built with Python and Streamlit. Register students and teachers, record grades, and track performance — all from a modern web UI.

---

## ✨ Features

- 📊 **Dashboard** — live stats (total students, teachers, class average) with recent activity
- 🎓 **Student Registration** — add students with name, age, email, and roll number
- 👨‍🏫 **Teacher Registration** — add teachers with subject and employee ID
- 📝 **Grade Management** — log subject-wise marks per student
- 🔍 **Student Profile** — view grades with color-coded progress bars (green / amber / red)
- 🔍 **Teacher Profile** — view teacher details at a glance
- 📋 **All Records** — tabbed full-database view

---

## 🖥️ Preview

> Dark navy UI with purple accents, Syne display font, and color-coded grade bars.

| Dashboard | Student Details | All Records |
|-----------|----------------|-------------|
| Stat cards + recent entries | Grade progress bars | Tabbed student & teacher lists |

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/your-username/schoolsync.git
cd schoolsync
```

### 2. Install dependencies

```bash
pip install streamlit
```

### 3. Run the app

```bash
streamlit run school_management_app.py
```

The app will open at `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
schoolsync/
├── school_management_app.py   # Main Streamlit app
├── school_data.json           # Auto-generated database (created on first run)
└── README.md
```

> `school_data.json` is created automatically when you first register a student or teacher. You can add it to `.gitignore` if you don't want to commit sample data.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.8+ |
| UI Framework | Streamlit |
| Data Storage | JSON (file-based) |
| Design | Custom CSS, Google Fonts (Syne + Inter) |
| Architecture | OOP with ABC abstract base classes |

---

## 🏗️ Architecture

The app follows an **OOP design pattern** with abstract base classes:

```
Persons (ABC)
├── Student
│   ├── register()
│   ├── show_details()
│   └── add_grade()
└── Teacher
    ├── register()
    └── show_details()
```

Data is persisted in `school_data.json` with this structure:

```json
{
  "students": [
    {
      "name": "Jane Doe",
      "age": 17,
      "email": "jane@example.com",
      "roll_no": "101",
      "grades": { "Math": 88.5, "Science": 91.0 }
    }
  ],
  "teachers": [
    {
      "name": "Mr. Smith",
      "age": 35,
      "email": "smith@school.com",
      "subject": "Mathematics",
      "emp_id": "T001"
    }
  ]
}
```

---

## 📌 Roadmap

- [ ] Delete / edit student and teacher records
- [ ] Export data to CSV / PDF report
- [ ] Search and filter in All Records
- [ ] Authentication (admin login)
- [ ] Charts for grade trends over time

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](https://choosealicense.com/licenses/mit/)

---

<p align="center">Built with ❤️ using Python & Streamlit</p>
