Generate migrations before first deployment: flask --app run.py db init; flask --app run.py db migrate -m 'Initial schema'; flask --app run.py db upgrade. Commit the generated migrations directory.
