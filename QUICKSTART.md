# Quick Start Guide

## Prerequisites
- Python 3.7+
- Node.js 14+
- pip
- npm

## Backend Setup & Run

### Step 1: Install Backend Dependencies
```bash
cd backend
python -m venv venv
```

**On Windows:**
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

**On macOS/Linux:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Run Tests (Recommended)
```bash
pytest tests/test_api.py -v
```

You should see 41+ tests passing, all comment CRUD operations covered.

### Step 3: Start Backend Server
```bash
python run.py
```

Server will be available at `http://localhost:5000`

---

## Frontend Setup & Run

### Step 1: Install Frontend Dependencies
```bash
cd frontend
npm install
```

### Step 2: Start React Development Server
```bash
npm start
```

App will open at `http://localhost:3000`

---

## Testing the API with Examples

### Using cURL or Postman:

#### 1. Create a Book
```bash
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0-7432-7356-5",
    "publication_year": 1925,
    "description": "Classic novel",
    "quantity": 3
  }'
```

Response: `201 Created`
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0-7432-7356-5",
  "publication_year": 1925,
  "description": "Classic novel",
  "quantity": 3,
  "comments_count": 0,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### 2. Create a Comment (Task #1 - CREATE)
```bash
curl -X POST http://localhost:5000/api/comments \
  -H "Content-Type: application/json" \
  -d '{
    "book_id": 1,
    "author": "John Doe",
    "content": "Excellent book! A masterpiece of American literature.",
    "rating": 5
  }'
```

Response: `201 Created`
```json
{
  "id": 1,
  "book_id": 1,
  "author": "John Doe",
  "content": "Excellent book! A masterpiece of American literature.",
  "rating": 5,
  "created_at": "2024-01-15T10:35:00",
  "updated_at": "2024-01-15T10:35:00"
}
```

#### 3. Get Comments for a Book
```bash
curl http://localhost:5000/api/comments?book_id=1
```

Response: `200 OK`
```json
[
  {
    "id": 1,
    "book_id": 1,
    "author": "John Doe",
    "content": "Excellent book!",
    "rating": 5,
    "created_at": "2024-01-15T10:35:00",
    "updated_at": "2024-01-15T10:35:00"
  }
]
```

#### 4. Update a Comment (Task #1 - UPDATE)
```bash
curl -X PUT http://localhost:5000/api/comments/1 \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Updated: Still an excellent book!",
    "rating": 4
  }'
```

Response: `200 OK`

#### 5. Delete a Comment (Task #1 - DELETE)
```bash
curl -X DELETE http://localhost:5000/api/comments/1
```

Response: `200 OK`
```json
{
  "message": "Comment deleted successfully"
}
```

---

## Frontend Usage

### Book Management (Task #2)

1. **View Books**: Open `http://localhost:3000` to see the library
2. **Add Book**: Click "+ Add New Book" button
3. **Edit Book**: Click "Edit" on any book card
4. **Delete Book**: Click "Delete" on any book card
5. **View Details**: Click "View" to see book details and comments
6. **Search**: Use the search box to filter by title, author, or ISBN

### Comment Management

1. **Add Comment**: Click "View" on a book → scroll to "Add a Comment" form
2. **Edit Comment**: Click "Edit" on any comment
3. **Delete Comment**: Click "Delete" on any comment
4. **View Comments**: See all comments with author, rating, and date

---

## Test Results

Run `pytest tests/test_api.py -v` to see all tests:

### Test Coverage Summary:
- ✓ 14 Book API tests (CRUD operations, validation, errors)
- ✓ 27 Comment CRUD API tests (all Task #1 requirements)
- ✓ 5 Integration tests (complete workflows)
- **Total: 46+ test cases**

### Comment CRUD Tests Include:
- ✓ Create comment with validation
- ✓ Create with invalid ratings
- ✓ Create with non-existent book
- ✓ Get single comment
- ✓ Get all comments
- ✓ Get comments by book ID
- ✓ Update comment fields
- ✓ Update with invalid data
- ✓ Delete comments
- ✓ Delete verification
- ✓ Cascade delete (book deletion removes comments)

---

## Troubleshooting

### Backend Issues

**Port 5000 already in use:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5000 | xargs kill -9
```

**Import errors:**
```bash
# Make sure you're in the correct directory
cd backend
pip install -r requirements.txt
```

### Frontend Issues

**Port 3000 already in use:**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:3000 | xargs kill -9
```

**CORS errors:**
- Make sure backend is running on `http://localhost:5000`
- Flask-CORS is properly configured in the backend

---

## File Structure

```
library-management-system/
├── README.md (Full documentation)
├── QUICKSTART.md (This file)
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── models.py
│   │   ├── routes.py
│   │   └── run.py
│   ├── tests/
│   │   └── test_api.py (46+ tests)
│   ├── requirements.txt
│   ├── .env
│   └── library.db (SQLite database, auto-created)
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── BookList.js
    │   │   ├── BookForm.js
    │   │   ├── BookDetail.js
    │   │   ├── CommentForm.js
    │   │   └── CommentList.js
    │   ├── styles/
    │   ├── api.js
    │   ├── App.js
    │   └── index.js
    ├── public/
    ├── package.json
    └── .env
```

---

## Key Features Implemented

### ✓ Task #1: Comment CRUD APIs
- Create comments with validation
- Read comments (single, by book, all)
- Update comment content, author, rating
- Delete comments
- Comprehensive automated tests
- Proper error handling

### ✓ Task #2: Frontend Interface
- Library book management UI
- Add/edit/delete tasks/books
- Task/book details view
- Comment management interface
- Search functionality
- SQLite database storage
- Responsive design

---

## Next Steps

1. **Run Backend**: `python run.py`
2. **Run Tests**: `pytest tests/test_api.py -v`
3. **Start Frontend**: `npm start`
4. **Explore the UI**: Add books, comments, and test all features
5. **Check API Documentation**: See README.md for complete API reference

Enjoy your Library Management System! 📚
