import pytest
import json
import sys
import os

# Add the parent directory to the path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models import Book, Comment

@pytest.fixture
def app():
    """Create and configure a test app."""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test runner for the app's CLI commands."""
    return app.test_cli_runner()

@pytest.fixture
def sample_book(app):
    """Create a sample book for testing."""
    with app.app_context():
        book = Book(
            title="Test Book",
            author="Test Author",
            isbn="978-0-13-110362-7",
            publication_year=2020,
            description="A test book",
            quantity=5
        )
        db.session.add(book)
        db.session.commit()
        book_id = book.id
    return book_id

@pytest.fixture
def sample_comment(app, sample_book):
    """Create a sample comment for testing."""
    with app.app_context():
        comment = Comment(
            book_id=sample_book,
            author="Test Reviewer",
            content="Great book!",
            rating=5
        )
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id
    return comment_id


# ============ BOOK API TESTS ============

class TestBookAPI:
    """Test suite for Book APIs"""
    
    def test_get_all_books_empty(self, client):
        """Test getting all books when database is empty"""
        response = client.get('/api/books')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_book_success(self, client):
        """Test successful book creation"""
        data = {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald',
            'isbn': '978-0-7432-7356-5',
            'publication_year': 1925,
            'description': 'Classic novel',
            'quantity': 3
        }
        response = client.post('/api/books', json=data)
        assert response.status_code == 201
        assert response.json['title'] == 'The Great Gatsby'
        assert response.json['author'] == 'F. Scott Fitzgerald'
    
    def test_create_book_missing_required_fields(self, client):
        """Test book creation with missing required fields"""
        data = {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald'
            # Missing ISBN
        }
        response = client.post('/api/books', json=data)
        assert response.status_code == 400
        assert 'Missing required fields' in response.json['error']
    
    def test_create_book_duplicate_isbn(self, client):
        """Test book creation with duplicate ISBN"""
        data = {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald',
            'isbn': '978-0-7432-7356-5'
        }
        response1 = client.post('/api/books', json=data)
        assert response1.status_code == 201
        
        response2 = client.post('/api/books', json=data)
        assert response2.status_code == 409
    
    def test_get_book_success(self, client, sample_book):
        """Test getting a specific book"""
        response = client.get(f'/api/books/{sample_book}')
        assert response.status_code == 200
        assert response.json['title'] == 'Test Book'
        assert response.json['author'] == 'Test Author'
    
    def test_get_book_not_found(self, client):
        """Test getting a non-existent book"""
        response = client.get('/api/books/999')
        assert response.status_code == 404
    
    def test_update_book_success(self, client, sample_book):
        """Test successful book update"""
        data = {
            'title': 'Updated Test Book',
            'quantity': 10
        }
        response = client.put(f'/api/books/{sample_book}', json=data)
        assert response.status_code == 200
        assert response.json['title'] == 'Updated Test Book'
        assert response.json['quantity'] == 10
    
    def test_update_book_not_found(self, client):
        """Test updating a non-existent book"""
        data = {'title': 'Updated Book'}
        response = client.put('/api/books/999', json=data)
        assert response.status_code == 404
    
    def test_update_book_duplicate_isbn(self, client):
        """Test updating book with duplicate ISBN"""
        # Create two books
        data1 = {
            'title': 'Book 1',
            'author': 'Author 1',
            'isbn': '978-0-7432-7356-1'
        }
        data2 = {
            'title': 'Book 2',
            'author': 'Author 2',
            'isbn': '978-0-7432-7356-2'
        }
        response1 = client.post('/api/books', json=data1)
        response2 = client.post('/api/books', json=data2)
        
        book_id_1 = response1.json['id']
        
        # Try to update book 1 with book 2's ISBN
        update_data = {'isbn': '978-0-7432-7356-2'}
        response = client.put(f'/api/books/{book_id_1}', json=update_data)
        assert response.status_code == 409
    
    def test_delete_book_success(self, client, sample_book):
        """Test successful book deletion"""
        book_id = sample_book
        response = client.delete(f'/api/books/{book_id}')
        assert response.status_code == 200
        
        # Verify book is deleted
        response = client.get(f'/api/books/{book_id}')
        assert response.status_code == 404
    
    def test_delete_book_not_found(self, client):
        """Test deleting a non-existent book"""
        response = client.delete('/api/books/999')
        assert response.status_code == 404


# ============ COMMENT CRUD API TESTS ============

class TestCommentAPI:
    """Test suite for Comment CRUD APIs (Task #1)"""
    
    def test_get_all_comments_empty(self, client):
        """Test getting all comments when database is empty"""
        response = client.get('/api/comments')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_comment_success(self, client, sample_book):
        """Test successful comment creation (CREATE - Task #1)"""
        data = {
            'book_id': sample_book,
            'author': 'John Doe',
            'content': 'Excellent book! Highly recommended.',
            'rating': 5
        }
        response = client.post('/api/comments', json=data)
        assert response.status_code == 201
        assert response.json['author'] == 'John Doe'
        assert response.json['content'] == 'Excellent book! Highly recommended.'
        assert response.json['rating'] == 5
        assert response.json['book_id'] == sample_book
    
    def test_create_comment_missing_required_fields(self, client, sample_book):
        """Test comment creation with missing required fields"""
        data = {
            'book_id': sample_book,
            'author': 'John Doe'
            # Missing content
        }
        response = client.post('/api/comments', json=data)
        assert response.status_code == 400
        assert 'Missing required fields' in response.json['error']
    
    def test_create_comment_invalid_book_id(self, client):
        """Test comment creation with non-existent book_id"""
        data = {
            'book_id': 999,
            'author': 'John Doe',
            'content': 'Great book!'
        }
        response = client.post('/api/comments', json=data)
        assert response.status_code == 404
        assert 'Book not found' in response.json['error']
    
    def test_create_comment_invalid_rating(self, client, sample_book):
        """Test comment creation with invalid rating"""
        # Rating > 5
        data = {
            'book_id': sample_book,
            'author': 'John Doe',
            'content': 'Great book!',
            'rating': 6
        }
        response = client.post('/api/comments', json=data)
        assert response.status_code == 400
        assert 'Rating must be an integer between 1 and 5' in response.json['error']
        
        # Rating < 1
        data['rating'] = 0
        response = client.post('/api/comments', json=data)
        assert response.status_code == 400
    
    def test_get_comment_success(self, client, sample_comment):
        """Test getting a specific comment"""
        response = client.get(f'/api/comments/{sample_comment}')
        assert response.status_code == 200
        assert response.json['author'] == 'Test Reviewer'
        assert response.json['content'] == 'Great book!'
        assert response.json['rating'] == 5
    
    def test_get_comment_not_found(self, client):
        """Test getting a non-existent comment"""
        response = client.get('/api/comments/999')
        assert response.status_code == 404
        assert 'Comment not found' in response.json['error']
    
    def test_get_comments_by_book_id(self, client, sample_book, sample_comment):
        """Test getting comments filtered by book_id"""
        response = client.get(f'/api/comments?book_id={sample_book}')
        assert response.status_code == 200
        assert len(response.json) == 1
        assert response.json[0]['book_id'] == sample_book
    
    def test_get_comments_by_invalid_book_id(self, client):
        """Test getting comments for non-existent book"""
        response = client.get('/api/comments?book_id=999')
        assert response.status_code == 404
    
    def test_update_comment_success(self, client, sample_comment):
        """Test successful comment update (UPDATE - Task #1)"""
        data = {
            'content': 'Updated: Still great!',
            'rating': 4
        }
        response = client.put(f'/api/comments/{sample_comment}', json=data)
        assert response.status_code == 200
        assert response.json['content'] == 'Updated: Still great!'
        assert response.json['rating'] == 4
        assert response.json['author'] == 'Test Reviewer'  # Author unchanged
    
    def test_update_comment_author(self, client, sample_comment):
        """Test updating comment author"""
        data = {'author': 'New Author Name'}
        response = client.put(f'/api/comments/{sample_comment}', json=data)
        assert response.status_code == 200
        assert response.json['author'] == 'New Author Name'
    
    def test_update_comment_not_found(self, client):
        """Test updating a non-existent comment"""
        data = {'content': 'Updated content'}
        response = client.put('/api/comments/999', json=data)
        assert response.status_code == 404
    
    def test_update_comment_invalid_rating(self, client, sample_comment):
        """Test updating comment with invalid rating"""
        data = {'rating': 10}
        response = client.put(f'/api/comments/{sample_comment}', json=data)
        assert response.status_code == 400
        assert 'Rating must be an integer between 1 and 5' in response.json['error']
    
    def test_update_comment_no_data(self, client, sample_comment):
        """Test updating comment with no data"""
        response = client.put(f'/api/comments/{sample_comment}', json={})
        assert response.status_code == 400
        assert 'No data provided' in response.json['error']
    
    def test_delete_comment_success(self, client, sample_comment):
        """Test successful comment deletion (DELETE - Task #1)"""
        comment_id = sample_comment
        response = client.delete(f'/api/comments/{comment_id}')
        assert response.status_code == 200
        assert 'Comment deleted successfully' in response.json['message']
        
        # Verify comment is deleted
        response = client.get(f'/api/comments/{comment_id}')
        assert response.status_code == 404
    
    def test_delete_comment_not_found(self, client):
        """Test deleting a non-existent comment"""
        response = client.delete('/api/comments/999')
        assert response.status_code == 404
        assert 'Comment not found' in response.json['error']
    
    def test_multiple_comments_on_single_book(self, client, sample_book):
        """Test creating multiple comments on a single book"""
        book_id = sample_book
        comments_data = [
            {
                'book_id': book_id,
                'author': 'Author 1',
                'content': 'First review',
                'rating': 5
            },
            {
                'book_id': book_id,
                'author': 'Author 2',
                'content': 'Second review',
                'rating': 4
            },
            {
                'book_id': book_id,
                'author': 'Author 3',
                'content': 'Third review',
                'rating': 3
            }
        ]
        
        for comment_data in comments_data:
            response = client.post('/api/comments', json=comment_data)
            assert response.status_code == 201
        
        # Get all comments for the book
        response = client.get(f'/api/comments?book_id={book_id}')
        assert response.status_code == 200
        assert len(response.json) == 3
    
    def test_delete_book_cascades_comments(self, client, sample_book, sample_comment):
        """Test that deleting a book also deletes its comments"""
        book_id = sample_book
        comment_id = sample_comment
        
        # Delete the book
        response = client.delete(f'/api/books/{book_id}')
        assert response.status_code == 200
        
        # Verify comment is also deleted
        response = client.get(f'/api/comments/{comment_id}')
        assert response.status_code == 404


# ============ INTEGRATION TESTS ============

class TestIntegration:
    """Integration tests for complete workflows"""
    
    def test_full_book_and_comment_workflow(self, client):
        """Test complete workflow: create book, add comments, update, delete"""
        # Create a book
        book_data = {
            'title': 'Python Mastery',
            'author': 'Guido van Rossum',
            'isbn': '978-0-13-468599-1',
            'description': 'Learn Python',
            'quantity': 5
        }
        response = client.post('/api/books', json=book_data)
        assert response.status_code == 201
        book_id = response.json['id']
        
        # Add multiple comments
        comment_ids = []
        for i in range(3):
            comment_data = {
                'book_id': book_id,
                'author': f'Reviewer {i+1}',
                'content': f'Comment {i+1}',
                'rating': i+3
            }
            response = client.post('/api/comments', json=comment_data)
            assert response.status_code == 201
            comment_ids.append(response.json['id'])
        
        # Get all comments for the book
        response = client.get(f'/api/comments?book_id={book_id}')
        assert response.status_code == 200
        assert len(response.json) == 3
        
        # Update a comment
        update_data = {'content': 'Updated comment', 'rating': 5}
        response = client.put(f'/api/comments/{comment_ids[0]}', json=update_data)
        assert response.status_code == 200
        
        # Delete a comment
        response = client.delete(f'/api/comments/{comment_ids[1]}')
        assert response.status_code == 200
        
        # Verify comment count reduced
        response = client.get(f'/api/comments?book_id={book_id}')
        assert len(response.json) == 2
        
        # Delete the book
        response = client.delete(f'/api/books/{book_id}')
        assert response.status_code == 200
        
        # Verify all comments are deleted
        response = client.get('/api/comments')
        assert len(response.json) == 0
