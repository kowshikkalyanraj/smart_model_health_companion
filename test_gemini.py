import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.gemini_api import get_gemini_answer

print("🔍 Testing Gemini...")
print(get_gemini_answer("I’m feeling sad today."))
