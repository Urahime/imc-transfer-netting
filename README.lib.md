External Libraries Used

This project uses a minimal set of external Python libraries to remain lightweight and interview-friendly.

1. pytest

Purpose: Testing framework.

Why: Easy to write unit and end-to-end tests, discoverable by default (pytest -q).

Usage in project:

Validates parsing, netting, and output correctness in the tests/ folder.

Example: pytest tests/ runs all tests.

2. hypothesis

Purpose: Property-based testing library.

Why: Instead of writing only static tests, Hypothesis can generate randomized test cases to stress-test the netting algorithm.

Usage in project:

Used in optional future tests to explore edge cases (large quantities, many accounts).

Helps ensure correctness under unpredictable input.

Standard Library Modules Used

The rest of the project is built entirely with Python standard library, so no extra installation is needed.
Here’s a quick list of the main modules and their roles:

argparse → Command line interface (main.py)

json → Load accounts mapping (accounts.json)

pathlib → File and folder paths (cleaner than os.path)

uuid → Generate unique TrsfId for output transfers

decimal → Precise numeric calculations (avoids float rounding errors in financial amounts)

collections (defaultdict, deque) → Efficient data structures for aggregation and netting

xml.etree.ElementTree → Parse and write XML transfers

Installation

Install required libraries:

pip install -r requirements.txt


Or manually:

pip install pytest hypothesis