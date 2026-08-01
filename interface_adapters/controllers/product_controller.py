"""
Product Controller

Receives product requests from the presentation layer.
It invokes the appropriate use case and returns the result
without containing business logic.
"""


class ProductController:
    def __init__(self, use_case):
        self.use_case = use_case

    def handle(self, *args, **kwargs):
        return self.use_case.execute(*args, **kwargs)