import os
import sys

# Ensure project root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

os.environ["TESTING"] = "1"
os.environ["NEXUS_DISABLE_KAFKA"] = "1"
os.environ["GROQ_API_KEY"] = "mock_key_for_testing"
