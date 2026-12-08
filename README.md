# 📝 To-Do List App (Streamlit)

A simple and interactive to-do list application built with **Python** and **Streamlit**.
You can add tasks, mark them as completed, and delete them, all from a clean web interface that runs in your browser.

This project started as a terminal-based menu program (`main.py`) and was then rebuilt with a graphical user interface (`app.py`) using Streamlit.

> Note: The app interface is currently in Turkish.

---

## ✨ Features

- ➕ **Add tasks** using a text input and an "Add" button
- ✅ **Mark tasks as completed** with a checkbox next to each task
- 🗑️ **Delete tasks** individually with a "Delete" button
- 💾 **Session memory**: tasks stay on the page while you use the app (using `st.session_state`)
- 🖥️ **Two versions**: a terminal version and a web (GUI) version

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Main programming language |
| Streamlit | Building the web interface |
| PyCharm | Development environment |
| Git & GitHub | Version control and hosting |

---

## 📁 Project Structure

```
03-YapilacaklarListesi/
├── app.py      # Streamlit web version (graphical interface)
├── main.py     # Terminal version (text-based menu)
└── README.md   # Project documentation
```

---

## 🚀 Installation

1. **Clone the repository**

```bash
git clone https://github.com/anargaziev/03-YapilacaklarListesi.git
cd 03-YapilacaklarListesi
```

2. **Install Streamlit**

```bash
pip install streamlit
```

---

## ▶️ Usage

**Web version (recommended):**

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`.

**Terminal version:**

```bash
python main.py
```

---

## 🧠 How It Works

- **`st.session_state`**: Streamlit re-runs the whole script after every click. To keep tasks from disappearing, they are stored in `st.session_state`, which works like the app's short-term memory.
- **`st.text_input` and `st.button`**: The user types a task and clicks "Add"; the task is appended to the list with `.append()`.
- **`enumerate()`**: Gives each task an index number, so the app knows exactly which task to delete.
- **`st.columns()`**: Splits each row into two columns: the task on the left, the delete button on the right.
- **`st.checkbox()`**: Lets the user mark a task as done and shows a ✅ "Completed" label.
- **`.pop()` and `st.rerun()`**: Removes the selected task from the list and refreshes the page immediately.

---

## 📚 What I Learned

- Converting a terminal program into a web application
- Managing state in Streamlit with `session_state`
- Working with lists: `append()`, `pop()`, `enumerate()`
- Building layouts with columns, buttons, and checkboxes
- Using Git and GitHub from PyCharm (commit, push, branches)

---

## 🔮 Future Improvements

- [ ] Save tasks to a file (JSON) so they persist after closing the app
- [ ] Edit existing tasks
- [ ] Add due dates and priority levels
- [ ] Translate the interface into English
- [ ] Deploy the app online with Streamlit Community Cloud

---

## 👤 Author

**Anar Gaziyev**
GitHub: [@anargaziev](https://github.com/anargaziev)

This project is part of my journey to becoming an AI Engineer, where I build one project at a time and share it on GitHub.
