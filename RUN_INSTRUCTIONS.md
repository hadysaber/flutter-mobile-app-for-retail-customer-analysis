# How to Run the Retail Analytics System

## Option 1: The Easy Way (Recommended)
Just double-click the **`start_app.bat`** file in this folder.
-   It will automatically launch the **Python Backend** in a new window.
-   Then it will launch the **Flutter App**.

## Option 2: The Manual Way
If you prefer to use the terminal yourself:

1.  **Open a Terminal** (Command Prompt or PowerShell) in this folder.
2.  **Run the Backend:**
    ```bash
    python backend/main.py
    ```
    *Keep this terminal open! It needs to run in the background.*

3.  **Open a Second Terminal.**
4.  **Run the Flutter App:**
    ```bash
    flutter run -d windows
    ```

## Troubleshooting

### "Address already in use" Error
If you see an error like `[Errno 10048] error while attempting to bind on address...`, it means the backend is **already running**.
-   **Solution:** Check your open windows and close any existing Python windows, or just use the one that is already open.

### "Analysis of sections failed to load"
-   Ensure the backend is running (`python backend/main.py`).
-   Ensure you have internet access to connect to the database.
