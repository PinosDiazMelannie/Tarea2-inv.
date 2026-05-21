"""
Utils Module - Reusable functions for menu handling with SQUARE BOXES
Author: Melanie Pinos
UNEMI - 22 años
"""

import os
import shutil

# Colores ANSI para terminal
class Colors:
    """Color codes for terminal output."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BLACK = "\033[90m"
    BG_BLUE = "\033[44m"
    BG_GREEN = "\033[42m"
    BG_CYAN = "\033[46m"
    BG_MAGENTA = "\033[45m"

def get_terminal_size():
    """Get terminal width and height."""
    try:
        columns, rows = shutil.get_terminal_size()
        return columns, rows
    except:
        return 80, 24

def get_terminal_width() -> int:
    """Get the current terminal width."""
    try:
        return shutil.get_terminal_size().columns
    except:
        return 80

def gotoxy(x: int, y: int) -> None:
    """Move cursor to specific position in terminal."""
    try:
        print(f"\033[{y};{x}H", end="")
    except:
        pass

def hide_cursor() -> None:
    """Hide the terminal cursor."""
    print("\033[?25l", end="")

def show_cursor() -> None:
    """Show the terminal cursor."""
    print("\033[?25h", end="")

def center(text: str, width: int = None) -> str:
    """Center text perfectly."""
    if width is None:
        width = get_terminal_width()
    return text.center(width)

def clear_screen() -> None:
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_centered(text: str, color: str = Colors.WHITE, bold: bool = True) -> None:
    """Print centered text with color."""
    width = get_terminal_width()
    if bold:
        print(f"{color}{Colors.BOLD}{center(text, width)}{Colors.RESET}")
    else:
        print(f"{color}{center(text, width)}{Colors.RESET}")

def print_line(char: str = "═") -> None:
    """Print a centered line."""
    width = get_terminal_width()
    print_centered(char * (width - 4), Colors.CYAN, True)

def draw_square_box(x: int, y: int, width: int, height: int, 
                    title: str = None, color: str = Colors.CYAN, 
                    shadow: bool = True) -> None:
    """
    Draw a square box at specific coordinates.
    
    Args:
        x: X position (column)
        y: Y position (row)
        width: Box width
        height: Box height
        title: Optional title for the box
        color: Border color
        shadow: Draw shadow effect
    """
    # Draw shadow first
    if shadow:
        set_color(Colors.BLACK)
        for i in range(height + 1):
            gotoxy(x + width + 1, y + i)
            print("░")
        for i in range(width + 2):
            gotoxy(x + i, y + height + 1)
            print("░")
    
    # Draw box borders
    set_color(color)
    
    # Top border
    gotoxy(x, y)
    print("┌" + "─" * width + "┐")
    
    # Side borders
    for i in range(1, height + 1):
        gotoxy(x, y + i)
        print("│")
        gotoxy(x + width + 1, y + i)
        print("│")
    
    # Bottom border
    gotoxy(x, y + height + 1)
    print("└" + "─" * width + "┘")
    
    # Draw title if provided
    if title:
        set_color(Colors.MAGENTA)
        title_x = x + (width - len(title)) // 2
        gotoxy(title_x, y)
        print(title)
    
    set_color(Colors.RESET)

def draw_double_box(x: int, y: int, width: int, height: int, 
                    title: str = None, color: str = Colors.CYAN) -> None:
    """
    Draw a double-line square box.
    
    Args:
        x: X position (column)
        y: Y position (row)
        width: Box width
        height: Box height
        title: Optional title for the box
        color: Border color
    """
    set_color(color)
    
    # Top border with double lines
    gotoxy(x, y)
    print("╔" + "═" * width + "╗")
    
    # Side borders
    for i in range(1, height + 1):
        gotoxy(x, y + i)
        print("║")
        gotoxy(x + width + 1, y + i)
        print("║")
    
    # Bottom border
    gotoxy(x, y + height + 1)
    print("╚" + "═" * width + "╝")
    
    # Draw title if provided
    if title:
        set_color(Colors.YELLOW)
        title_x = x + (width - len(title)) // 2
        gotoxy(title_x, y)
        print(title)
    
    set_color(Colors.RESET)

def draw_rounded_box(x: int, y: int, width: int, height: int,
                     title: str = None, color: str = Colors.GREEN) -> None:
    """
    Draw a rounded corner square box.
    
    Args:
        x: X position (column)
        y: Y position (row)
        width: Box width
        height: Box height
        title: Optional title for the box
        color: Border color
    """
    set_color(color)
    
    # Top border with rounded corners
    gotoxy(x, y)
    print("╭" + "─" * width + "╮")
    
    # Side borders
    for i in range(1, height + 1):
        gotoxy(x, y + i)
        print("│")
        gotoxy(x + width + 1, y + i)
        print("│")
    
    # Bottom border with rounded corners
    gotoxy(x, y + height + 1)
    print("╰" + "─" * width + "╯")
    
    # Draw title if provided
    if title:
        set_color(Colors.CYAN)
        title_x = x + (width - len(title)) // 2
        gotoxy(title_x, y)
        print(title)
    
    set_color(Colors.RESET)

def set_color(color: str) -> None:
    """Set text color."""
    print(color, end="")

def clear_line(x: int, y: int, length: int) -> None:
    """Clear a line from position x,y with specific length."""
    gotoxy(x, y)
    print(" " * length, end="")

def mostrar_menu_principal(opciones: list) -> None:
    """
    Display main menu with square box perfectly centered.
    
    Args:
        opciones: List of block titles
    """
    clear_screen()
    hide_cursor()
    
    cols, rows = get_terminal_size()
    
    # Calculate box dimensions
    max_option_len = max(len(opt) for opt in opciones)
    box_width = max(max_option_len + 30, 70)
    box_height = len(opciones) + 14
    
    # Center the box
    start_x = (cols - box_width) // 2
    start_y = (rows - box_height) // 2
    
    start_x = max(2, start_x)
    start_y = max(1, start_y)
    
    # Draw main square box
    draw_double_box(start_x, start_y, box_width, box_height, " POO IN PYTHON ")
    
    # Draw inner box
    draw_square_box(start_x + 3, start_y + 5, box_width - 6, len(opciones) + 7, 
                    " MENU OPTIONS ", Colors.BLUE)
    
    # Show options centered inside the box
    set_color(Colors.YELLOW)
    for i, opcion in enumerate(opciones):
        option_text = f"{Colors.GREEN}{i + 1:2}{Colors.RESET}{Colors.YELLOW}. {opcion}{Colors.RESET}"
        clean_text = opcion.replace(Colors.RESET, "").replace(Colors.GREEN, "").replace(Colors.YELLOW, "")
        option_x = start_x + (box_width - len(clean_text) - 6) // 2
        option_y = start_y + 9 + i
        gotoxy(option_x, option_y)
        print(option_text)
    
    # Exit option
    set_color(Colors.RED)
    exit_text = "0. EXIT"
    exit_x = start_x + (box_width - len(exit_text)) // 2
    exit_y = start_y + 9 + len(opciones) + 3
    gotoxy(exit_x, exit_y)
    print(exit_text)
    
    set_color(Colors.RESET)
    show_cursor()

def mostrar_submenu(titulo: str, ejercicios: list, icono: str = "📖") -> None:
    """
    Display submenu with square box perfectly centered.
    0. BACK TO MAIN MENU aparece DEBAJO de todos los ejercicios.
    """
    clear_screen()
    hide_cursor()
    
    cols, rows = get_terminal_size()
    
    # Calculate box dimensions
    max_option_len = max(len(ej) for ej in ejercicios)
    box_width = max(max_option_len + 20, 60)
    box_height = len(ejercicios) + 12
    
    # Center the box
    start_x = (cols - box_width) // 2
    start_y = (rows - box_height) // 2
    
    start_x = max(2, start_x)
    start_y = max(1, start_y)
    
    # Draw main rounded box
    draw_rounded_box(start_x, start_y, box_width, box_height, f" {icono} {titulo} ")
    
    # Draw inner square box
    draw_square_box(start_x + 2, start_y + 5, box_width - 4, len(ejercicios) + 6, 
                    " EXERCISES ", Colors.CYAN)
    
    # Show options (ejercicios en AMARILLO)
    set_color(Colors.YELLOW)
    for i, ejercicio in enumerate(ejercicios, start=1):
        option_text = f"{Colors.GREEN}{i:2}{Colors.RESET}{Colors.YELLOW}. {ejercicio}{Colors.RESET}"
        clean_text = ejercicio.replace(Colors.RESET, "").replace(Colors.GREEN, "").replace(Colors.YELLOW, "")
        option_x = start_x + (box_width - len(clean_text) - 6) // 2
        option_y = start_y + 9 + i
        gotoxy(option_x, option_y)
        print(option_text)
    
    # Exit option en ROJO - DEBAJO de todos los ejercicios
    set_color(Colors.RED)
    exit_text = "0. BACK TO MAIN MENU"
    exit_x = start_x + (box_width - len(exit_text)) // 2
    exit_y = start_y + 9 + len(ejercicios) + 2
    gotoxy(exit_x, exit_y)
    print(exit_text)
    
    set_color(Colors.RESET)
    show_cursor()

def pedir_opcion() -> int:
    """
    Get validated user option from menu.
    
    Returns:
        Selected option number, or 0 for exit/back
    """
    cols, rows = get_terminal_size()
    width = cols
    
    prompt_x = (width - 50) // 2
    prompt_y = rows - 3
    
    gotoxy(prompt_x, prompt_y)
    set_color(Colors.GREEN)
    print("═" * 50)
    gotoxy(prompt_x, prompt_y + 1)
    
    while True:
        clear_line(prompt_x, prompt_y + 1, 50)
        gotoxy(prompt_x, prompt_y + 1)
        try:
            prompt = "► Select option (ENTER to exit/back): "
            print(prompt, end="")
            opcion = input()
            if opcion == "":
                set_color(Colors.RESET)
                return 0
            opcion = int(opcion)
            set_color(Colors.RESET)
            return opcion
        except ValueError:
            set_color(Colors.RED)
            gotoxy(prompt_x, prompt_y + 2)
            print("✗ Invalid option. Enter a valid number.")
            set_color(Colors.GREEN)
            gotoxy(prompt_x, prompt_y + 1)
            print(" " * 50, end="")

def pausar() -> None:
    """Pause execution until user presses Enter."""
    cols, rows = get_terminal_size()
    x = (cols - 30) // 2
    y = rows - 2
    
    gotoxy(x, y)
    set_color(Colors.BLUE)
    input("Press Enter to continue...")
    set_color(Colors.RESET)
    show_cursor()

def mostrar_mensaje_error(mensaje: str) -> None:
    """Display error message centered in red."""
    width = get_terminal_width()
    print(f"{Colors.RED}{Colors.BOLD}{center(mensaje, width)}{Colors.RESET}")

def mostrar_mensaje_exito(mensaje: str) -> None:
    """Display success message centered in green."""
    width = get_terminal_width()
    print(f"{Colors.GREEN}{Colors.BOLD}{center(mensaje, width)}{Colors.RESET}")

def print_banner(text: str) -> None:
    """Print a centered banner with square box."""
    width = get_terminal_width()
    print_line("═")
    print_centered(text, Colors.BG_BLUE, True)
    print_line("═")