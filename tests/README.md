Tests for Mergington High School API

Run the test suite

- Using the project virtualenv (recommended):

  .venv/bin/python -m pytest tests

- Or using the Makefile helper:

  make test

Notes

- Tests use FastAPI's `TestClient` and follow the Arrange-Act-Assert (AAA) pattern.
- The `tests/test_app.py` file covers activity listing, signup, duplicate signup, and participant removal.
