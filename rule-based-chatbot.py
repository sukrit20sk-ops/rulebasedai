import re, random
from colorama import Fore, init

init(autoreset=True)

destinations ={
    "beaches": ["bali", "maldives", "phuket"],
    "mountains": ["swiss alps", "rocky mountains", "himalayas"],
    "cities": ["paris", "new york", "tokyo"]
}

jokes = [
    "Why don't programers like nature? It has too many bugs.",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all thier hot spots"
]

def normalize_input(text):
    return re.sub(r'\s+', '', text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: I recommend visiting{suggestion}!")
        print(Fore.CYAN + "TravelBot: Do you like it (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if preference in destinations:
            suggestion = random.choice(destinations[preference])
            print(Fore.GREEN + f"TravelBot: How about{suggestion}!")
            print(Fore.CYAN + "TravelBot: Do you like it (yes/no)")
            answer = input(Fore.YELLOW + "You: ").lower()

            if answer == "yes":
                print(Fore.GREEN + "TravelBot: Great! I hope you have a wonderful trip!")
            elif answer == "no":
                print(Fore.GREEN + "TravelBot: Lets try another.")
                recommend()
            else:
                print(Fore.RED + "TravelBot:I'll suggest again.")
        else:
            print(Fore.RED + "TravelBot: Sorry, I don't understand that type of destination.")
            recommend()
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to")
    location = input(Fore.YELLOW + "You: ")
    print(Fore.CYAN + "TravelBot: How many days")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f'TravelBot: Packing tips for {location} for {days} days: ')
    print(Fore.GREEN + "- Pack versatile clothing.")
    print(Fore.GREEN + "- Don't forget chargers and adapters.")
    print(Fore.GREEN + "- Check weather forecast and pack accordingly.")

def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.CYAN + "\n I can:")
    print(Fore.CYAN + "- Suggest travel spots (say 'recommendation').")
    print(Fore.CYAN + "- Provide packing tips for your trip (say 'packing').")
    print(Fore.CYAN + "- Tell you a joke to brighten your day (say 'joke').")
    print(Fore.CYAN + "- Type 'exit' or 'bye' to end our chat.\n")

def chat():
    print(Fore.CYAN + "TravelBot: Hi! I'm your travel assistant. How can I help you today?")
    name = input(Fore.YELLOW + "your name: ")
    print(Fore.CYAN + f"TravelBot: Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ").lower()
        user_input = normalize_input(user_input)

        if "recommendation" in user_input:
            recommend()
        elif "packing" in user_input:
            packing_tips()
        elif "joke" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Goodbye! Safe travels!")
            break
        else:
            print(Fore.RED + "TravelBot: Sorry, I didn't understand that. Type 'help' for options.")






if __name__ == "__main__":
    chat()