import os

# Base directory is the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
FIGURES_DIR = os.path.join(REPORTS_DIR, "figures")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
NOTEBOOKS_DIR = os.path.join(BASE_DIR, "notebooks")

def setup_directories():
    """Create project directories if they do not exist."""
    for directory in [DATA_DIR, REPORTS_DIR, FIGURES_DIR, OUTPUTS_DIR, NOTEBOOKS_DIR]:
        os.makedirs(directory, exist_ok=True)
    print("Project directory structure verified/created.")
