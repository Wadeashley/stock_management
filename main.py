"""
Application Entry Point

Builds and connects all application components.
It initializes the infrastructure, injects dependencies,
and starts the command-line interface.
"""

# ==============================
# Database Connection
# ==============================

from frameworks_and_drivers.database.connection import DatabaseConnection

# ==============================
# Repository Implementations
# ==============================

from frameworks_and_drivers.database.postgres_product_repository import (
    PostgreSQLProductRepository,
)

from frameworks_and_drivers.database.postgres_category import (
    PostgreSQLCategoryRepository,
)

from frameworks_and_drivers.database.postgres_stock_movement import (
    PostgreSQLStockMovementRepository,
)

# ==============================
# Product Use Cases
# ==============================

from use_cases.create_product import CreateProduct
from use_cases.update_product import UpdateProduct
from use_cases.delete_product import DeleteProduct
from use_cases.get_product import GetProduct
from use_cases.list_product import ListProducts

# ==============================
# Category Use Cases
# ==============================

from use_cases.create_category import CreateCategory
from use_cases.update_category import UpdateCategory
from use_cases.delete_category import DeleteCategory
from use_cases.get_category import GetCategory
from use_cases.list_category import ListCategories

# ==============================
# Stock Movement Use Cases
# ==============================

from use_cases.create_stock_movement import (
CreateStockMovement,
)

from use_cases.update_stock_movement import (
UpdateStockMovement,
)

from use_cases.delete_stock_movement import (
DeleteStockMovement,
)

from use_cases.get_stock_movement import (
GetStockMovement,
)

from use_cases.list_stock_movement import (
ListStockMovements,
)

# ==============================
# Controllers
# ==============================

from interface_adapters.controllers.product_controller import (
ProductController,
)

from interface_adapters.controllers.category_controller import (
CategoryController,
)

from interface_adapters.controllers.stock_movement_controller import (
StockMovementController,
)

# ==============================
# CLI
# ==============================

from frameworks_and_drivers.cli.menu import Menu


def main():
    """
    Creates all application dependencies and starts the CLI.
    """

# ---------------------------------
# Create database connection
# ---------------------------------

database = DatabaseConnection(
    host="localhost",
    database="stock_management",
    user="postgres",
    password="password"
    ).connect()

# ---------------------------------
# Create repositories
# ---------------------------------

product_repository = PostgreSQLProductRepository(database)

category_repository = PostgreSQLCategoryRepository(database)

stock_repository = PostgreSQLStockMovementRepository(database)

# ---------------------------------
# Create Product Use Cases
# ---------------------------------

create_product = CreateProduct(product_repository)
update_product = UpdateProduct(product_repository)
delete_product = DeleteProduct(product_repository)
get_product = GetProduct(product_repository)
list_products = ListProducts(product_repository)

# ---------------------------------
# Create Category Use Cases
# ---------------------------------

create_category = CreateCategory(category_repository)
update_category = UpdateCategory(category_repository)
delete_category = DeleteCategory(category_repository)
get_category = GetCategory(category_repository)
list_categories = ListCategories(category_repository)

# ---------------------------------
# Create Stock Use Cases
# ---------------------------------

create_stock = CreateStockMovement(stock_repository)
update_stock = UpdateStockMovement(stock_repository)
delete_stock = DeleteStockMovement(stock_repository)
get_stock = GetStockMovement(stock_repository)
list_stock = ListStockMovements(stock_repository)

# ---------------------------------
# Create Controllers
# ---------------------------------

product_controller = ProductController(create_product)

category_controller = CategoryController(create_category)

stock_controller = StockMovementController(create_stock)

# ---------------------------------
# Start CLI
# ---------------------------------

menu = Menu(
    product_controller=product_controller,
    category_controller=category_controller,
    stock_controller=stock_controller
    )
menu.display()

if __name__ == "__main__":
    main()
