from api_handler import get_ai_response
import customtkinter as ctk
import threading

# ---------------- НАСТРОЙКА ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("ДИК ПИК")
root.geometry("900x700")
root.minsize(700, 500)

# Цвета
DARK_BG = "#202123"
HEADER_BG = "#2b2d31"
BOT_COLOR = "#444654"
USER_COLOR = "#2563EB"

root.configure(fg_color=DARK_BG)

# ---------------- ТЕМА ----------------

current_theme = "dark"

def switch_theme():
    global current_theme

    if current_theme == "dark":
        current_theme = "light"
        ctk.set_appearance_mode("light")
        theme_btn.configure(text="🌙")
    else:
        current_theme = "dark"
        ctk.set_appearance_mode("dark")
        theme_btn.configure(text="☀️")

# ---------------- HEADER ----------------

header = ctk.CTkFrame(
    root,
    fg_color=HEADER_BG,
    corner_radius=0,
    height=60
)

header.pack(fill="x")

title = ctk.CTkLabel(
    header,
    text="🤖 ДИК ПИК",
    font=("Segoe UI", 22, "bold")
)

title.pack(side="left", padx=20, pady=15)

theme_btn = ctk.CTkButton(
    header,
    text="☀️",
    width=45,
    height=40,
    corner_radius=20,
    command=switch_theme
)

theme_btn.pack(side="right", padx=20)

# ---------------- ОБЛАСТЬ ЧАТА ----------------

chat_frame = ctk.CTkScrollableFrame(
    root,
    fg_color="transparent",
    corner_radius=0
)

chat_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=15
)

# ---------------- СООБЩЕНИЯ ----------------

def add_message(text, sender):

    if sender == "user":
        bubble_color = USER_COLOR
        anchor = "e"
    else:
        bubble_color = BOT_COLOR
        anchor = "w"

    bubble = ctk.CTkFrame(
        chat_frame,
        fg_color=bubble_color,
        corner_radius=18
    )

    bubble.pack(
        anchor=anchor,
        padx=10,
        pady=8
    )

    label = ctk.CTkLabel(
        bubble,
        text=text,
        text_color="white",
        justify="left",
        wraplength=550,
        font=("Segoe UI", 15)
    )

    label.pack(
        padx=15,
        pady=12
    )

    # Автопрокрутка вниз
    root.after(
        50,
        lambda: chat_frame._parent_canvas.yview_moveto(1.0)
    )

# ---------------- ПРИВЕТСТВИЕ ----------------

add_message(
    "👋 Привет!\n\nЯ ДИК ПИК\nЧем могу помочь?",
    "bot"
)

# ---------------- НИЖНЯЯ ПАНЕЛЬ ----------------

bottom = ctk.CTkFrame(
    root,
    fg_color=HEADER_BG,
    corner_radius=0,
    height=70
)

bottom.pack(fill="x")

entry = ctk.CTkEntry(
    bottom,
    placeholder_text="Введите сообщение...",
    font=("Segoe UI", 15),
    height=45,
    corner_radius=22
)

entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(15, 10),
    pady=12
)

send_button = ctk.CTkButton(
    bottom,
    text="➤",
    width=55,
    height=45,
    corner_radius=22,
    font=("Segoe UI", 18, "bold")
)

send_button.pack(
    side="right",
    padx=(0, 15),
    pady=12
)
# ---------------- ОТПРАВКА СООБЩЕНИЙ ----------------

typing_bubble = None

def ai_request(user_text):
    global typing_bubble

    bot_response = get_ai_response(user_text)

    def finish():

        global typing_bubble

        if typing_bubble is not None:
            typing_bubble.destroy()
            typing_bubble = None

        add_message(bot_response, "bot")

        entry.configure(state="normal")
        send_button.configure(state="normal")

    root.after(0, finish)

def send_message():

    global typing_bubble

    user_text = entry.get().strip()

    if not user_text:
        return

    add_message(user_text, "user")

    entry.delete(0, "end")

    entry.configure(state="disabled")
    send_button.configure(state="disabled")

    typing_bubble = ctk.CTkFrame(
        chat_frame,
        fg_color=BOT_COLOR,
        corner_radius=18
    )

    typing_bubble.pack(
        anchor="w",
        padx=10,
        pady=8
    )

    typing_label = ctk.CTkLabel(
        typing_bubble,
        text="🤖 Печатает...",
        font=("Segoe UI", 15),
        text_color="white"
    )

    typing_label.pack(
        padx=15,
        pady=12
    )

    root.after(
        50,
        lambda: chat_frame._parent_canvas.yview_moveto(1.0)
    )

    threading.Thread(
        target=ai_request,
        args=(user_text,),
        daemon=True
    ).start()

send_button.configure(command=send_message)

entry.bind("<Return>", lambda event: send_message())

root.mainloop()