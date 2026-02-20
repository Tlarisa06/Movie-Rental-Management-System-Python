# Movie-Rental-Management-System

This Python project is a comprehensive **Movie Rental Management System** designed with a modular architecture that separates domain models, business logic (operations), and user interface. It allows users to manage a database of clients and movies, facilitating film rentals and tracking client history.

---

## Features

* **Client Management**: Create and store client profiles with unique IDs, names, and CNPs (Personal Identification Numbers).
* **Movie Inventory**: Maintain a list of movies, including their unique IDs, titles, and genres.
* **Rental System**: Link movies to clients through a rental operation, maintaining an internal record of rented movie IDs for each client.
* **Advanced Filtering**: Filter and display movies based on title length comparisons using overloaded operators.
* **Robust Testing**: Comprehensive test suites for both domain models and operations to ensure system integrity.
* **Console Interface**: A user-friendly command-line menu to perform all CRUD (Create, Read, Update, Delete) and rental operations.

---

## Architecture

The project follows a tiered structure to ensure high cohesion and low coupling:

[Image of a tiered software architecture diagram showing Domain, Operations/Service, and UI layers]

| Layer | Responsibility |
| :--- | :--- |
| **Domain** | Defines core entities (`Client`, `Movie`) and basic data structures. |
| **Operations** | Implements business logic, such as adding clients, finding movies by ID, and processing rentals. |
| **UI (Console)** | Handles user input/output and coordinates calls to the operations layer. |
| **Testing** | Validates the functionality of domain models and business operations. |

---

## Usage Options

Upon running `main.py`, the user is presented with the following menu options:

1. **Add Movie**: Register a new movie in the system.
2. **Add Client**: Register a new client with a unique ID and CNP.
3. **Display Movies**: List all movies currently in the inventory.
4. **Display Clients**: List all registered clients.
5. **Delete Movies**: Clear the movie inventory.
6. **Delete Clients**: Clear the client database.
7. **Rent Movie**: Assign a movie ID to a specific client ID.
8. **Client History**: Display all movies rented by a specific client.
9. **Title Filter**: Display movies with titles shorter than a specified movie's ID.
* **x**: Exit the program.

---

## Technical Specifications

### Data Persistence
The current version uses **In-Memory Storage**. All clients and movies are stored in internal Python lists within the `ClientOperations` and `MovieOperations` classes, meaning data is reset when the program terminates.

### Error Handling
The system includes `try-except` blocks to handle common input errors:
* **ValueError**: Triggered when non-numeric values are entered for IDs or CNPs.
* **ID Uniqueness**: A `ValueError` is raised if an attempt is made to add a client or movie with an existing ID.

### Integrity Checks
The `test_all()` function in `main.py` automatically runs all unit tests for domain entities and operation logic every time the application
