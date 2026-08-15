import json
import os
import random
import tkinter as tk
from abc import ABC, abstractmethod
from tkinter import messagebox, simpledialog, ttk


DATA_FILE = "portfolio.json"


class CryptoAsset(ABC):
    """Abstract base class for a cryptocurrency asset."""

    def __init__(self, symbol, name, quantity, buy_price):
        self.__symbol = symbol.upper()
        self.__name = name
        self.__quantity = float(quantity)
        self.__buy_price = float(buy_price)

    @property
    def symbol(self):
        return self.__symbol

    @property
    def name(self):
        return self.__name

    @property
    def quantity(self):
        return self.__quantity

    @property
    def buy_price(self):
        return self.__buy_price

    @property
    def invested_value(self):
        return self.__quantity * self.__buy_price

    @abstractmethod
    def asset_type(self):
        pass

    @abstractmethod
    def current_price(self):
        pass

    def to_dict(self):
        return {
            "symbol": self.symbol,
            "name": self.name,
            "quantity": self.quantity,
            "buy_price": self.buy_price,
            "current_price": self.current_price(),
            "asset_type": self.asset_type(),
        }


class BitcoinAsset(CryptoAsset):
    """Bitcoin-specific asset."""

    def asset_type(self):
        return "Bitcoin"

    def current_price(self):
        # Simulated price for the academic project.
        return round(self.buy_price * 1.12, 2)


class AltcoinAsset(CryptoAsset):
    """Generic altcoin asset."""

    def asset_type(self):
        return "Altcoin"

    def current_price(self):
        # Simulated price for the academic project.
        return round(self.buy_price * 1.08, 2)


class PortfolioManager:
    """Manages assets, transactions, calculations and JSON persistence."""

    def __init__(self):
        self.__assets = []

    @property
    def assets(self):
        return list(self.__assets)

    def add_asset(self, asset):
        if asset.quantity <= 0 or asset.buy_price <= 0:
            raise ValueError("Quantity and buy price must be greater than zero.")
        if any(a.symbol == asset.symbol for a in self.__assets):
            raise ValueError(f"{asset.symbol} already exists in the portfolio.")
        self.__assets.append(asset)

    def remove_asset(self, symbol):
        symbol = symbol.upper()
        for asset in self.__assets:
            if asset.symbol == symbol:
                self.__assets.remove(asset)
                return
        raise ValueError("Cryptocurrency not found.")

    def total_invested(self):
        return sum(asset.invested_value for asset in self.__assets)

    def total_current_value(self):
        return sum(asset.quantity * asset.current_price() for asset in self.__assets)

    def total_profit_loss(self):
        return self.total_current_value() - self.total_invested()

    def simulate_price_change(self):
        """Simulate market movement by changing each asset's buy-price basis."""
        for asset in self.__assets:
            # Small random movement used only for simulation.
            movement = random.uniform(-0.10, 0.10)
            new_price = max(0.01, asset.buy_price * (1 + movement))
            if isinstance(asset, BitcoinAsset):
                replacement = BitcoinAsset(
                    asset.symbol, asset.name, asset.quantity, new_price
                )
            else:
                replacement = AltcoinAsset(
                    asset.symbol, asset.name, asset.quantity, new_price
                )
            index = self.__assets.index(asset)
            self.__assets[index] = replacement

    def save(self, filename=DATA_FILE):
        data = [asset.to_dict() for asset in self.__assets]
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self, filename=DATA_FILE):
        if not os.path.exists(filename):
            return
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.__assets.clear()
        for item in data:
            cls = BitcoinAsset if item.get("asset_type") == "Bitcoin" else AltcoinAsset
            asset = cls(
                item["symbol"],
                item["name"],
                item["quantity"],
                item["buy_price"],
            )
            self.__assets.append(asset)


class CryptoPortfolioApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cryptocurrency Portfolio Tracker")
        self.geometry("1000x650")
        self.minsize(900, 580)

        self.manager = PortfolioManager()
        self.manager.load()

        self.configure(bg="#101820")
        self._build_ui()
        self.refresh_table()

    def _build_ui(self):
        title = tk.Label(
            self,
            text="CRYPTOCURRENCY PORTFOLIO TRACKER",
            font=("Segoe UI", 22, "bold"),
            bg="#101820",
            fg="white",
        )
        title.pack(pady=(18, 4))

        subtitle = tk.Label(
            self,
            text="OOP Mini Project • Simulated market data",
            font=("Segoe UI", 10),
            bg="#101820",
            fg="#b8c2cc",
        )
        subtitle.pack(pady=(0, 15))

        stats = tk.Frame(self, bg="#101820")
        stats.pack(fill="x", padx=25)

        self.invested_var = tk.StringVar()
        self.current_var = tk.StringVar()
        self.pl_var = tk.StringVar()

        self._stat_card(stats, "TOTAL INVESTED", self.invested_var, 0)
        self._stat_card(stats, "CURRENT VALUE", self.current_var, 1)
        self._stat_card(stats, "PROFIT / LOSS", self.pl_var, 2)

        controls = tk.Frame(self, bg="#101820")
        controls.pack(fill="x", padx=25, pady=18)

        buttons = [
            ("Add Crypto", self.add_crypto),
            ("Remove", self.remove_crypto),
            ("Simulate Price Change", self.simulate),
            ("Save", self.save_data),
            ("Refresh", self.refresh_table),
        ]
        for text, command in buttons:
            tk.Button(
                controls,
                text=text,
                command=command,
                font=("Segoe UI", 10, "bold"),
                padx=12,
                pady=8,
            ).pack(side="left", padx=(0, 8))

        table_frame = tk.Frame(self, bg="#101820")
        table_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        columns = ("symbol", "name", "type", "quantity", "buy", "current", "value", "pl")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        headings = {
            "symbol": "Symbol",
            "name": "Name",
            "type": "Type",
            "quantity": "Quantity",
            "buy": "Buy Price",
            "current": "Current Price",
            "value": "Current Value",
            "pl": "P/L",
        }
        widths = {
            "symbol": 80, "name": 150, "type": 100, "quantity": 90,
            "buy": 110, "current": 120, "value": 120, "pl": 110
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _stat_card(self, parent, label, variable, column):
        card = tk.Frame(parent, bg="#1b2a34", padx=20, pady=14)
        card.grid(row=0, column=column, sticky="ew", padx=5)
        parent.columnconfigure(column, weight=1)

        tk.Label(
            card, text=label, font=("Segoe UI", 9, "bold"),
            bg="#1b2a34", fg="#9fb0bc"
        ).pack()
        tk.Label(
            card, textvariable=variable, font=("Segoe UI", 17, "bold"),
            bg="#1b2a34", fg="white"
        ).pack(pady=(4, 0))

    def add_crypto(self):
        try:
            symbol = simpledialog.askstring("Add Cryptocurrency", "Symbol (e.g. BTC):")
            if not symbol or not symbol.strip():
                raise ValueError("Symbol cannot be empty.")

            name = simpledialog.askstring("Add Cryptocurrency", "Name:")
            if not name or not name.strip():
                raise ValueError("Name cannot be empty.")

            quantity = simpledialog.askfloat("Add Cryptocurrency", "Quantity:")
            buy_price = simpledialog.askfloat("Add Cryptocurrency", "Buy price ($):")

            if quantity is None or buy_price is None:
                return

            cls = BitcoinAsset if symbol.strip().upper() == "BTC" else AltcoinAsset
            asset = cls(symbol.strip(), name.strip(), quantity, buy_price)
            self.manager.add_asset(asset)
            self.manager.save()
            self.refresh_table()
            messagebox.showinfo("Success", f"{asset.symbol} added successfully.")
        except (ValueError, TypeError) as error:
            messagebox.showerror("Input Error", str(error))
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def remove_crypto(self):
        symbol = simpledialog.askstring("Remove Cryptocurrency", "Enter symbol:")
        if not symbol:
            return
        try:
            self.manager.remove_asset(symbol)
            self.manager.save()
            self.refresh_table()
            messagebox.showinfo("Success", f"{symbol.upper()} removed.")
        except ValueError as error:
            messagebox.showerror("Error", str(error))
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def simulate(self):
        try:
            if not self.manager.assets:
                raise ValueError("Add at least one cryptocurrency first.")
            self.manager.simulate_price_change()
            self.manager.save()
            self.refresh_table()
            messagebox.showinfo(
                "Simulation Complete",
                "Simulated market prices have been updated."
            )
        except ValueError as error:
            messagebox.showwarning("Simulation", str(error))
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def save_data(self):
        try:
            self.manager.save()
            messagebox.showinfo("Saved", "Portfolio saved to portfolio.json.")
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for asset in self.manager.assets:
            current_price = asset.current_price()
            current_value = asset.quantity * current_price
            profit_loss = current_value - asset.invested_value

            self.tree.insert(
                "",
                "end",
                values=(
                    asset.symbol,
                    asset.name,
                    asset.asset_type(),
                    f"{asset.quantity:.6f}",
                    f"${asset.buy_price:,.2f}",
                    f"${current_price:,.2f}",
                    f"${current_value:,.2f}",
                    f"${profit_loss:,.2f}",
                ),
            )

        invested = self.manager.total_invested()
        current = self.manager.total_current_value()
        pl = self.manager.total_profit_loss()

        self.invested_var.set(f"${invested:,.2f}")
        self.current_var.set(f"${current:,.2f}")
        self.pl_var.set(f"${pl:,.2f}")


if __name__ == "__main__":
    app = CryptoPortfolioApp()
    app.mainloop()
