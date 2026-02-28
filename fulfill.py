import requests, threading, io, os, json, sys, pygame, random
from tkinter import *  
from tkinter import messagebox
from PIL import Image, ImageTk, ImageEnhance
from pathlib import Path
from tkinter.font import Font
from tkinter import Tk
from tkinter import font as tkFont

# Resource path helper for PyInstaller bundled assets
def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)

# Writable path helper for data that must persist next to the .exe
def get_writable_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, relative_path)

def relative_to_assets(path: str) -> str:
    # fig is the subfolder for UI elements
    full_path = os.path.join(get_resource_path("fig"), path)
    return full_path

global image_references
image_references = []
cached_movie_details = {}
last_search_query = None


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


def on_enter(event, next_widget):
    next_widget.focus_set()


def on_arrow_up(event, prev_widget):
    prev_widget.focus_set()


def on_arrow_down(event, next_widget):
    next_widget.focus_set()


def handle_focus(event, default_text, password_field=False):
    if event.type == '9':
        if event.widget.get() == default_text:
            event.widget.delete(0, END)
            if password_field:
                event.widget.config(show='*')
    elif event.type == '10':
        if not event.widget.get():
            event.widget.insert(0, default_text)
            if password_field:
                event.widget.config(show='')



SCREEN_WIDTH, SCREEN_HEIGHT = 1366, 705
LOGO_VELOCITY = 2.54
def load_image(image_path):
    try:
        return pygame.image.load(image_path)
    except pygame.error:
        print("Failed to load image:", image_path)
        raise SystemExit

def run_pygame_intro():
    global SCREEN_WIDTH, SCREEN_HEIGHT 

    
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("FLIXY MAGNET")

    background_image = load_image(get_resource_path("background_image.jpg"))
    logo_image = load_image(get_resource_path("logo.png"))
    pygame.mixer.music.load(get_resource_path("background_music.mp3"))
    pygame.mixer.music.play()

    logo_x, logo_y = SCREEN_WIDTH // 2 - logo_image.get_width() // 2, SCREEN_HEIGHT
    logo_velocity = LOGO_VELOCITY

    pygame.time.set_timer(pygame.USEREVENT, 5000)  

    running = True
    clock = pygame.time.Clock()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                SCREEN_WIDTH, SCREEN_HEIGHT = event.w, event.h
                screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
                logo_x = SCREEN_WIDTH // 2 - logo_image.get_width() // 2  
            elif event.type == pygame.USEREVENT:  
                logo_velocity = 0 
                logo_image = None  
                running = transition_to_main_window(screen)  
        if logo_image:  
            logo_y -= logo_velocity 
        if logo_image and logo_y <= SCREEN_HEIGHT // 2 - logo_image.get_height() // 2:
            logo_velocity = 0 
        screen.blit(background_image, (0, 0))
        if logo_image: 
            screen.blit(logo_image, (logo_x, logo_y))
        pygame.display.flip()
        clock.tick(60) 
    pygame.quit()

def transition_to_main_window(screen):
    global SCREEN_WIDTH, SCREEN_HEIGHT
    fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    fade_surface.fill((10, 10, 10))
    for alpha in range(0, 300):
        fade_surface.set_alpha(alpha)
        screen.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(1)
    return False


def on_hover(event):
    event.widget.config(cursor="hand2")

def off_hover(event):
    event.widget.config(cursor="")
