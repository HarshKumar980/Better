#!/usr/bin/env python
import os
from app import create_app, db
from app.models import Book, Comment

app = create_app(os.environ.get('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'Book': Book, 'Comment': Comment}

if __name__ == '__main__':
    app.run(debug=True)
