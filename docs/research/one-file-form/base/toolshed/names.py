"""How a tool's name is shown."""


# @spec NAME-001
def display_name(typed: str) -> str:
    return " ".join(typed.split()).title()
