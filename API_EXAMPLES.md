# API Examples & Documentation

## Base URL
```
http://localhost:5000/api
```

## Content-Type Header (Required for POST/PUT)
```
Content-Type: application/json
```

---

## Book Endpoints

### 1. Get All Books
**Request:**
```
GET /books
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0-7432-7356-5",
    "publication_year": 1925,
    "description": "Classic novel",
    "quantity": 3,
    "comments_count": 2,
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
]
```

### 2. Get Single Book
**Request:**
```
GET /books/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0-7432-7356-5",
  "publication_year": 1925,
  "description": "Classic novel",
  "quantity": 3,
  "comments_count": 2,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

**Error Response (404):**
```json
{
  "error": "Book not found"
}
```

### 3. Create Book
**Request:**
```
POST /books
Content-Type: application/json

{
  "title": "1984",
  "author": "George Orwell",
  "isbn": "978-0-451-52493-2",
  "publication_year": 1949,
  "description": "Dystopian novel",
  "quantity": 5
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "title": "1984",
  "author": "George Orwell",
  "isbn": "978-0-451-52493-2",
  "publication_year": 1949,
  "description": "Dystopian novel",
  "quantity": 5,
  "comments_count": 0,
  "created_at": "2024-01-15T10:35:00",
  "updated_at": "2024-01-15T10:35:00"
}
```

**Error Response (400 - Missing Fields):**
```json
{
  "error": "Missing required fields: title, author, isbn"
}
```

**Error Response (409 - Duplicate ISBN):**
```json
{
  "error": "ISBN already exists"
}
```

### 4. Update Book
**Request:**
```
PUT /books/1
Content-Type: application/json

{
  "title": "Updated Title",
  "quantity": 10
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Updated Title",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0-7432-7356-5",
  "publication_year": 1925,
  "description": "Classic novel",
  "quantity": 10,
  "comments_count": 2,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:40:00"
}
```

### 5. Delete Book
**Request:**
```
DELETE /books/1
```

**Response (200 OK):**
```json
{
  "message": "Book deleted successfully"
}
```

---

## Comment Endpoints (Task #1) ⭐

### 1. Create Comment (CREATE)
**Request:**
```
POST /comments
Content-Type: application/json

{
  "book_id": 1,
  "author": "John Doe",
  "content": "Absolutely brilliant! A must-read classic.",
  "rating": 5
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "book_id": 1,
  "author": "John Doe",
  "content": "Absolutely brilliant! A must-read classic.",
  "rating": 5,
  "created_at": "2024-01-15T10:45:00",
  "updated_at": "2024-01-15T10:45:00"
}
```

**Error Response (400 - Missing Fields):**
```json
{
  "error": "Missing required fields: book_id, author, content"
}
```

**Error Response (404 - Book Not Found):**
```json
{
  "error": "Book not found"
}
```

**Error Response (400 - Invalid Rating):**
```json
{
  "error": "Rating must be an integer between 1 and 5"
}
```

### 2. Get All Comments
**Request:**
```
GET /comments
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "book_id": 1,
    "author": "John Doe",
    "content": "Brilliant!",
    "rating": 5,
    "created_at": "2024-01-15T10:45:00",
    "updated_at": "2024-01-15T10:45:00"
  },
  {
    "id": 2,
    "book_id": 2,
    "author": "Jane Smith",
    "content": "Good read",
    "rating": 4,
    "created_at": "2024-01-15T10:50:00",
    "updated_at": "2024-01-15T10:50:00"
  }
]
```

### 3. Get Comments by Book
**Request:**
```
GET /comments?book_id=1
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "book_id": 1,
    "author": "John Doe",
    "content": "Brilliant!",
    "rating": 5,
    "created_at": "2024-01-15T10:45:00",
    "updated_at": "2024-01-15T10:45:00"
  }
]
```

### 4. Get Single Comment
**Request:**
```
GET /comments/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "book_id": 1,
  "author": "John Doe",
  "content": "Brilliant!",
  "rating": 5,
  "created_at": "2024-01-15T10:45:00",
  "updated_at": "2024-01-15T10:45:00"
}
```

### 5. Update Comment (UPDATE)
**Request:**
```
PUT /comments/1
Content-Type: application/json

{
  "content": "Updated review: Still brilliant!",
  "rating": 4
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "book_id": 1,
  "author": "John Doe",
  "content": "Updated review: Still brilliant!",
  "rating": 4,
  "created_at": "2024-01-15T10:45:00",
  "updated_at": "2024-01-15T11:00:00"
}
```

**Update Only Author:**
```
PUT /comments/1
Content-Type: application/json

{
  "author": "John Smith"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "book_id": 1,
  "author": "John Smith",
  "content": "Brilliant!",
  "rating": 5,
  "created_at": "2024-01-15T10:45:00",
  "updated_at": "2024-01-15T11:05:00"
}
```

**Error Response (400 - Invalid Rating):**
```json
{
  "error": "Rating must be an integer between 1 and 5"
}
```

**Error Response (400 - No Data):**
```json
{
  "error": "No data provided"
}
```

### 6. Delete Comment (DELETE)
**Request:**
```
DELETE /comments/1
```

**Response (200 OK):**
```json
{
  "message": "Comment deleted successfully"
}
```

**Error Response (404):**
```json
{
  "error": "Comment not found"
}
```

---

## Complete Workflow Example

### Step 1: Create a Book
```bash
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "To Kill a Mockingbird",
    "author": "Harper Lee",
    "isbn": "978-0-06-112008-4",
    "publication_year": 1960,
    "description": "American classic",
    "quantity": 4
  }'
```

Returns:
```json
{
  "id": 3,
  "title": "To Kill a Mockingbird",
  "...": "..."
}
```

### Step 2: Add Comment to Book
```bash
curl -X POST http://localhost:5000/api/comments \
  -H "Content-Type: application/json" \
  -d '{
    "book_id": 3,
    "author": "Alice Johnson",
    "content": "Powerful and moving story about justice and morality",
    "rating": 5
  }'
```

Returns:
```json
{
  "id": 5,
  "book_id": 3,
  "author": "Alice Johnson",
  "...": "..."
}
```

### Step 3: Get All Comments for Book
```bash
curl http://localhost:5000/api/comments?book_id=3
```

### Step 4: Update Comment
```bash
curl -X PUT http://localhost:5000/api/comments/5 \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Incredibly powerful story about justice, morality, and compassion",
    "rating": 5
  }'
```

### Step 5: Delete Comment
```bash
curl -X DELETE http://localhost:5000/api/comments/5
```

---

## Status Codes Reference

| Code | Meaning | Usage |
|------|---------|-------|
| 200 | OK | Successful GET, PUT |
| 201 | Created | Successful POST (resource created) |
| 400 | Bad Request | Missing fields, invalid input |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Duplicate entry (e.g., ISBN) |
| 500 | Server Error | Unexpected server error |

---

## Validation Rules

### Book Fields
- `title` (required): Non-empty string
- `author` (required): Non-empty string
- `isbn` (required): Unique, non-empty string
- `publication_year`: Integer (optional)
- `description`: String (optional)
- `quantity`: Integer ≥ 1 (default: 1)

### Comment Fields
- `book_id` (required): Must exist in database
- `author` (required): Non-empty string
- `content` (required): Non-empty string
- `rating` (optional): Integer 1-5 or null

---

## Testing with Postman

1. Import this collection into Postman
2. Set `{{baseUrl}}` to `http://localhost:5000/api`
3. Run requests in order:
   - POST /books (Create)
   - GET /books (Read all)
   - POST /comments (Create)
   - GET /comments?book_id=X (Read filtered)
   - PUT /comments/X (Update)
   - DELETE /comments/X (Delete)
   - DELETE /books/X (Delete with cascade)

---

## CORS Support

All endpoints support CORS. Frontend can call from `http://localhost:3000`

Allowed headers:
- `Content-Type: application/json`

Allowed methods:
- GET, POST, PUT, DELETE, OPTIONS

---

## Notes

- All timestamps are in ISO 8601 format
- IDs are auto-generated integers
- Deleting a book automatically deletes all associated comments
- Partial updates are supported (only provide fields to update)
- All string inputs are trimmed
