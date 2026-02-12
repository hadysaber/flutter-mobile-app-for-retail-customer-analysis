import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

try:
    from backend.editedOnlyOneID import DatabaseManager
except ImportError:
    # Try direct import if running from backend dir
    try:
        from editedOnlyOneID import DatabaseManager
    except ImportError:
        print("Could not import DatabaseManager. Make sure you are in the root project directory.")
        sys.exit(1)

def test_logging():
    print("Initializing DatabaseManager...")
    try:
        db = DatabaseManager()
        print("DatabaseManager initialized.")
    except Exception as e:
        print(f"Failed to init DB: {e}")
        return

    print("Testing log_section_analytics...")
    try:
        # Test 1: Normal Log
        db.log_section_analytics("Test_Zone", 1, 1, 0)
        print("SUCCESS: log_section_analytics executed without error.")
    except Exception as e:
        print(f"FAILURE: log_section_analytics raised exception: {e}")

if __name__ == "__main__":
    test_logging()
