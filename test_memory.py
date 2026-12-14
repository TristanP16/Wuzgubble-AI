from memory import save_memory
from memory import get_memory

save_memory(
    "games",
    "favorite_game",
    "Madden 26"
)

save_memory(
    "preferences",
    "favorite_color",
    "blue"
)

save_memory(
    "projects",
    "current_project",
    "Wuzgubble AI"
)

print("Favorite Game:", get_memory("favorite_game"))
print("Favorite Color:", get_memory("favorite_color"))
print("Current Project:", get_memory("current_project"))