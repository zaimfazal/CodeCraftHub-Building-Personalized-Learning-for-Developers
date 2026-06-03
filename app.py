"""
CodeCraftHub - A Simple Learning Platform REST API
====================================================
This Flask application provides REST API endpoints to manage courses
that developers want to learn. Data is stored in a JSON file.
"""

from flask import Flask, jsonify, request
import json
import os
from datetime import datetime

# Initialize the Flask application
app = Flask(__name__)

# ============================================================
# CONSTANTS - Configuration values used throughout the app
# ============================================================

# Name of the JSON file that stores all course data
DATA_FILE = 'courses.json'

# Valid status values - any other value will be rejected
VALID_STATUSES = ['Not Started', 'In Progress', 'Completed']

# Required fields when creating a new course
REQUIRED_FIELDS = ['name', 'description', 'target_date', 'status']


# ============================================================
# HELPER FUNCTIONS - Reusable functions for file operations
# ============================================================

def initialize_data_file():
    """
    Create courses.json with an empty list if it doesn't exist.
    This runs when the app starts to ensure the file is ready.
    """
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'w') as f:
                # Start with an empty list of courses
                json.dump([], f)
            print(f"✓ Created {DATA_FILE}")
        except IOError as e:
            print(f"✗ Error creating {DATA_FILE}: {e}")


def read_courses():
    """
    Read all courses from the JSON file.
    Returns a list of course dictionaries.
    """
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        # If file doesn't exist, create it and return empty list
        initialize_data_file()
        return []
    except json.JSONDecodeError:
        # If file is corrupted or empty, return empty list
        return []
    except IOError as e:
        # If there's any other file error, raise it to be caught by route
        raise IOError(f"Could not read data file: {e}")


def write_courses(courses):
    """
    Write the list of courses to the JSON file.
    The 'indent=4' makes the JSON file human-readable.
    """
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(courses, f, indent=4)
    except IOError as e:
        raise IOError(f"Could not write to data file: {e}")


def get_next_id(courses):
    """
    Generate the next available ID for a new course.
    If list is empty, start at 1. Otherwise, find max ID and add 1.
    """
    if not courses:
        return 1
    return max(course['id'] for course in courses) + 1


def validate_date_format(date_string):
    """
    Check if a date string matches the YYYY-MM-DD format.
    """
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False


@app.route('/')
def index():
    return jsonify({'message': 'CodeCraftHub API is running'}), 200


if __name__ == '__main__':
    initialize_data_file()
    app.run(host='0.0.0.0', port=5000, debug=True)

    
if __name__ == "__main__":
    initialize_data_file()
    app.run(debug=True)