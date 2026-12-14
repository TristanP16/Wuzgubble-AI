import customtkinter as ctk
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "backend"
        )
    )
)

from core import process_message

from conversations import (
    get_conversations,
    create_conversation,
    save_message,
    get_messages,
    rename_conversation,
    delete_conversation
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Wuzgubble")
app.geometry("1200x750")

# ===================================
# MAIN LAYOUT
# ===================================

main_frame = ctk.CTkFrame(app)

main_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# ===================================
# SIDEBAR
# ===================================

sidebar = ctk.CTkFrame(
    main_frame,
    width=250
)

sidebar.pack(
    side="left",
    fill="y",
    padx=(0, 10)
)

sidebar.pack_propagate(False)

sidebar_title = ctk.CTkLabel(
    sidebar,
    text="Conversations",
    font=("Arial", 22, "bold")
)

sidebar_title.pack(
    pady=(15, 10)
)

# ===================================
# CONVERSATIONS
# ===================================

current_conversation_id = None
selected_conversation_button = None


def refresh_conversations():

    for widget in conversation_list.winfo_children():

        widget.destroy()

    conversations = get_conversations()

    for conversation_id, title in conversations:

        button = ctk.CTkButton(
            conversation_list,
            text=title,
            fg_color="#333333",
            command=lambda cid=conversation_id:
                load_conversation(cid)
)

        button.pack(
            fill="x",
            pady=4
        )


def new_conversation():

    global current_conversation_id

    current_conversation_id = create_conversation(
        "New Conversation"
    )

    clear_chat()

    greeting = (
        "Wuzgubble Online. Ready when you are, Tristan."
    )

    add_assistant_message(
        greeting
    )

    save_message(
        current_conversation_id,
        "assistant",
        greeting
    )

    refresh_conversations()

# =================================
# CONVERSATION LOADER
# =================================

def clear_chat():

    for widget in chat_frame.winfo_children():

        widget.destroy()

def load_conversation(
    conversation_id
):

    global current_conversation_id

    current_conversation_id = conversation_id

    clear_chat()

    messages = get_messages(
        conversation_id
    )

    for role, content in messages:

        if role == "user":

            add_user_message(
                content
            )

        else:

            add_assistant_message(
                content
            )

def rename_current_conversation():

    global current_conversation_id

    if current_conversation_id is None:

        return

    dialog = ctk.CTkInputDialog(
        text="Enter new title:",
        title="Rename Conversation"
    )

    new_name = dialog.get_input()

    if new_name:

        rename_conversation(
            current_conversation_id,
            new_name
        )

        refresh_conversations()

def delete_current_conversation():

    global current_conversation_id

    if current_conversation_id is None:

        return

    delete_conversation(
        current_conversation_id
    )

new_chat_button = ctk.CTkButton(
    sidebar,
    text="+ New Chat",
    command=new_conversation
)

new_chat_button.pack(
    fill="x",
    padx=10,
    pady=10
)

rename_button = ctk.CTkButton(
    sidebar,
    text="Rename Chat",
    command=rename_current_conversation
)

rename_button.pack(
    fill="x",
    padx=10,
    pady=5
)

delete_button = ctk.CTkButton(
    sidebar,
    text="Delete Chat",
    fg_color="#B91C1C",
    hover_color="#991B1B",
    command=delete_current_conversation
)

delete_button.pack(
    fill="x",
    padx=10,
    pady=5
)

conversation_list = ctk.CTkScrollableFrame(
    sidebar
)

conversation_list.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# ===================================
# CHAT AREA
# ===================================

chat_container = ctk.CTkFrame(
    main_frame
)

chat_container.pack(
    side="right",
    fill="both",
    expand=True
)

title = ctk.CTkLabel(
    chat_container,
    text="🤖 Wuzgubble",
    font=("Arial", 28, "bold")
)

title.pack(
    pady=(10, 5)
)

chat_frame = ctk.CTkScrollableFrame(
    chat_container
)

chat_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

# ===================================
# CHAT BUBBLES
# ===================================

def add_user_message(message):

    bubble = ctk.CTkLabel(
        chat_frame,
        text=f"👤 {message}",
        fg_color="#2563EB",
        text_color="white",
        corner_radius=18,
        wraplength=500,
        justify="left"
    )

    bubble.pack(
        anchor="e",
        padx=15,
        pady=5
    )


def add_assistant_message(message):

    bubble = ctk.CTkLabel(
        chat_frame,
        text=f"🤖 {message}",
        fg_color="#2D3748",
        text_color="white",
        corner_radius=18,
        wraplength=600,
        justify="left"
    )

    bubble.pack(
        anchor="w",
        padx=15,
        pady=5
    )

# ===================================
# SEND MESSAGE
# ===================================

def send_message():

    global current_conversation_id

    message = user_input.get()

    if not message.strip():
        return

    if current_conversation_id is None:

        current_conversation_id = create_conversation(
            "New Conversation"
        )

        refresh_conversations()

    user_input.delete(
        0,
        "end"
    )

    add_user_message(
        message
    )

    save_message(
        current_conversation_id,
        "user",
        message
    )

    thinking_bubble = ctk.CTkLabel(
        chat_frame,
        text="🤖 Thinking...",
        fg_color="#444444",
        text_color="white",
        corner_radius=18
    )

    thinking_bubble.pack(
        anchor="w",
        padx=15,
        pady=5
    )

    app.update()

    reply = process_message(
        message
    )

    thinking_bubble.destroy()

    add_assistant_message(
        reply
    )

    save_message(
        current_conversation_id,
        "assistant",
        reply
    )

    app.update()

# ===================================
# INPUT
# ===================================

input_frame = ctk.CTkFrame(
    chat_container,
    fg_color="transparent"
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

user_input = ctk.CTkEntry(
    input_frame,
    placeholder_text="Send a message to Wuzgubble..."
)

user_input.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)

send_button = ctk.CTkButton(
    input_frame,
    text="Send",
    command=send_message,
    width=100
)

send_button.pack(
    side="right"
)

user_input.bind(
    "<Return>",
    lambda event: send_message()
)

# ===================================
# STARTUP
# ===================================

if not get_conversations():

    new_conversation()

else:

    refresh_conversations()

    first_conversation = get_conversations()

    if first_conversation:

        load_conversation(
            first_conversation[0][0]
        )

app.mainloop()