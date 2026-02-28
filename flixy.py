import os
import sys
from fulfill import *
from database import *

# This ensures we find the static assets (images, music) inside the .exe
def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)

# This ensures that writable data (DB, logs, cache) stay with the .exe on the user's computer
def get_writable_path(relative_path):
    # Get the directory where the .exe is located
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, relative_path)

def create_main_window():
    print("Creating main window...")
    try:
        run_pygame_intro() 

        global main_window

        username = load_session()
        if username:
            print(f"Logging in as {username}")
            main_window = Tk()
            main_window.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")
            main_window.iconbitmap(get_resource_path("Picture1.ico"))
            create_user_dashboard(main_window, username)
            main_window.mainloop()
        else:
            print("No session found, showing login options.")
            main_window = Tk()
            main_window.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")  
            main_window.title("FlixyMagnet")
            main_window.iconbitmap(get_resource_path("Picture1.ico"))

            
            background_image_path = get_resource_path("background_image.jpg")
            background_image = Image.open(background_image_path)
            background_image = background_image.resize((SCREEN_WIDTH, SCREEN_HEIGHT), Image.Resampling.LANCZOS)
            background_photo = ImageTk.PhotoImage(background_image)

            
            canvas = Canvas(main_window, bg="#FFFFFF", height=SCREEN_HEIGHT, width=SCREEN_WIDTH, bd=0, highlightthickness=0, relief="ridge")
            canvas.place(x=0, y=0)

            canvas.create_image(0, 0, image=background_photo, anchor="nw")

            slogan = "Unlock Your Cinematic Universe with FlixyMagnet: Where Movies Meet Magic!"
            text_x = SCREEN_WIDTH / 2
            text_y = SCREEN_HEIGHT / 3

            canvas.create_rectangle(text_x - 600, text_y - 30, text_x + 600, text_y + 30, fill="#333333", stipple="gray50", outline="")

            canvas.create_text(text_x, text_y, text=slogan, fill="#FFC808", font=("Arial", 24, "bold"), anchor="center")
            button_font = tkFont.Font(family="Arial", size=18, weight="bold")
            login_button = Button(main_window, text="Login", font=button_font, command=lambda: create_login_window(main_window), cursor="hand2", bg="#FFC808", fg="#000000", relief="raised")
            signup_button = Button(main_window, text="Sign Up", font=button_font, command=lambda: create_registration_window(main_window), cursor="hand2", bg="#FFC808", fg="#000000", relief="raised")

            login_button.place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2, width=200, height=50)
            signup_button.place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2 + 60, width=200, height=50)

            main_window.mainloop()
    except Exception as e:
        print(f"An error occurred while creating the main window: {e}")


def create_registration_window(main_window):
    clear_window(main_window)
    main_window.geometry("1366x705")
    main_window.title("REGISTER")
    main_window.configure(bg="#FFFFFF")

    new_font = Font(family="Times New Roman", size=22)  
    canvas = Canvas(main_window,bg="#FFFFFF",height=705,width=1366,bd=0,highlightthickness=0,relief="ridge")
    canvas.place(x=0, y=0)
    image_path = relative_to_assets("image_1.png")
    image_image_1 = PhotoImage(file=image_path)
    image_references.append(image_image_1)
    canvas.create_image(683.0, 409.0, image=image_image_1)

    canvas.create_text(560.0,627.0,anchor="nw",text="Have account already ?",fill="#000000",font=("NunitoSans Regular", 18 * -1))

    login_text=canvas.create_text(760.0,627.0,anchor="nw",text="Login",fill="#7F265B",font=("NunitoSans SemiBold", 18 * -1))

    canvas.tag_bind(login_text, "<Button-1>", lambda event: create_login_window(main_window))

    
    canvas.tag_bind(login_text, "<Enter>", on_hover)
    canvas.tag_bind(login_text, "<Leave>", off_hover)

    button_image_1_path = relative_to_assets("button_1.png")
    button_image_1 = PhotoImage(file=button_image_1_path)
    image_references.append(button_image_1)
    button_1 = canvas.create_image(689.0, 567.0, image=button_image_1)
    canvas.tag_bind(button_1, "<Enter>", on_hover)
    canvas.tag_bind(button_1, "<Leave>", off_hover)

    canvas.create_text(12.0,176.0,anchor="nw",text="USERNAME",fill="#000000",font=("Arbutus Regular", 50 * -1))

    canvas.create_text(12.0,380.0,anchor="nw",text="PASSWORD\n\n",fill="#000000",font=("Arbutus Regular", 50 * -1))

    entry_image_1_path = relative_to_assets("entry_1.png")
    entry_image_1 = PhotoImage(file=entry_image_1_path)
    image_references.append(entry_image_1)
    canvas.create_image(869.0, 210.0, image=entry_image_1)

    username_entry = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0,font=new_font)
    username_entry.place(x=595.0,y=162.0,width=548.0,height=94.0)

    entry_image_2_path = relative_to_assets("entry_2.png")
    entry_image_2 = PhotoImage(file=entry_image_2_path)
    image_references.append(entry_image_2)
    canvas.create_image(869.0, 311.0, image=entry_image_2)

    password_entry = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0,font=new_font)
    password_entry.place(x=595.0,y=263.0,width=548.0,height=94.0)

    entry_image_3_path = relative_to_assets("entry_3.png")
    entry_image_3 = PhotoImage(file=entry_image_3_path)
    image_references.append(entry_image_3)
    canvas.create_image(869.0, 414.0, image=entry_image_3)

    confirm_password_entry = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0,font=new_font)
    confirm_password_entry.place(x=595.0,y=366.0,width=548.0,height=94.0)
    eye_image_path = relative_to_assets("image_2.png")
    eye_image = PhotoImage(file=eye_image_path)
    image_references.append(eye_image)
    eye_icon = canvas.create_image(1200.0, 310.0, image=eye_image)
    def toggle_password(event):
        if password_entry.cget('show') == '*':
            password_entry.config(show='')  
        else:
            password_entry.config(show='*')  

    canvas.tag_bind(eye_icon, "<Button-1>", toggle_password)


    canvas.tag_bind(eye_icon, "<Enter>", on_hover)
    canvas.tag_bind(eye_icon, "<Leave>", off_hover)

    def register():
        username = username_entry.get()
        password = password_entry.get()
        confirm_password = confirm_password_entry.get()
        if not username or not password or not confirm_password:
            messagebox.showerror("Registration", "Please fill in all fields!")
            return
        if password != confirm_password:
            messagebox.showerror("Registration", "Passwords do not match!")
            return
        if add_user(username, password):
            messagebox.showinfo("Registration", "User registered successfully!")
            clear_window(main_window)
            create_login_window(main_window)
        else:
            messagebox.showerror("Registration", "Username already exists!")

    canvas.tag_bind(button_1, "<Button-1>", lambda event: register())
    canvas.create_text(12.0,277.0,anchor="nw",text="PASSWORD\n\n",fill="#000000",font=("Arbutus Regular", 50 * -1))
    canvas.create_rectangle(0.0,0.0,1366.0,114.0,fill="#FFC808",outline="")
    canvas.create_text(550.0,29.0,anchor="nw",text="FLIXY MAGNET",fill="#000000",font=("Londrina Shadow", 50 * -1))

    username_entry.insert(0, "Enter username")
    username_entry.focus_set()
    username_entry.bind("<FocusIn>", lambda event: handle_focus(event, "Enter username"))
    username_entry.bind("<FocusOut>", lambda event: handle_focus(event, "Enter username"))

    password_entry.insert(0, "Enter password")
    password_entry.bind("<FocusIn>", lambda event: handle_focus(event, "Enter password", password_field=True))
    password_entry.bind("<FocusOut>", lambda event: handle_focus(event, "Enter password", password_field=True))

    confirm_password_entry.insert(0, "Confirm password")
    confirm_password_entry.bind("<FocusIn>", lambda event: handle_focus(event, "Confirm password", password_field=True))
    confirm_password_entry.bind("<FocusOut>", lambda event: handle_focus(event, "Confirm password", password_field=True))

    username_entry.bind("<Return>", lambda event: on_enter(event, password_entry))
    username_entry.bind("<Down>", lambda event: on_arrow_down(event, password_entry))
    password_entry.bind("<Down>", lambda event: on_arrow_down(event, confirm_password_entry))
    password_entry.bind("<Return>", lambda event: on_enter(event, confirm_password_entry))
    password_entry.bind("<Up>", lambda event: on_arrow_up(event, username_entry))
    confirm_password_entry.bind("<Up>", lambda event: on_arrow_up(event, password_entry))
    confirm_password_entry.bind("<Return>", lambda event: register())


def create_login_window(main_window):
    clear_window(main_window)
    main_window.geometry("1366x705")
    main_window.title("LOGIN")
    main_window.configure(bg="#FFFFFF")

    new_font = Font(family="Times New Roman", size=22)  

    canvas = Canvas(main_window,bg="#FFFFFF",height=705,width=1366,bd=0,highlightthickness=0,relief="ridge")

    canvas.place(x=0, y=0)
    image_path = relative_to_assets("image_1.png")
    image_image_1 = PhotoImage(file=image_path)
    image_references.append(image_image_1) 
    canvas.create_image(683.0, 409.0, image=image_image_1)

    canvas.create_text(530.0,634.0,anchor="nw",text="Not Registered Yet?",fill="#000000",font=("NunitoSans Regular", 18 * -1))

    create_account_text = canvas.create_text(700.0,634.0,anchor="nw",text="Create an account",fill="#7F265B",font=("NunitoSans SemiBold", 18 * -1))

    canvas.tag_bind(create_account_text, "<Button-1>", lambda event: create_registration_window(main_window))



    canvas.tag_bind(create_account_text, "<Enter>", on_hover)
    canvas.tag_bind(create_account_text, "<Leave>", off_hover)

    canvas.create_text(520.0,150.0,anchor="nw",text="USERNAME\n",fill="#000000",font=("Arbutus Regular", 50 * -1))

    canvas.create_text(520.0,307.0,anchor="nw",text="PASSWORD\n\n",fill="#000000",font=("Arbutus Regular", 50 * -1))

    entry_image_1_path = relative_to_assets("entry_1.png")
    entry_image_1 = PhotoImage(file=entry_image_1_path)
    image_references.append(entry_image_1)
    canvas.create_image(683.0, 264.0, image=entry_image_1)

    username_entry = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0,font=new_font)
    username_entry.place(x=409.0,y=217.0,width=548.0,height=92.0)

    entry_image_2_path = relative_to_assets("entry_2.png")
    entry_image_2 = PhotoImage(file=entry_image_2_path)
    image_references.append(entry_image_2)
    canvas.create_image(683.0, 417.0, image=entry_image_2)
    password_entry = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0,font=new_font)
    password_entry.place(x=409.0,y=370.0,width=548.0,height=92.0)

    eye_image_path = relative_to_assets("image_2.png")
    eye_image = PhotoImage(file=eye_image_path)
    image_references.append(eye_image)
    eye_icon = canvas.create_image(1016.0, 418.0, image=eye_image)

    def toggle_password(event):
        if password_entry.cget('show') == '*':
            password_entry.config(show='')  
        else:
            password_entry.config(show='*') 

    canvas.tag_bind(eye_icon, "<Button-1>", toggle_password)

    canvas.tag_bind(eye_icon, "<Enter>", on_hover)
    canvas.tag_bind(eye_icon, "<Leave>", off_hover)

    def login():
        username = username_entry.get()
        password = password_entry.get()
        if authenticate_user(username, password):
            save_session(username)  #
            clear_window(main_window)
            create_user_dashboard(main_window, username)
        else:
            messagebox.showerror("Login", "Invalid credentials!")

    button_image_1_path = relative_to_assets("button_1.png")
    button_image_1 = PhotoImage(file=button_image_1_path)
    image_references.append(button_image_1)
    button_1 = canvas.create_image(689.0, 567.0,image=button_image_1)
    canvas.tag_bind(button_1, "<Button-1>", lambda event: login())
    canvas.tag_bind(button_1, "<Enter>", on_hover)
    canvas.tag_bind(button_1, "<Leave>", off_hover)

    canvas.create_rectangle(0.0,0.0,1366.0,113.0,fill="#FFC808",outline="")

    canvas.create_text(550.0,27.0,anchor="nw",text="FLIXY MAGNET",fill="#000000",font=("Londrina Shadow", 50 * -1))

    username_entry.insert(0, "Enter username")
    username_entry.focus_set()
    username_entry.bind("<FocusIn>", lambda event: handle_focus(event, "Enter username"))
    username_entry.bind("<FocusOut>", lambda event: handle_focus(event, "Enter username"))

    password_entry.insert(0, "********")
    password_entry.bind("<FocusIn>", lambda event: handle_focus(event, "********", password_field=True))
    password_entry.bind("<FocusOut>", lambda event: handle_focus(event, "********", password_field=True))

    username_entry.bind("<Return>", lambda event: on_enter(event, password_entry))
    username_entry.bind("<Down>", lambda event: on_arrow_down(event, password_entry))
    password_entry.bind("<Up>", lambda event: on_arrow_up(event, username_entry))
    password_entry.bind("<Return>", lambda event: login())


def create_user_dashboard(main_window, username):
    print(f"Creating dashboard for {username}")
    clear_window(main_window)
    main_window.title("FlixyMagnet - Dashboard")
    background_image_path = get_resource_path("background_image.jpg")
    background_image = Image.open(background_image_path)
    background_image = background_image.resize((SCREEN_WIDTH, SCREEN_HEIGHT), Image.Resampling.LANCZOS)
    background_photo = ImageTk.PhotoImage(background_image)
    canvas = Canvas(main_window, bg="#FFFFFF", height=SCREEN_HEIGHT, width=SCREEN_WIDTH, bd=0, highlightthickness=0, relief="ridge")
    canvas.place(x=0, y=0)
    canvas.create_image(0, 0, image=background_photo, anchor='nw') 
    canvas.image = background_photo
    main_window.update()
    welcome_text = f"Welcome, {username}!"
    welcome_text_x = SCREEN_WIDTH / 2
    welcome_text_y = SCREEN_HEIGHT / 2 - 325
    canvas.create_rectangle(welcome_text_x - 100, welcome_text_y - 25, welcome_text_x + 100, welcome_text_y + 25, fill="#333333", stipple="gray50", outline="")
    canvas.create_text(welcome_text_x, welcome_text_y, text=welcome_text, fill="#FFC808", font=("Arial", 18, "bold"), anchor="center")    
    button_font = tkFont.Font(family="Arial", size=18, weight="bold")
    Button(main_window, text="Search Movies",font=button_font ,command=lambda: create_search_window(main_window, username),cursor="hand2",bg="#FFC808", fg="#000000", relief="raised").place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2-300, width=200, height=50)
    Button(main_window, text="Watchlist",font=button_font ,command=lambda: create_watchlist_window(main_window, username),cursor="hand2",bg="#FFC808", fg="#000000", relief="raised").place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2 -200, width=200, height=50)
    Button(main_window, text="Watched Movies", font=button_font,command=lambda: create_watched_movies_window(main_window, username),cursor="hand2",bg="#FFC808", fg="#000000", relief="raised").place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2-100, width=200, height=50)
    Button(main_window, text="Logout",font=button_font ,command=logout, cursor="hand2",bg="#FFC808", fg="#000000", relief="raised").place(x=SCREEN_WIDTH / 2 - 100, y=SCREEN_HEIGHT / 2, width=200, height=50)


def create_watchlist_window(main_window, username):
    clear_window(main_window)
    main_window.title("Watchlist")
    watchlist_movie_ids = get_watchlist(username) 
    display_movies_in_grid(main_window, watchlist_movie_ids, username, show_details, "watchlist", is_id_list=True)


def create_watched_movies_window(main_window, username):
    clear_window(main_window)
    main_window.title("Watched Movies")
    watched_movie_ids = get_watched_movies(username)
    display_movies_in_grid(main_window, watched_movie_ids, username, show_details, "watched_movies", is_id_list=True)


def create_search_window(main_window, username):
    clear_window(main_window)
    main_window.title("Search Movies")
    Label(main_window, text="Movie Title").pack(pady=5)
    search_frame = Frame(main_window)
    search_frame.pack(side="top", fill="x", pady=10)
    search_entry = Entry(search_frame)
    search_entry.pack(side="left", fill="x", expand=True, padx=5)
    search_entry.focus_set()

    def search():
        movie_title = search_entry.get()
        search_and_display(movie_title, main_window, username)

    search_entry.bind("<Return>", lambda event: search())
    Button(main_window, text="Search", command=search, cursor="hand2").pack(pady=10)
    Button(main_window, text="Back", command=lambda: create_user_dashboard(main_window, username),cursor="hand2").pack(pady=10)

    def display_recommendations():
        movies = fetch_random_movies()
        display_movies_in_grid(main_window, movies, username, show_details, "recommendations", is_id_list=False)
    display_recommendations()


def fetch_random_movies():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM movies')
    movie_ids = cursor.fetchall()
    conn.close()

    if not movie_ids:
        return []

    movie_ids = [id_[0] for id_ in movie_ids]

    random_movie_ids = random.sample(movie_ids, min(len(movie_ids), 5))

    random_movies = [get_movie_details(movie_id) for movie_id in random_movie_ids]
    return random_movies

def search_and_display(movie_title, main_window, username):
    global last_search_query
    last_search_query = movie_title  


    def init_ui():
        clear_window(main_window)
        main_window.title("Search Results")
        search_frame = Frame(main_window)
        search_frame.pack(side="top", fill="x", pady=10)
        search_entry = Entry(search_frame)
        search_entry.pack(side="left", fill="x", expand=True, padx=5)
        search_button = Button(search_frame, text="Search",command=lambda: search_and_display(search_entry.get(), main_window, username),cursor="hand2")
        search_button.pack(side="right", padx=5)
        search_entry.bind("<Return>", lambda event: search_and_display(search_entry.get(), main_window, username))
        return search_entry

    search_entry = init_ui()
    search_entry.focus_set()


    loading_label = Label(main_window, text="Loading...", fg="red")
    loading_label.pack()


    def perform_search():
        movies = fetch_movie_data(movie_title)
        main_window.after(0, update_ui, movies)


    def update_ui(movies):
        loading_label.pack_forget()
        search_entry = init_ui()  
        search_entry.delete(0, END)  
        search_entry.focus_set()
        display_movies_in_grid(main_window, movies, username, show_details, "search_results", is_id_list=False)

    search_thread = threading.Thread(target=perform_search)
    search_thread.start()


def show_details(movie_id):
    file_path = os.path.join(get_writable_path("movie_details"), f"movie_details_{movie_id}.json")
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            movie_details = json.load(file)
            details_window = Toplevel()
            details_window.title("Movie Details")
            poster_path = os.path.join(get_writable_path("movie_posters"), f"{movie_id}_poster.jpg")
            if os.path.exists(poster_path):
                img = Image.open(poster_path)
                img = img.resize((400, 650), Image.Resampling.LANCZOS)  
                img = ImageEnhance.Brightness(img).enhance(0.3)
                background_image = ImageTk.PhotoImage(img, master=details_window)
            else:
                background_image = None
            canvas = Canvas(details_window, width=400, height=650)
            canvas.pack(fill="both", expand=True)
            if background_image:
                canvas.create_image(0, 0, anchor="nw", image=background_image)
            title = movie_details.get('Title', 'Title not available')
            canvas.create_text(200, 20, text=f"{title}", fill="white", font=("Arial", 15, "bold"))
            plot = movie_details.get('Plot', 'Plot not available')
            canvas.create_text(200, 100, text=f"STORY:\n{plot}", fill="white", font=("Arial", 12, "italic", "bold"),width=350)
            y_position = 200
            for key, value in movie_details.items():
                if key == 'Ratings':
                    if value != 'N/A':  
                        for rating in value:
                            source = rating['Source']
                            rating_value = rating['Value']
                            canvas.create_text(200, y_position, text=f"Rating: {source}: {rating_value}", fill="white")
                            y_position += 20
                elif value != 'N/A' and key not in ['Title', 'Poster', 'Response', 'Plot']:
                    canvas.create_text(200, y_position, text=f"{key}: {value}", fill="white")
                    y_position += 20

    details_window.mainloop()


def add_to_watchlist_and_display(username, movie_id):
    watched_movies = get_watched_movies(username)
    if movie_id in watched_movies:
        messagebox.showerror("Watchlist", "Movie already watched!")
        return
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM watchlist WHERE username = ? AND movie_id = ?', (username, movie_id))
    if cursor.fetchone():
        conn.close()
        messagebox.showerror("Watchlist", "Movie already in watchlist!")
        return

    cursor.execute('INSERT INTO watchlist (username, movie_id) VALUES (?, ?)', (username, movie_id))
    conn.commit()
    conn.close()
    messagebox.showinfo("Watchlist", "Movie added to watchlist!")


def mark_as_watched(username, movie_id, current_page):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM watched WHERE username = ? AND movie_id = ?', (username, movie_id))
    if cursor.fetchone():
        conn.close()
        messagebox.showerror("watched", "Movie already marked as watched!")
        return False
    cursor.execute('INSERT INTO watched (username, movie_id) VALUES (?, ?)', (username, movie_id))
    conn.commit()
    cursor.execute('DELETE FROM watchlist WHERE username = ? AND movie_id = ?', (username, movie_id))
    conn.commit()
    conn.close()
    messagebox.showinfo("watched", "Movie marked as watched!")
    if current_page == "watchlist":
        loading_label = Label(main_window, text="Loading...", fg="red")
        loading_label.pack(pady=5)
        main_window.update()  
        create_watchlist_window(main_window, username)
        loading_label.pack_forget()
    return True  

def display_movies_in_grid(main_window, movies_info, username, show_details, window_name, is_id_list=False):
    scrollable_frame = create_scrollable_frame(main_window)
    row = 0
    col = 0
    for movie_info in movies_info:
        movie = get_movie_details(movie_info) if is_id_list else movie_info
        frame = Frame(scrollable_frame, borderwidth=2, relief="raised", bd=1)
        frame.grid(row=row, column=col, padx=120, pady=10)
        Label(frame, text=movie['Title'], cursor="xterm").pack(pady=5)
        if movie['Poster'] != 'N/A':
            response = requests.get(movie['Poster'])
            if response.status_code == 200:
                img_data = response.content
                img = Image.open(io.BytesIO(img_data))
                img = img.resize((100, 150), Image.Resampling.LANCZOS)
                img = ImageTk.PhotoImage(img, master=main_window)
                panel = Label(frame, image=img, cursor="hand2")
                panel.image = img
                panel.bind("<Button-1>", lambda event, id_=movie['imdbID']: show_details(id_))
                panel.pack(pady=5)
        col += 1
        if col > 3:
            col = 0
            row += 1
        Label(frame, text=f"Year: {movie['Year']}", cursor="xterm").pack(pady=5)
        if window_name == "watchlist":
            Button(frame, text="Remove from Watchlist",command=lambda m=movie['imdbID']: remove_from_watchlist(username, m, window_name),cursor="hand2").pack(pady=5)
            Button(frame, text="Mark as Watched",command=lambda m=movie: mark_as_watched(username, m['imdbID'], window_name), cursor="hand2").pack(pady=5)
        elif window_name == "watched_movies":
            Button(frame, text="Remove from Watched",command=lambda m=movie['imdbID']: remove_from_watched(username, m, window_name),cursor="hand2").pack(pady=5)
        else:
            watched_movies = get_watched_movies(username)
            watchlist_movies = get_watchlist(username)
            if movie['imdbID'] in watched_movies:
                Button(frame, text="Remove from Watched",command=lambda m=movie['imdbID']: remove_from_watched(username, m, window_name),cursor="hand2").pack(pady=5)
            elif movie['imdbID'] in watchlist_movies:
                Button(frame, text="Remove from Watchlist",command=lambda m=movie['imdbID']: remove_from_watchlist(username, m, window_name),cursor="hand2").pack(pady=5)
                Button(frame, text="Mark as Watched",command=lambda m=movie: mark_as_watched(username, m['imdbID'], window_name),cursor="hand2").pack(pady=5)
            else:
                Button(frame, text="Add to Watchlist",command=lambda m=movie: add_to_watchlist_and_display(username, m['imdbID']),cursor="hand2").pack(pady=5)
                Button(frame, text="Mark as Watched",command=lambda m=movie: mark_as_watched(username, m['imdbID'], window_name),cursor="hand2").pack(pady=5)

    Button(main_window, text="Back", cursor="hand2",command=lambda: create_user_dashboard(main_window, username)).pack(side="bottom", pady=10)


def remove_from_watchlist(username, movie_id, current_page):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM watchlist WHERE username = ? AND movie_id = ?', (username, movie_id))
    conn.commit()
    conn.close()

    loading_label = Label(main_window, text="Loading...", fg="red")
    loading_label.pack()
    main_window.update() 
    if current_page == "watchlist":
        create_watchlist_window(main_window, username)
    elif current_page == "search_results":
        refresh_search_results(main_window, username)  
    
    loading_label.pack_forget()
    messagebox.showinfo("Watchlist", "Movie removed from watchlist!")
    return True


def remove_from_watched(username, movie_id, current_page):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM watched WHERE username = ? AND movie_id = ?', (username, movie_id))
    conn.commit()
    conn.close()

    loading_label = Label(main_window, text="Loading...", fg="red")
    loading_label.pack()
    main_window.update()  

    if current_page == "watched_movies":
        create_watched_movies_window(main_window, username)
    elif current_page == "search_results":
        refresh_search_results(main_window, username)  

    loading_label.pack_forget()
    messagebox.showinfo("Watched", "Movie removed from watched list!")
    return True


def refresh_search_results(main_window, username):
    if last_search_query is not None:
        search_and_display(last_search_query, main_window, username)
    else:
        messagebox.showinfo("Search", "No recent search to refresh.")


def create_scrollable_frame(container):
    canvas = Canvas(container)
    scrollbar_y = Scrollbar(container, orient="vertical", command=canvas.yview,bg="red")
    scrollbar_x = Scrollbar(container, orient="horizontal", command=canvas.xview)
    canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
    scrollbar_y.pack(side="right", fill="y")
    scrollbar_x.pack(side="bottom", fill="x")
    canvas.pack(side="left", fill="both", expand=True)
    frame = Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor="nw")
    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    def _on_mousewheel(event):
        if event.state & 0x0001:  
            canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")
        else:
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    container.bind_all("<MouseWheel>", _on_mousewheel)

    return frame


def fetch_movie_data(movie_title):
    api_key = "b1795789"
    url = f"https://www.omdbapi.com/?apikey={api_key}&s={movie_title}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        movies = [movie for movie in data.get('Search', []) if
                  movie['Type'] in ['movie', 'series'] and movie['Poster'] != 'N/A']
        for movie in movies:
            movie_id = movie['imdbID']
            if movie_id not in cached_movie_details:
                get_movie_details(movie_id)
                cached_movie_details[movie_id] = movie 
        return movies
    else:
        print("Error:", response.status_code)
        print(response.text)
        return []


def save_session(username):
    with open(get_writable_path("session.txt"), "w") as file:
        file.write(username)


def load_session():
    print("Loading session...")
    try:
        with open(get_writable_path("session.txt"), "r") as file:
            username = file.read().strip()
        if username:
            print(f"Session found for username: {username}")
            return username
    except FileNotFoundError:
        print("No session file found.")
    except Exception as e:
        print(f"An error occurred while loading the session: {e}")
    return None

# ... (other code)

def get_movie_details(movie_id):
    if movie_id in cached_movie_details:
        return cached_movie_details[movie_id]

    api_key = "b1795789"
    url = f"https://www.omdbapi.com/?apikey={api_key}&i={movie_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        cached_movie_details[movie_id] = data 
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM movies WHERE id = ?', (movie_id,))
        if cursor.fetchone():
            print(f"Movie details for ID {movie_id} already exist in the database.")
        else:
            try:
                cursor.execute('INSERT INTO movies (id, details) VALUES (?, ?)', (movie_id, json.dumps(data)))
                conn.commit()
            except sqlite3.DatabaseError as e:
                print(f"Error inserting movie: {e}")

        conn.close()

        folder_path = get_writable_path("movie_details")
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        file_path = os.path.join(folder_path, f"movie_details_{movie_id}.json")
        with open(file_path, "w") as file:
            json.dump(data, file)
        poster_url = data.get('Poster')
        if poster_url and poster_url != 'N/A':
            poster_response = requests.get(poster_url)
            if poster_response.status_code == 200:
                posters_folder = get_writable_path("movie_posters")
                if not os.path.exists(posters_folder):
                    os.makedirs(posters_folder)
                poster_file_path = os.path.join(posters_folder, f"{movie_id}_poster.jpg")
                with open(poster_file_path, "wb") as poster_file:
                    poster_file.write(poster_response.content)
        return data
    else:
        print("Error:", response.status_code)
        print(response.text)
        return {}


def logout():
    if messagebox.askquestion("Logout", "Are you sure you want to logout?") == 'yes':
        try:
            os.remove(get_writable_path("session.txt")) 
        except FileNotFoundError:
            pass
        main_window.destroy()
        create_main_window()


def clear_window(window):
    for widget in window.winfo_children():
        widget.destroy()
    window.update()


create_tables()
create_main_window()