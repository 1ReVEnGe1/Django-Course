import logging
from pathlib import Path

from animals import Bird, Cat, Dinosaur, Dog
from exceptions import PetShelterError
from people import Adopter
from shelter import Shelter
from validators import validate_national_id, validate_phone

try:
    from rich import box
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
except ImportError:
    console = None
else:
    console = Console(highlight=False)


MENU = (
    "Add Animal", "Show Animals", "Search Animal", "Adopt Animal",
    "Return Animal", "Show Available Animals", "Show Adopted Animals", "Exit",
)
SPECIES = {"1": Dog, "2": Cat, "3": Bird, "4": Dinosaur}


def message(text, style="green"):
    if console:
        console.print(text, style=style, markup=False)
    else:
        print(text)


def show_menu(shelter):
    total = len(shelter.animals)
    adopted = len(shelter.adopted_animals)
    stats = f"{total} total   /   {total - adopted} available   /   {adopted} adopted"
    if not console:
        print("\nPET SHELTER    " + stats)
        for i, label in enumerate(MENU, 1):
            print(f"{i}. {label}")
        return

    menu = Table.grid(padding=(0, 2))
    menu.add_column(style="bold cyan")
    menu.add_column()
    for i, label in enumerate(MENU, 1):
        menu.add_row(str(i), label)
    console.print(Panel(menu, title="[bold]PET SHELTER[/]", title_align="left",
                        subtitle=stats, border_style="cyan", width=56, padding=(0, 2)))


def show_animals(animals, title):
    if not animals:
        message(f"{title} - no animals found.", "yellow")
        return

    if not console:
        print(title)
        for i, animal in enumerate(animals, 1):
            print(f"#{i}  {animal.show_info()}")
        return

    table = Table(title=f"{title} ({len(animals)})", title_style="bold cyan",
                  header_style="bold cyan", box=box.SIMPLE, show_edge=False)
    for label in ("#", "Name", "Species", "Age", "Gender", "Breed", "Status"):
        table.add_column(label)
    for i, animal in enumerate(animals, 1):
        status = Text("Adopted", "magenta") if animal.adopted else Text("Available", "green")
        table.add_row(str(i), Text(animal.name, "bold"), animal.species, str(animal.age),
                      Text(animal.gender), Text(animal.breed), status)
    console.print(table)


def ask(label, choices=None, validator=None):
    while True:
        value = input(f"{label} > ").strip()
        if value == "/back":
            raise CancelAction
        if not value or not value.isprintable():
            message("Enter a value or type /back.", "yellow")
            continue
        if choices and value not in choices:
            message("Choose one of the listed options.", "yellow")
            continue
        if validator:
            try:
                validator(value)
            except PetShelterError as error:
                message(str(error), "red")
                continue
        return value


class CancelAction(Exception):
    """Leave a prompt without changing the shelter."""


def select_animal(animals, title):
    show_animals(animals, title)
    if not animals:
        return None
    numbers = {str(i): animal for i, animal in enumerate(animals, 1)}
    return numbers[ask("Animal #", numbers)]


def add_animal(shelter):
    options = "   ".join(f"{key}. {cls.__name__}" for key, cls in SPECIES.items())
    animal_type = SPECIES[ask(options, SPECIES)]
    name = ask("Name")
    while True:
        age = ask("Age in years")
        if age.isdecimal() and len(age) <= 3:
            break
        message("Enter a whole number from 0 to 999.", "yellow")
    genders = {"1": "Male", "2": "Female", "3": "Unknown"}
    gender = genders[ask("1. Male   2. Female   3. Unknown", genders)]
    animal = animal_type(name, int(age), gender, ask("Breed"))
    shelter.add_animal(animal)
    message(f"{animal.name} added.")


def inspect_animals(shelter):
    animal = select_animal(shelter.animals, "All animals")
    if animal is None:
        return
    message(animal.show_info(), "cyan")
    if animal.adopted:
        message(f"Adopter: {animal.adopter.name}", "magenta")
    elif ask("Remove this animal? (y/n)", ("y", "n")) == "y":
        shelter.remove_animal(animal)
        message(f"{animal.name} removed.")


def search(shelter):
    mode = ask("1. Name   2. Species", ("1", "2"))
    if mode == "1":
        results = shelter.search_by_name(ask("Part of name"))
    else:
        results = shelter.search_by_species(ask("Species (Dog, Cat, Bird, Dinosaur)"))
    show_animals(results, "Search results")


def adopt(shelter, people):
    animal = select_animal(shelter.available_animals, "Available animals")
    if animal is None:
        return
    national_id = ask("National ID (10 digits)", validator=validate_national_id)
    person = people.get(national_id)
    if person is None:
        name = ask("Adopter name")
        phone = ask("Mobile (09xxxxxxxxx)", validator=validate_phone)
        person = Adopter(name, phone, national_id)

    message(f"{animal.name}  ->  {person}", "cyan")
    if ask("Confirm adoption? (y/n)", ("y", "n")) == "y":
        shelter.adopt_animal(animal, person)
        people[national_id] = person
        message(f"{animal.name} adopted by {person.name}.")


def return_animal(shelter):
    animal = select_animal(shelter.adopted_animals, "Adopted animals")
    if animal and ask(f"Return {animal.name} from {animal.adopter.name}? (y/n)", ("y", "n")) == "y":
        shelter.return_animal(animal)
        message(f"{animal.name} returned.")


def main():
    shelter = Shelter()
    people = {}
    try:
        logging.basicConfig(filename=Path(__file__).with_name("shelter.log"),
                            level=logging.INFO, encoding="utf-8",
                            format="%(asctime)s | %(levelname)s | %(message)s")
    except OSError:
        message("Cannot write shelter.log. Continuing without a log file.", "yellow")

    message("Records last for this session. Type /back to cancel an action.", "cyan")
    while True:
        show_menu(shelter)
        try:
            choice = ask("Select 1-8", tuple("12345678"))
            if choice == "1":
                add_animal(shelter)
            elif choice == "2":
                inspect_animals(shelter)
            elif choice == "3":
                search(shelter)
            elif choice == "4":
                adopt(shelter, people)
            elif choice == "5":
                return_animal(shelter)
            elif choice == "6":
                show_animals(shelter.available_animals, "Available animals")
            elif choice == "7":
                show_animals(shelter.adopted_animals, "Adopted animals")
            elif choice == "8":
                break
        except CancelAction:
            message("Action cancelled.", "yellow")
        except PetShelterError as error:
            message(str(error), "bold red")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
