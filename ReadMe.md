# Flask Student Management System - Setup Guide

## Folder Structure

Your submission folder **24f3001002.zip** should contain:

```
24f3001002/
│
├── app.py
├── templates/
│   ├── index.html
│   ├── create.html
│   ├── update.html
│   ├── details.html
│   └── already_exists.html
│
└── static/
    (empty folder - for CSS/images if needed)
```

## Setup Instructions

### 1. Create the folder structure
```bash
mkdir 24f3001002
cd 24f3001002
mkdir templates
mkdir static
```

### 2. Create all the files
- Copy `app.py` to the root folder
- Copy all HTML files to the `templates/` folder

### 3. Install required packages
```bash
pip install flask flask-sqlalchemy
```

### 4. Initialize the database

**Option A: Using Python**
```python
python3
>>> from app import db
>>> db.create_all()
>>> exit()
```

**Option B: Using DB Browser for SQLite**
1. Download DB Browser for SQLite
2. Create a new database named `database.sqlite3` in the root folder
3. Create the three tables as per the schema

### 5. Populate the course table

**Using Python:**
```python
python3
>>> from app import db, Course
>>> db.create_all()
>>> course1 = Course(course_code='CSE01', course_name='MAD I', course_description='Modern Application Development - I')
>>> course2 = Course(course_code='CSE02', course_name='DBMS', course_description='Database management Systems')
>>> course3 = Course(course_code='CSE03', course_name='PDSA', course_description='Programming, Data Structures and Algorithms using Python')
>>> course4 = Course(course_code='BST13', course_name='BDM', course_description='Business Data Management')
>>> db.session.add_all([course1, course2, course3, course4])
>>> db.session.commit()
>>> exit()
```

**Using SQL (in DB Browser or terminal):**
```sql
INSERT INTO course (course_code, course_name, course_description) VALUES 
('CSE01', 'MAD I', 'Modern Application Development - I'),
('CSE02', 'DBMS', 'Database management Systems'),
('CSE03', 'PDSA', 'Programming, Data Structures and Algorithms using Python'),
('BST13', 'BDM', 'Business Data Management');
```

### 6. Run the application
```bash
python3 app.py
```

Visit: `http://127.0.0.1:5000/`

## Important Notes

- **DO NOT** submit the `database.sqlite3` file
- **DO NOT** use `db.create_all()` in your main app.py code
- **DO NOT** add course entries programmatically in app.py
- All endpoints return 200 status code on success
- All HTML files are HTML5 compliant (start with `<!DOCTYPE html>`)
- Table and column names match exactly as specified

## Creating the ZIP file

```bash
cd ..
zip -r 24f3001002.zip 24f3001002/
```

Make sure the zip contains:
- app.py (in root)
- templates/ folder with 5 HTML files
- static/ folder (can be empty)

## Testing Checklist

- ✅ Home page displays student list
- ✅ Add student form works
- ✅ Duplicate roll number shows error page
- ✅ Update student form pre-fills data
- ✅ Delete student removes from database
- ✅ Click on roll number shows details page
- ✅ All navigation buttons work
- ✅ Course checkboxes work correctly