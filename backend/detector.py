import re
from pygments.lexers import guess_lexer, get_lexer_for_filename
from pygments.util import ClassNotFound

LIBRARY_PATTERNS = {
    "Python": {
        "Pandas": r"import pandas|from pandas",
        "NumPy": r"import numpy|from numpy",
        "Matplotlib": r"import matplotlib|from matplotlib",
        "Seaborn": r"import seaborn|from seaborn",
        "Scikit-learn": r"import sklearn|from sklearn",
        "TensorFlow": r"import tensorflow|from tensorflow",
        "PyTorch": r"import torch|from torch",
        "Flask": r"from flask|import flask",
        "Django": r"from django|import django",
        "FastAPI": r"from fastapi|import fastapi",
        "OpenCV": r"import cv2|from cv2",
        "Pillow": r"from PIL|import PIL"
    },
    "JavaScript": {
        "React": r"from\s+['\"]react['\"]|require\(['\"]react['\"]\)",
        "Angular": r"@angular/",
        "Vue.js": r"from\s+['\"]vue['\"]",
        "Express.js": r"require\(['\"]express['\"]\)|from\s+['\"]express['\"]",
        "Next.js": r"from\s+['\"]next/",
        "jQuery": r"jquery"
    },
    "Java": {
        "Spring": r"org\.springframework",
        "Hibernate": r"org\.hibernate",
        "JUnit": r"org\.junit"
    },
    "C++": {
        "Boost": r"#include\s*<boost/",
        "OpenCV": r"#include\s*<opencv"
    },
    "C#": {
        ".NET": r"using\s+System",
        "Entity Framework": r"Microsoft\.EntityFramework"
    }
}


def detect_language(code, filename=None):
    if not code.strip():
        return "Unknown"

    try:
        if filename:
            lexer = get_lexer_for_filename(filename, code=code)
        else:
            lexer = guess_lexer(code)

        return lexer.name

    except ClassNotFound:
        return "Unknown"


def detect_libraries(code, language):
    detected = []

    patterns = LIBRARY_PATTERNS.get(language, {})

    for library, pattern in patterns.items():
        if re.search(pattern, code, re.IGNORECASE):
            detected.append(library)

    return detected


def detect_code(code, filename=None):
    language = detect_language(code, filename)
    libraries = detect_libraries(code, language)

    return {
        "language": language,
        "libraries": libraries,
        "status": "Analysis Complete"
    }


if __name__ == "__main__":
    sample_code = """
import pandas as pd
import numpy as np

data = np.array([10, 20, 30])
print(pd.DataFrame(data))
"""

    result = detect_code(sample_code, "sample.py")

    print("CodeSense Detection Results")
    print("---------------------------")
    print("Language:", result["language"])
    print("Libraries:", result["libraries"])
    print("Status:", result["status"])