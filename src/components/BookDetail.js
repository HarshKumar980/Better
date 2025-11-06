import React, { useState, useEffect } from 'react';
import { commentAPI } from '../api';
import CommentForm from './CommentForm';
import CommentList from './CommentList';
import '../styles/BookDetail.css';

const BookDetail = ({ book, onBack }) => {
  const [comments, setComments] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadComments();
  }, [book.id]);

  const loadComments = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await commentAPI.getAll(book.id);
      setComments(response.data);
    } catch (err) {
      setError('Failed to load comments');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="book-detail">
      <button className="btn btn-back" onClick={onBack}>← Back to Library</button>

      <div className="book-header">
        <div className="book-info">
          <h1>{book.title}</h1>
          <p className="book-author">by {book.author}</p>
          <div className="book-meta">
            <span className="meta-item">
              <strong>ISBN:</strong> {book.isbn}
            </span>
            <span className="meta-item">
              <strong>Year:</strong> {book.publication_year}
            </span>
            <span className="meta-item">
              <strong>Available:</strong> {book.quantity}
            </span>
          </div>
          {book.description && (
            <p className="book-description">{book.description}</p>
          )}
        </div>
      </div>

      <div className="comments-section">
        <div className="comments-header">
          <h2>Comments ({book.comments_count || comments.length})</h2>
          {error && <div className="error-message">{error}</div>}
        </div>

        <CommentForm bookId={book.id} onCommentAdded={loadComments} />

        {loading ? (
          <div className="loading">Loading comments...</div>
        ) : (
          <CommentList bookId={book.id} comments={comments} onCommentUpdated={loadComments} />
        )}
      </div>
    </div>
  );
};

export default BookDetail;
