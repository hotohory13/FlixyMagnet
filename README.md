# FlixyMagnet 🎬

FlixyMagnet is a comprehensive desktop application designed for movie enthusiasts. It allows users to search for movies, manage personal watchlists, and keep track of movies they've already seen. With a sleek Tkinter-based interface and a cinematic Pygame intro, FlixyMagnet brings the magic of the big screen to your desktop.

## ✨ Features

-   **Cinematic Intro:** A smooth, animated introduction powered by Pygame.
-   **User Authentication:** Secure local login and registration system using SQLite.
-   **Movie Search:** Real-time movie searching using the OMDb API.
-   **Watchlist Management:** Add movies to your "To-Watch" list with a single click.
-   **Watched History:** Mark movies as watched to keep a history of your cinematic journey.
-   **Detailed Movie Info:** View plots, ratings (IMDb, Rotten Tomatoes, etc.), and posters for every movie.
-   **Local Caching:** Automatically saves movie details and posters locally to reduce API calls and improve performance.
-   **Standalone Executable:** Fully portable `.exe` build available, no Python installation required for end-users.

## 🚀 Running the App

### Option 1: Standalone Executable (Recommended for Users)
You can run FlixyMagnet without installing Python by using the standalone `.exe`
1. Double-click `flixy.exe`.
2. The app will automatically generate the required database (`flixy.db`) and cache folders in the same directory as the executable.

### Option 2: Running from Source (For Developers)

**Prerequisites:**
Ensure you have Python 3.x installed.

1.  **Clone or Download** the repository to your local machine.
2.  **Install Dependencies:**
    Navigate to the project directory and run:
    ```bash
    pip install -r requirements.txt
    ```
    *(Alternatively: `pip install requests pygame Pillow`)*
3.  **Run the application:**
    ```bash
    python flixy.py
    ```

## 🛠️ Building the Executable

If you modify the code and want to generate a new standalone `.exe` file, you can use PyInstaller.
1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Run the build command from the project root:
   ```bash
   pyinstaller --noconfirm --onefile --windowed --icon "Picture1.ico" --add-data "background_image.jpg;." --add-data "background_music.mp3;." --add-data "logo.png;." --add-data "Picture1.ico;." --add-data "fig;fig" "flixy.py"
   ```
3. The new executable will be available in the `dist` folder.

## 📖 Usage

1.  **Intro:** Enjoy the animated logo and music.
2.  **Login/Register:** Create a new account or log in if you already have one.
3.  **Dashboard:**
    -   **Search Movies:** Enter a title to find movies.
    -   **Watchlist:** View and manage movies you want to watch.
    -   **Watched Movies:** Revisit the list of movies you've already seen.
4.  **Interacting:** Click on a movie poster to see the full plot and detailed ratings.

## 📂 Project Structure

-   `flixy.exe`: The bundled standalone executable.
-   `flixy.py`: The main entry point containing the GUI logic and dashboard features.
-   `fulfill.py`: Handles asset paths, session management, and the Pygame intro sequence.
-   `database.py`: Manages the SQLite database (`flixy.db`) for users and movie lists.
-   `fig/`: Contains UI assets like buttons, icons, and entry field backgrounds.
-   `movie_details/`: A local cache for movie metadata in JSON format.
-   `movie_posters/`: A local cache for downloaded movie poster images.
-   `Picture1.ico`: The application icon.
-   `logo.png` & `background_image.jpg`: Visual assets for the intro and dashboard.
-   `background_music.mp3`: The audio track for the intro.


## 🔑 API Key

The application currently uses a built-in OMDb API key. For heavy usage, it is recommended to get your own free key from [OMDb API](http://www.omdbapi.com/apikey.aspx) and update it in the `fetch_movie_data` and `get_movie_details` functions in `flixy.py`.

## 🔒 Security Note

This application stores passwords in plain text within a local SQLite database for demonstration/simplicity. For a production environment, it is highly recommended to implement password hashing (e.g., using `bcrypt`).

---
*Unlock Your Cinematic Universe with FlixyMagnet: Where Movies Meet Magic!*
