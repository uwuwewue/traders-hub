import customtkinter as ctk
from api_prices import get_live_price
from database import add_investment, get_investments, clear_investments


class PortfolioFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        #Font
        body_font = master.body_font
        card_title_font = ctk.CTkFont(family="IBM Plex Sans", size=18, weight="bold")

        #Check Futures/Crypto Price
        self.check_price_frame = ctk.CTkFrame(self)
        self.check_price_frame.pack(fill="x", padx=20, pady=20)

        self.market_menu = ctk.CTkOptionMenu(
            self.check_price_frame,
            values=["BTC", "ETH", "NQ", "ES", "GC"],
            font=body_font
        )
        self.market_menu.pack(side="left", padx=20, pady=20)

        self.check_price_btn = ctk.CTkButton(
            self.check_price_frame,
            text="Check Price",
            font=body_font,
            command=self.check_price
        )
        self.check_price_btn.pack(side="left", padx=10, pady=20)

        self.price_label = ctk.CTkLabel(self.check_price_frame, text="Price: -", font=body_font)
        self.price_label.pack(side="left", padx=20, pady=20)

        #Investments Summary
        self.investments_frame = ctk.CTkFrame(self, width=320, height=160)
        self.investments_frame.pack(anchor="w", padx=20, pady=10)
        self.investments_frame.pack_propagate(False)

        self.investments_label = ctk.CTkLabel(
            self.investments_frame,
            text="Portfolio Summary",
            font=card_title_font
        )
        self.investments_label.pack(pady=(15, 0))

        self.invested_label = ctk.CTkLabel(
            self.investments_frame,
            text="Total invested: $0.00",
            font=body_font
        )
        self.invested_label.pack(pady=(22, 5))

        self.pnl_label = ctk.CTkLabel(
            self.investments_frame,
            text="Profit / Loss: $0.00 (0.00%)",
            font=body_font
        )
        self.pnl_label.pack()

        #Add Investment Form 
        self.add_frame = ctk.CTkFrame(self)
        self.add_frame.pack(fill="x", padx=20, pady=20)

        self.add_symbol_menu = ctk.CTkOptionMenu(
            self.add_frame,
            values=["BTC", "ETH", "NQ", "ES", "GC"],
            width=100,
            font=body_font
        )
        self.add_symbol_menu.pack(side="left", padx=(20, 10), pady=20)

        self.amount_entry = ctk.CTkEntry(
            self.add_frame,
            placeholder_text="Amount (e.g. 0.5)",
            width=140,
            font=body_font
        )
        self.amount_entry.pack(side="left", padx=10, pady=20)

        self.buy_price_entry = ctk.CTkEntry(
            self.add_frame,
            placeholder_text="Buy Price ($)",
            width=140,
            font=body_font
        )
        self.buy_price_entry.pack(side="left", padx=10, pady=20)

        self.add_btn = ctk.CTkButton(
            self.add_frame,
            text="+ Add",
            width=100,
            font=body_font,
            command=self.handle_add_investment
        )
        self.add_btn.pack(side="left", padx=10, pady=20)

        self.reset_btn = ctk.CTkButton(
            self.add_frame,
            text="Reset",
            width=80,
            fg_color="#c0392b",
            hover_color="#922b21",
            font=body_font,
            command=self.handle_reset
        )
        self.reset_btn.pack(side="left", padx=5, pady=20)

        self.status_label = ctk.CTkLabel(self.add_frame, text="", font=body_font)
        self.status_label.pack(side="left", padx=10, pady=20)

        self.update_summary()

    def handle_reset(self):
        clear_investments()
        self.status_label.configure(text="Portfolio cleared!", text_color="gray")
        self.update_summary()

    def check_price(self):
        symbol = self.market_menu.get()
        price = get_live_price(symbol)
        if price is not None:
            self.price_label.configure(text=f"{symbol}: ${price:,.2f}")
        else:
            self.price_label.configure(text=f"{symbol}: Error")

    def handle_add_investment(self):
        symbol = self.add_symbol_menu.get()
        amount_text = self.amount_entry.get().replace(",", ".").strip()
        price_text = self.buy_price_entry.get().replace(",", ".").strip()

        try:
            amount = float(amount_text)
            buy_price = float(price_text)
            if amount <= 0 or buy_price <= 0:
                raise ValueError
        except ValueError:
            self.status_label.configure(text="Invalid numbers!", text_color="#ff5555")
            return

        add_investment(symbol, amount, buy_price)
        self.amount_entry.delete(0, "end")
        self.buy_price_entry.delete(0, "end")
        self.status_label.configure(text=f"Added {symbol}!", text_color="#2ecc71")

        self.update_summary()

    def update_summary(self):
        rows = get_investments()
        if not rows:
            self.invested_label.configure(text="Total invested: $0.00")
            self.pnl_label.configure(text="Profit / Loss: $0.00 (0.00%)", text_color="white")
            return

        total_invested = 0.0
        current_value = 0.0
        price_cache = {}

        for row in rows:
            _, symbol, amount, buy_price = row
            total_invested += amount * buy_price

            if symbol not in price_cache:
                price_cache[symbol] = get_live_price(symbol)

            live_price = price_cache[symbol]
            if live_price is not None:
                current_value += amount * live_price
            else:
                current_value += amount * buy_price

        pnl = current_value - total_invested
        pnl_pct = (pnl / total_invested * 100) if total_invested > 0 else 0.0

        sign = "+" if pnl >= 0 else "-"
        color = "#2ecc71" if pnl >= 0 else "#ff5555"

        self.invested_label.configure(text=f"Total invested: ${total_invested:,.2f}")
        self.pnl_label.configure(
            text=f"Profit / Loss: {sign}${abs(pnl):,.2f} ({sign}{abs(pnl_pct):.2f}%)",
            text_color=color
        )