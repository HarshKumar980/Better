import React, { useState, useEffect } from 'react';
import { bookAPI } from '../api';
import BookForm from './BookForm';
import BookDetail from './BookDetail';
import '../styles/BookList.css';

const BookList = () => {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [showForm, setShowForm] = useState(false);
  const [editingBook, setEditingBook] = useState(null);
  const [selectedBook, setSelectedBook] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    loadBooks();
  }, []);

  const loadBooks = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await bookAPI.getAll();
      setBooks(response.data);
    } catch (err) {
      setError('Failed to load books');
    } finally {
      setLoading(false);
    }
  };

  const handleAddBook = () => {
    setEditingBook(null);
    setShowForm(true);
  };

  const handleEditBook = (book) => {
    setEditingBook(book);
    setShowForm(true);
  };

  const handleDeleteBook = async (bookId) => {
    if (window.confirm('Are you sure you want to delete this book? All comments will also be deleted.')) {
      try {
        setError(null);
        await bookAPI.delete(bookId);
        await loadBooks();
      } catch (err) {
        setError(err.response?.data?.error || 'Failed to delete book');
      }
    }
  };

  const handleSaveBook = async () => {
    setShowForm(false);
    setEditingBook(null);
    await loadBooks();
  };

  const handleViewDetails = (book) => {
    setSelectedBook(book);
  };

  const handleBackFromDetail = () => {
    setSelectedBook(null);
    loadBooks(); // Refresh to get updated comment count
  };

  const filteredBooks = books.filter(book =>
    book.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    book.author.toLowerCase().includes(searchTerm.toLowerCase()) ||
    book.isbn.includes(searchTerm)
  );

  if (selectedBook) {
    return <BookDetail book={selectedBook} onBack={handleBackFromDetail} />;
  }

  return (
    <div className="book-list-container">
      <div className="header">
        <h1>📚 Library Management System</h1>
        <p className="subtitle">Manage your book collection and comments</p>
      </div>

      <div className="controls">
        <div className="search-box">
          <input
            type="text"
            placeholder="Search by title, author, or ISBN..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="search-input"
          />
        </div>
        <button
          className="btn btn-primary btn-add"
          onClick={handleAddBook}
          disabled={loading}
        >
          + Add New Book
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {showForm && (
        <div className="modal-overlay">
          <div className="modal-content">
            <BookForm
              book={editingBook}
              onSave={handleSaveBook}
              onCancel={() => {
                setShowForm(false);
                setEditingBook(null);
              }}
            />
          </div>
        </div>
      )}

      {loading && !showForm ? (
        <div className="loading">Loading books...</div>
      ) : filteredBooks.length === 0 ? (
        <div className="empty-state">
          <p>📖 No books found. {searchTerm ? 'Try adjusting your search.' : 'Add your first book!'}</p>
        </div>
      ) : (
        <div className="books-grid">
          {filteredBooks.map((book) => (
            <div key={book.id} className="book-card">
              <div className="book-card-header">
                <h3>{book.title}</h3>
              </div>
              <div className="book-card-body">
                <p className="author">{book.author}</p>
                <p className="isbn">ISBN: {book.isbn}</p>
                <p className="year">{book.publication_year}</p>
                <p className="quantity">Stock: {book.quantity}</p>
                <p className="comments">
                  💬 {book.comments_count} {book.comments_count === 1 ? 'comment' : 'comments'}
                </p>
              </div>
              <div className="book-card-actions">
                <button
                  className="btn btn-small btn-view"
                  onClick={() => handleViewDetails(book)}
                >
                  View
                </button>
                <button
                  className="btn btn-small btn-edit"
                  onClick={() => handleEditBook(book)}
                >
                  Edit
                </button>
                <button
                  className="btn btn-small btn-delete"
                  onClick={() => handleDeleteBook(book.id)}
                >
                  Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default BookList;
