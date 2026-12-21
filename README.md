# File-Based Student Management System (Python)

A command-line Python application for managing student records using a single comma-separated text file: `Students.txt`.

## Features

- **Add Student (`add_student`):** Prompts for student ID, name, branch, age, and place, checks for duplicate IDs, and appends the record to `Students.txt`.
- **Delete Student (`delete_student`):** Removes a student record matching the entered ID and rewrites `Students.txt`.
- **Update Student (`update_student`):** Interactive menu (`match`/`case`) to update a student's name, branch, age, place, or all details.
- **Search Student (`search_student`):** Looks up a student by ID and prints a formatted ASCII table row.
- **View All Students (`view_all_students`):** Displays all stored student records in a fixed-width ASCII table.

## Project Structure

- `add_student()` — Appends new student records after duplicate checking.
- `delete_student()` — Filters out the target ID and rewrites the file.
- `update_student()` — Edits specific or all fields of an existing student record.
- `search_student()` — Finds and displays one student record.
- `view_all_students()` — Lists all student records.
- Interactive CLI loop (`1`–`6`) — Main menu for running CRUD and search operations.

## Data File

### `Students.txt`
Comma-separated records (no header row):
```text
id,name,branch,age,place