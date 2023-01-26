# The NC Merch API

This API concerns sales of highly desirable merch from the coffers of Northcoders.

To run the API locally, you will need a file of environment variables that is not saved in source control. If you are authorised to view this API, you will have received the relevant file. Then:
1. Fork and clone the repo.
1. Ensure that your Python interpreter is Python 3.9.7 - you may use a tool like `pyenv`.
1. Create and activate a virtual environment:
  ```bash
  python -m venv venv
  source venv/bin/activate
  ```
4. Install the dependencies:
  ```bash
  pip install -r requirements.txt
  ```
5. Set the `PYTHONPATH`
  ```bash
  export PYTHONPATH=$(pwd)
  ```
6. Add the supplied `.env` file to the root level of the project.
7. Run the tests. They should all be working but maybe one or two aren't. Stuff happens...
  ```bash
  pytest
  ```
8. Start the server by running:
  ```bash
  python src/api/app.py
  ```
9. Navigate to `localhost:8000/api/ui/` to view the API documentation page.
10. Then you can navigate to the endpoint of your choice, e.g. `localhost:8000/api/categories`.
