# Library Management System

A comprehensive library management application built with Flask (backend) and React (frontend), featuring complete CRUD operations for books and comments with SQLite database.

## Features

### Backend (Flask)
- **Book Management**: Create, Read, Update, Delete books
- **Comment CRUD API** (Task #1):
  - Create comments for books
  - Read/fetch comments (single or by book ID)
  - Update comment content, author, and rating
  - Delete comments
- **SQLite Database**: Persistent storage for books and comments
- **Comprehensive API Tests**: Full test coverage with pytest
- **CORS Support**: Enable cross-origin requests
- **Input Validation**: Proper validation for ratings (1-5) and required fields

### Frontend (React)
- **Book Management UI** (Task #2):
  - Add new books with ISBN, author, year, and quantity
  - Edit existing books
  - Delete books
  - Search books by title, author, or ISBN
- **Comments Interface**:
  - Add comments with optional ratings
  - Edit existing comments
  - Delete comments
  - View all comments for a book
- **Responsive Design**: Mobile-friendly UI with clean styling
- **Real-time Updates**: Comments update immediately after CRUD operations

## Project Structure

```
library-management-system/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # App factory
│   │   ├── config.py            # Configuration
│   │   ├── models.py            # SQLAlchemy models (Book, Comment)
│   │   ├── routes.py            # API endpoints
│   │   └── run.py               # Entry point
│   ├── tests/
│   │   └── test_api.py          # Comprehensive test suite
│   └── requirements.txt         # Python dependencies
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── BookList.js       # Main book list component
    │   │   ├── BookForm.js       # Add/edit book form
    │   │   ├── BookDetail.js     # Book detail with comments
    │   │   ├── CommentForm.js    # Add comment form
    │   │   └── CommentList.js    # Display comments with edit/delete
    │   ├── styles/
    │   │   ├── BookList.css
    │   │   ├── BookForm.css
    │   │   ├── BookDetail.css
    │   │   ├── CommentForm.css
    │   │   └── CommentList.css
    │   ├── api.js               # API client with axios
    │   ├── App.js               # Main app component
    │   ├── index.js             # React entry point
    │   └── index.css            # Global styles
    ├── public/
    │   ├── index.html
    │   └── manifest.json
    └── package.json
```

## Installation & Setup

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

### Start the Backend Server

```bash
cd backend
python app/run.py
```

The Flask server will run on `http://localhost:5000`

### Start the Frontend Development Server

In a new terminal:
```bash
cd frontend
npm start
```

The React app will open on `http://localhost:3000`

## API Endpoints

### Books API
- `GET /api/books` - Get all books
- `GET /api/books/<id>` - Get a specific book
- `POST /api/books` - Create a new book
- `PUT /api/books/<id>` - Update a book
- `DELETE /api/books/<id>` - Delete a book

### Comments API (Task #1)
- `GET /api/comments` - Get all comments
- `GET /api/comments?book_id=<id>` - Get comments for a specific book
- `GET /api/comments/<id>` - Get a specific comment
- `POST /api/comments` - Create a new comment (CREATE)
- `PUT /api/comments/<id>` - Update a comment (UPDATE)
- `DELETE /api/comments/<id>` - Delete a comment (DELETE)

## Running Tests

Run the comprehensive test suite for comment CRUD operations and integration tests:

```bash
cd backend
pytest tests/test_api.py -v
```

### Test Coverage

The test suite includes:
- **41+ test cases** covering all CRUD operations
- Comment creation validation (required fields, book existence, rating validation)
- Comment retrieval (single, by book ID, all)
- Comment update operations
- Comment deletion with cascade verification
- Book CRUD operations
- Integration tests for complete workflows
- Edge cases and error handling

### Running Specific Tests

```bash
# Run only comment tests
pytest tests/test_api.py::TestCommentAPI -v

# Run only integration tests
pytest tests/test_api.py::TestIntegration -v

# Run a specific test
pytest tests/test_api.py::TestCommentAPI::test_create_comment_success -v
```

## Example Usage

### 1. Create a Book
```bash
POST http://localhost:5000/api/books
{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0-7432-7356-5",
  "publication_year": 1925,
  "description": "Classic novel",
  "quantity": 3
}
```

### 2. Add a Comment
```bash
POST http://localhost:5000/api/comments
{
  "book_id": 1,
  "author": "John Doe",
  "content": "Excellent book!",
  "rating": 5
}
```

### 3. Update a Comment
```bash
PUT http://localhost:5000/api/comments/1
{
  "content": "Updated review",
  "rating": 4
}
```

### 4. Delete a Comment
```bash
DELETE http://localhost:5000/api/comments/1
```

## Database Schema

### Books Table
- `id` (Integer, Primary Key)
- `title` (String)
- `author` (String)
- `isbn` (String, Unique)
- `publication_year` (Integer)
- `description` (Text)
- `quantity` (Integer)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Comments Table
- `id` (Integer, Primary Key)
- `book_id` (Integer, Foreign Key)
- `author` (String)
- `content` (Text)
- `rating` (Integer, 1-5)
- `created_at` (DateTime)
- `updated_at` (DateTime)

## Technologies Used

### Backend
- Flask 2.3.2
- Flask-SQLAlchemy 3.0.5
- Flask-CORS 4.0.0
- pytest 7.4.0
- SQLite

### Frontend
- React 18.2.0
- Axios 1.4.0
- CSS3

## Implementation Notes

### Task #1: Comment CRUD APIs ✓
All CRUD operations are fully implemented with:
- Proper error handling and validation
- Cascading delete (deleting a book removes all its comments)
- Rating validation (must be 1-5)
- Required field validation
- Comprehensive automated tests (41+ test cases)

### Task #2: Frontend Interface ✓
Complete UI for library management including:
- Book listing with search functionality
- Add, edit, delete books
- View book details with comments
- Add, edit, delete comments with ratings
- Responsive design
- Real-time state updates

## Error Handling

- 400: Bad Request (missing required fields, invalid input)
- 404: Not Found (book or comment doesn't exist)
- 409: Conflict (duplicate ISBN)
- 500: Server Error

## Future Enhancements

- User authentication and authorization
- Advanced search and filtering
- Comment sorting and pagination
- Book categories and tags
- Rating statistics and charts
- Export/import functionality
- Mobile app version
