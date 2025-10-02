# 📝 E-notes

A simple and elegant **FastAPI + MongoDB** web application to create and manage personal notes easily.  
Users can add notes with a title and description, and view them instantly on the same page.

---

## 🚀 Features

- ✍️ **Add Notes** — Quickly add notes with a title and description.  
- 🧭 **View Notes** — Instantly see all saved notes displayed below the form.  
- 🌐 **MongoDB Integration** — Notes are stored persistently in a MongoDB Atlas cluster.  
- 🧱 **Jinja2 Templating** — Clean and dynamic HTML rendering.  
- 💅 **Bootstrap UI** — Modern and responsive interface.

---

## 🛠️ Tech Stack

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/)  
- **Database:** [MongoDB Atlas](https://www.mongodb.com/atlas/database)  
- **Frontend:** [Jinja2](https://jinja.palletsprojects.com/) Templates + [Bootstrap 5](https://getbootstrap.com/)  
- **Server:** [Uvicorn](https://www.uvicorn.org/)

---

## 📸 Screenshots

### 🧭 Add and View Notes
![Screenshot](./screenshots/app_view.png)

> You can include more screenshots inside a `screenshots/` folder.

---

## 🧑‍💻 How to Run Locally

Follow these steps to set up and run the project on your machine:

### 1️⃣ **Clone the repository**
```bash
git clone https://github.com/akshatarora8/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

2️⃣ Install dependencies

Make sure you have Python 3.8+ installed.
Then install FastAPI and other required packages:

pip install fastapi uvicorn pymongo jinja2 python-multipart

3️⃣ Run the FastAPI server

uvicorn main:app --reload
