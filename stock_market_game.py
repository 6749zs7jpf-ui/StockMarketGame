import random
import json
import os


class Stock:
    def __init__(self, name, initial_price):
        self.name = name
        self.price = initial_price
        self.history = [initial_price]

    def update_price(self):
        # Preisänderung zwischen -10% und +10%
        change = random.uniform(-0.1, 0.1)
        self.price *= (1 + change)
        self.history.append(self.price)
        self.price = round(self.price, 2)


class Player:
    def __init__(self, name, initial_cash=10000):
        self.name = name
        self.cash = initial_cash
        self.portfolio = {}  # stock_name: quantity

    def buy_stock(self, stock, amount):
        cost = stock.price * amount
        if self.cash >= cost:
            self.cash -= cost
            self.portfolio[stock.name] = self.portfolio.get(
                stock.name, 0) + amount
            return True
        return False

    def sell_stock(self, stock, amount):
        if self.portfolio.get(stock.name, 0) >= amount:
            revenue = stock.price * amount
            self.cash += revenue
            self.portfolio[stock.name] -= amount
            if self.portfolio[stock.name] == 0:
                del self.portfolio[stock.name]
            return True
        return False

    def get_portfolio_value(self, stocks):
        value = self.cash
        for stock_name, qty in self.portfolio.items():
            stock = next((s for s in stocks if s.name == stock_name), None)
            if stock:
                value += stock.price * qty
        return round(value, 2)


class Game:
    def __init__(self):
        self.players = []
        self.stocks = [
            Stock("Apple", 150),
            Stock("Google", 2800),
            Stock("Tesla", 250),
            Stock("Amazon", 3300)
        ]
        self.round_num = 0
        self.max_rounds = 10

    def add_player(self, name):
        self.players.append(Player(name))

    def update_prices(self):
        for stock in self.stocks:
            stock.update_price()

    def play_round(self):
        self.round_num += 1
        clear()
        print(f"--- Runde {self.round_num} von {self.max_rounds} ---")
        self.update_prices()
        print("Aktuelle Aktienpreise:")
        for stock in self.stocks:
            print(
                f"{stock.name:<10}: ${stock.price:>10,.2f} (Verlauf: {', '.join(f'${p:,.2f}' for p in stock.history[-5:])})")

        for player in self.players:
            print(f"\n{player.name}'s Zug (Kapital: ${player.cash:,.2f})")
            print(f"Portfolio: {player.portfolio}")
            while True:
                action = input(
                    "Was möchtest du tun? (kaufen/verkaufen/überspringen/x): ").lower()
                # Kurzeingaben unterstützen
                if action == 'ü':
                    action = "überspringen"
                if action == 'k':
                    action = "kaufen"
                if action == 'v':
                    action = "verkaufen"
                # vorzeitig beenden unterstützen
                if action == 'x':
                    self.round_num = self.max_rounds  # Spiel beenden
                    action = "überspringen"

                if action == "überspringen":
                    break
                elif action in ["kaufen", "verkaufen"]:
                    stock_name = input("Welche Aktie? ").capitalize()
                    stock = next(
                        (s for s in self.stocks if s.name == stock_name), None)
                    if not stock:
                        print("Aktie nicht gefunden.")
                        continue
                    try:
                        maximum = player.cash // stock.price if action == "kaufen" else player.portfolio.get(
                            stock.name, 0)
                        amount = int(input(f"Wie viele? (max: {maximum}) "))
                    except ValueError:
                        print("Ungültige Anzahl.")
                        continue
                    if action == "kaufen":
                        if player.buy_stock(stock, amount):
                            print(
                                f"Gekauft: {amount} {stock.name} für ${stock.price * amount:,.2f}")
                        else:
                            print("Nicht genug Kapital.")
                    elif action == "verkaufen":
                        if player.sell_stock(stock, amount):
                            print(
                                f"Verkauft: {amount} {stock.name} für ${stock.price * amount:,.2f}")
                        else:
                            print("Nicht genug Aktien.")
                    print(f"Neuer Kapitalstand: ${player.cash:,.2f}")
                else:
                    print("Ungültige Aktion.")

    def save_game(self, filename="game_save.json"):
        data = {
            "round_num": self.round_num,
            "players": [
                {
                    "name": p.name,
                    "cash": p.cash,
                    "portfolio": p.portfolio
                } for p in self.players
            ],
            "stocks": [
                {
                    "name": s.name,
                    "price": s.price
                } for s in self.stocks
            ]
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
        print("Spielstand gespeichert.")

    def load_game(self, filename="game_save.json"):
        if not os.path.exists(filename):
            print("Kein gespeicherter Spielstand gefunden.")
            return False
        with open(filename, 'r') as f:
            data = json.load(f)
        self.round_num = data["round_num"]
        self.players = [Player(p["name"]) for p in data["players"]]
        for i, p_data in enumerate(data["players"]):
            self.players[i].cash = p_data["cash"]
            self.players[i].portfolio = p_data["portfolio"]
        self.stocks = [Stock(s["name"], s["price"]) for s in data["stocks"]]
        print("Spielstand geladen.")
        return True

    def show_standings(self):
        print("\n--- Endstand ---")
        for player in self.players:
            value = player.get_portfolio_value(self.stocks)
            print(
                f"{player.name:<15}: ${value:>10,.2f} (Kapital: ${player.cash:>10,.2f})")


def main():
    game = Game()
    print("Willkommen zur Börsen-Simulation!")
    load = input(
        "Möchtest du einen gespeicherten Spielstand laden? (ja/nein): ").lower()
    if load == "j":
        load = "ja"
    if load == "ja":
        if not game.load_game():
            print("Starte neues Spiel.")
            num_players = int(input("Wie viele Spieler? "))
            for i in range(num_players):
                name = input(f"Name von Spieler {i+1}: ")
                game.add_player(name)
    else:
        num_players = int(input("Wie viele Spieler? "))
        for i in range(num_players):
            name = input(f"Name von Spieler {i+1}: ")
            game.add_player(name)

    max_rounds: str = input("Wie viele Runden? (Standard: 10): ")
    if max_rounds.isdigit():
        game.max_rounds = int(max_rounds)

    while game.round_num < game.max_rounds:
        game.play_round()
        save = input("Spielstand speichern? (ja/nein): ").lower()
        if save == "ja" or save == "j":
            game.save_game()

    game.show_standings()
    winner = max(
        game.players, key=lambda p: p.get_portfolio_value(game.stocks))
    print(
        f"Gewinner: {winner.name} mit ${winner.get_portfolio_value(game.stocks):>10,.2f}!")


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    clear()
    main()
