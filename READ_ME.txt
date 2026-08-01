# Stock Management

A simple **Stock Management System** developed in **Python** following the principles of **Clean Architecture**.

The purpose of this project is to demonstrate how a software application can be designed using a layered architecture that separates business logic from external technologies. The system focuses exclusively on **inventory management**, including products, categories, and stock movements.

---

# Objectives

The project aims to:

- Learn and apply Clean Architecture.
- Practice Object-Oriented Programming (OOP).
- Separate business rules from infrastructure.
- Implement the Repository Pattern.
- Build a modular and maintainable application.

---

# Features

- Product Management
- Category Management
- Stock Movement Tracking
- Command Line Interface (CLI)
- Database Abstraction
- Layered Architecture

---

# Project Structure

```text
src/
│
├── entities/
│ ├── product.py
│ ├── category.py
│ └── stock_movement.py
│
├── use_cases/
│ ├── product/
│ │ ├── create_product.py
│ │ ├── update_product.py
│ │ ├── delete_product.py
│ │ ├── get_product.py
│ │ └── list_products.py
│ │
│ ├── category/
│ │ ├── create_category.py
│ │ ├── update_category.py
│ │ ├── delete_category.py
│ │ ├── get_category.py
│ │ └── list_categories.py
│ │
│ └── stock_movement/
│ ├── create_stock_movement.py
│ ├── update_stock_movement.py
│ ├── delete_stock_movement.py
│ ├── get_stock_movement.py
│ └── list_stock_movements.py
│
├── interface_adapters/
│ ├── controllers/
│ │ ├── product_controller.py
│ │ ├── category_controller.py
│ │ └── stock_movement_controller.py
│ │
│ ├── presenters/
│ │ ├── product_presenter.py
│ │ ├── category_presenter.py
│ │ └── stock_movement_presenter.py
│ │
│ └── repositories/
│ ├── product_repository.py
│ ├── category_repository.py
│ └── stock_movement_repository.py
│
├── frameworks_and_drivers/
│ ├── database/
│ │ ├── connection.py
│ │ ├── postgres_product_repository.py
│ │ ├── postgres_category_repository.py
│ │ └── postgres_stock_movement_repository.py
│ │
│ └── cli/
│ ├── menu.py
│ ├── product_menu.py
│ ├── category_menu.py
│ └── stock_menu.py
│
└── main.py
```

---

# Project Layers

The project is organized into four main layers following the **Clean Architecture** model.

---

# 1. Entities

The **Entities** layer represents the heart of the application.

It contains the business objects and the core business rules that remain independent of databases, frameworks, user interfaces, or external technologies.

## Files

### product.py

Represents an inventory product.

Stores information such as:

- Product ID
- Name
- Description
- SKU
- Quantity
- Minimum Stock
- Category
- Creation Date
- Update Date

It also provides business methods such as stock validation, stock addition, and stock removal.

---

### category.py

Represents a product category.

A category groups products sharing the same purpose or characteristics.

It validates category information and manages category updates.

---

### stock_movement.py

Represents every inventory transaction.

A stock movement records:

- Product concerned
- Movement type (IN / OUT)
- Quantity
- Date
- Note

This entity guarantees the integrity of inventory transactions.

---

# 2. Use Cases

The **Use Cases** layer contains the application business logic.

Each file represents one action that the user can perform.

The use cases coordinate entities and repositories without depending on databases or frameworks.

---

## Product Use Cases

### create_product.py

Creates a new product.

---

### update_product.py

Updates an existing product.

---

### delete_product.py

Deletes a product.

---

### get_product.py

Retrieves a product using its unique identifier.

---

### list_products.py

Returns every product stored in the inventory.

---

## Category Use Cases

### create_category.py

Creates a new category.

---

### update_category.py

Updates an existing category.

---

### delete_category.py

Deletes a category.

---

### get_category.py

Retrieves one category.

---

### list_categories.py

Returns every category.

---

## Stock Movement Use Cases

### create_stock_movement.py

Creates a stock movement.

---

### update_stock_movement.py

Updates a stock movement.

---

### delete_stock_movement.py

Deletes a stock movement.

---

### get_stock_movement.py

Retrieves one stock movement.

---

### list_stock_movements.py

Returns every stock movement recorded in the inventory.

---

# 3. Interface Adapters

This layer connects the application business logic with external technologies.

It transforms requests into use case calls and converts entities into responses suitable for presentation.

---

## Controllers

Controllers receive requests from the user interface.

They invoke the appropriate use case and return the result.

### Files

- product_controller.py
- category_controller.py
- stock_movement_controller.py

---

## Presenters

Presenters prepare application responses before displaying them.

They transform entities into a readable format for the CLI or future interfaces.

### Files

- product_presenter.py
- category_presenter.py
- stock_movement_presenter.py

---

## Repository Interfaces

Repositories define the persistence contracts used by the application.

The business logic depends only on these interfaces rather than concrete database implementations.

### Files

- product_repository.py
- category_repository.py
- stock_movement_repository.py

---

# 4. Frameworks and Drivers

This layer contains every external technology used by the application.

Only this layer changes if the database or user interface changes.

---

## Database

Contains the database implementation.

### connection.py

Creates and manages the database connection.

---

### postgres_product_repository.py

Implements product persistence.

---

### postgres_category_repository.py

Implements category persistence.

---

### postgres_stock_movement_repository.py

Implements stock movement persistence.

---

## Command Line Interface (CLI)

Provides a simple terminal interface allowing users to interact with the application.

### menu.py

Displays the application's main menu.

---

### product_menu.py

Handles every product-related interaction.

---

### category_menu.py

Handles every category-related interaction.

---

### stock_menu.py

Handles inventory movement operations.

---

# main.py

The application's entry point.

Its responsibilities are:

- Initialize the database connection.
- Create repository implementations.
- Instantiate all use cases.
- Inject dependencies into controllers.
- Launch the command-line interface.

This file acts as the **Composition Root**, assembling every component before the application starts.

---

# Application Flow

```text
User
│
▼
CLI
│
▼
Controller
│
▼
Use Case
│
▼
Entity
│
▼
Repository Interface
│
▼
Database Repository
│
▼
Database
```

Every layer communicates only with the next layer, ensuring low coupling and high maintainability.

---

# Technologies

- Python 3
- SQLite / PostgreSQL
- Object-Oriented Programming (OOP)
- Clean Architecture
- Repository Pattern
- Dependency Injection

---

# Architecture Principles

- Separation of Concerns
- Single Responsibility Principle
- Dependency Inversion Principle
- Layered Architecture
- Domain-Driven Design Concepts

---

# Future Improvements

- REST API with FastAPI
- Authentication
- Unit Tests
- Docker Support
- Logging
- Configuration Management
- Inventory Reports
- Low Stock Alerts

---

# Author

**Wade-Ashley THERMIDOR**

Computer Science Student

University Project – Clean Architecture in Python
