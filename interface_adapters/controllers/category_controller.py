"""
Category Controller

Receives category requests and delegates them to the
appropriate use case. It coordinates the application flow
without implementing business rules.
"""


class CategoryController:
    def __init__(self, use_case):
        self.use_case = use_case

    def handle(self, *args, **kwargs):
        return self.use_case.execute(*args, **kwargs)
