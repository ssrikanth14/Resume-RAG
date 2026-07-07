import os
import sys


def setup():
    """
    Add the project root directory to Python's module search path.
    This allows notebooks to import modules from the app package.
    """

    project_root = os.path.abspath("..")

    if project_root not in sys.path:
        sys.path.append(project_root)

    print(f"✅ Project root added: {project_root}")