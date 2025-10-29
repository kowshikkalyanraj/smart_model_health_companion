import os
import sys

# ✅ Ensure the current directory is added to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# ✅ Import after path is fixed
from utils.gemini_api import get_gemini_answer

# ✅ Run a test query
if __name__ == "__main__":
    print("🔍 Testing Gemini model...")
    response = get_gemini_answer("I’m feeling low and unmotivated today.")
    print("Gemini Response:", response)
