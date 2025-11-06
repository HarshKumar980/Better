from flask import Blueprint, request, jsonify
from . import db
from .models import Book, Comment
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

# Define blueprints
books_bp = Blueprint('books', __name__, url_prefix='/api/books')
comments_bp = Blueprint('comments', __name__, url_prefix='/api/comments')

# ============ BOOK ROUTES ============

@books_bp.route('', methods=['GET'])
def get_all_books():
    """Get all books"""
    try:
        books = Book.query.all()
        return jsonify([book.to_dict() for book in books]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@books_bp.route('/<int:book_id>', methods=['GET'])
def get_book(book_id):
    """Get a specific book"""
    try:
        book = Book.query.get_or_404(book_id)
        return jsonify(book.to_dict()), 200
    except Exception as e:
        return jsonify({'error': 'Book not found'}), 404

@books_bp.route('', methods=['POST'])
def create_book():
    """Create a new book"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not all(k in data for k in ['title', 'author', 'isbn']):
            return jsonify({'error': 'Missing required fields: title, author, isbn'}), 400
        
        # Check if ISBN already exists
        if Book.query.filter_by(isbn=data['isbn']).first():
            return jsonify({'error': 'ISBN already exists'}), 409
        
        book = Book(
            title=data['title'],
            author=data['author'],
            isbn=data['isbn'],
            publication_year=data.get('publication_year'),
            description=data.get('description'),
            quantity=data.get('quantity', 1)
        )
        
        db.session.add(book)
        db.session.commit()
        
        return jsonify(book.to_dict()), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Duplicate entry or constraint violation'}), 409
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@books_bp.route('/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    """Update a book"""
    try:
        book = Book.query.get_or_404(book_id)
        data = request.get_json()
        
        # Update fields if provided
        if 'title' in data:
            book.title = data['title']
        if 'author' in data:
            book.author = data['author']
        if 'isbn' in data:
            # Check for duplicate ISBN (excluding current book)
            existing = Book.query.filter(Book.isbn == data['isbn'], Book.id != book_id).first()
            if existing:
                return jsonify({'error': 'ISBN already exists'}), 409
            book.isbn = data['isbn']
        if 'publication_year' in data:
            book.publication_year = data['publication_year']
        if 'description' in data:
            book.description = data['description']
        if 'quantity' in data:
            book.quantity = data['quantity']
        
        db.session.commit()
        return jsonify(book.to_dict()), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Duplicate entry or constraint violation'}), 409
    except Exception as e:
        db.session.rollback()
        if '404' in str(e):
            return jsonify({'error': 'Book not found'}), 404
        return jsonify({'error': str(e)}), 500

@books_bp.route('/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    """Delete a book and all its comments"""
    try:
        book = Book.query.get_or_404(book_id)
        db.session.delete(book)
        db.session.commit()
        return jsonify({'message': 'Book deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        if '404' in str(e):
            return jsonify({'error': 'Book not found'}), 404
        return jsonify({'error': str(e)}), 500

# ============ COMMENT ROUTES (CRUD for comments on tasks/books) ============

@comments_bp.route('', methods=['GET'])
def get_all_comments():
    """Get all comments (optionally filtered by book_id)"""
    try:
        book_id = request.args.get('book_id', type=int)
        
        if book_id:
            # Check if book exists
            Book.query.get_or_404(book_id)
            comments = Comment.query.filter_by(book_id=book_id).all()
        else:
            comments = Comment.query.all()
        
        return jsonify([comment.to_dict() for comment in comments]), 200
    except Exception as e:
        if '404' in str(e):
            return jsonify({'error': 'Book not found'}), 404
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/<int:comment_id>', methods=['GET'])
def get_comment(comment_id):
    """Get a specific comment"""
    try:
        comment = Comment.query.get_or_404(comment_id)
        return jsonify(comment.to_dict()), 200
    except Exception as e:
        return jsonify({'error': 'Comment not found'}), 404

@comments_bp.route('', methods=['POST'])
def create_comment():
    """Create a new comment for a book (Task #1 - CREATE)"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not all(k in data for k in ['book_id', 'author', 'content']):
            return jsonify({'error': 'Missing required fields: book_id, author, content'}), 400
        
        book_id = data['book_id']
        
        # Check if book exists
        book = Book.query.get_or_404(book_id)
        
        # Validate rating if provided
        if 'rating' in data:
            rating = data['rating']
            if not isinstance(rating, int) or rating < 1 or rating > 5:
                return jsonify({'error': 'Rating must be an integer between 1 and 5'}), 400
        
        comment = Comment(
            book_id=book_id,
            author=data['author'],
            content=data['content'],
            rating=data.get('rating')
        )
        
        db.session.add(comment)
        db.session.commit()
        
        return jsonify(comment.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        if '404' in str(e):
            return jsonify({'error': 'Book not found'}), 404
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/<int:comment_id>', methods=['PUT'])
def update_comment(comment_id):
    """Update a comment for a book (Task #1 - UPDATE)"""
    try:
        comment = Comment.query.get_or_404(comment_id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update fields if provided
        if 'author' in data:
            comment.author = data['author']
        if 'content' in data:
            comment.content = data['content']
        if 'rating' in data:
            rating = data['rating']
            if not isinstance(rating, int) or rating < 1 or rating > 5:
                return jsonify({'error': 'Rating must be an integer between 1 and 5'}), 400
            comment.rating = rating
        
        db.session.commit()
        return jsonify(comment.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        if '404' in str(e):
            return jsonify({'error': 'Comment not found'}), 404
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    """Delete a comment for a book (Task #1 - DELETE)"""
    try:
        comment = Comment.query.get_or_404(comment_id)
        db.session.delete(comment)
        db.session.commit()
        return jsonify({'message': 'Comment deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        if '404' in str(e):
            return jsonify({'error': 'Comment not found'}), 404
        return jsonify({'error': str(e)}), 500

# ============ HEALTH CHECK ============

@books_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200
