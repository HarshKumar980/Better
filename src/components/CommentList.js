import React, { useState, useEffect } from 'react';
import { commentAPI } from '../api';
import '../styles/CommentList.css';

const CommentList = ({ bookId, comments, onCommentUpdated }) => {
  const [editingId, setEditingId] = useState(null);
  const [editData, setEditData] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleEdit = (comment) => {
    setEditingId(comment.id);
    setEditData({
      author: comment.author,
      content: comment.content,
      rating: comment.rating || 0,
    });
  };

  const handleSaveEdit = async (commentId) => {
    try {
      setLoading(true);
      setError(null);
      await commentAPI.update(commentId, editData);
      setEditingId(null);
      onCommentUpdated();
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to update comment');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (commentId) => {
    if (window.confirm('Are you sure you want to delete this comment?')) {
      try {
        setLoading(true);
        setError(null);
        await commentAPI.delete(commentId);
        onCommentUpdated();
      } catch (err) {
        setError(err.response?.data?.error || 'Failed to delete comment');
      } finally {
        setLoading(false);
      }
    }
  };

  const handleCancel = () => {
    setEditingId(null);
    setEditData({});
  };

  if (!comments || comments.length === 0) {
    return <div className="comment-list-empty">No comments yet. Be the first to comment!</div>;
  }

  return (
    <div className="comment-list">
      {error && <div className="error-message">{error}</div>}
      {comments.map((comment) => (
        <div key={comment.id} className="comment-item">
          {editingId === comment.id ? (
            <div className="comment-edit">
              <div className="form-group">
                <label>Author:</label>
                <input
                  type="text"
                  value={editData.author}
                  onChange={(e) =>
                    setEditData({ ...editData, author: e.target.value })
                  }
                  disabled={loading}
                />
              </div>
              <div className="form-group">
                <label>Comment:</label>
                <textarea
                  value={editData.content}
                  onChange={(e) =>
                    setEditData({ ...editData, content: e.target.value })
                  }
                  disabled={loading}
                  rows="3"
                />
              </div>
              <div className="form-group">
                <label>Rating:</label>
                <select
                  value={editData.rating}
                  onChange={(e) =>
                    setEditData({ ...editData, rating: parseInt(e.target.value) })
                  }
                  disabled={loading}
                >
                  <option value="0">No rating</option>
                  <option value="1">1 - Poor</option>
                  <option value="2">2 - Fair</option>
                  <option value="3">3 - Good</option>
                  <option value="4">4 - Very Good</option>
                  <option value="5">5 - Excellent</option>
                </select>
              </div>
              <div className="button-group">
                <button
                  onClick={() => handleSaveEdit(comment.id)}
                  disabled={loading}
                  className="btn btn-primary"
                >
                  {loading ? 'Saving...' : 'Save'}
                </button>
                <button
                  onClick={handleCancel}
                  disabled={loading}
                  className="btn btn-secondary"
                >
                  Cancel
                </button>
              </div>
            </div>
          ) : (
            <div className="comment-display">
              <div className="comment-header">
                <span className="comment-author">{comment.author}</span>
                {comment.rating && (
                  <span className="comment-rating">
                    {'★'.repeat(comment.rating)}{'☆'.repeat(5 - comment.rating)}
                  </span>
                )}
                <span className="comment-date">
                  {new Date(comment.created_at).toLocaleDateString()}
                </span>
              </div>
              <p className="comment-content">{comment.content}</p>
              <div className="comment-actions">
                <button
                  onClick={() => handleEdit(comment)}
                  className="btn btn-small btn-edit"
                  disabled={loading}
                >
                  Edit
                </button>
                <button
                  onClick={() => handleDelete(comment.id)}
                  className="btn btn-small btn-delete"
                  disabled={loading}
                >
                  Delete
                </button>
              </div>
            </div>
          )}
        </div>
      ))}
    </div>
  );
};

export default CommentList;
