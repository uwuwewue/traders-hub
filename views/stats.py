import customtkinter as ctk
from database import get_trades


class StatsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        title_font = ctk.CTkFont(family="IBM Plex Sans", size=16, weight="bold")
        value_font = ctk.CTkFont(family="IBM Plex Sans", size=24, weight="bold")

        cards_row = ctk.CTkFrame(self, fg_color="transparent")
        cards_row.pack(fill="x", padx=20, pady=20)

        self.trades_card = ctk.CTkFrame(cards_row, width=210, height=140)
        self.trades_card.pack(side="left", padx=(0, 15))
        self.trades_card.pack_propagate(False)

        ctk.CTkLabel(self.trades_card, text="Total Trades", font=title_font, text_color="gray").pack(pady=(20, 10))
        self.total_trades_label = ctk.CTkLabel(self.trades_card, text="0", font=value_font)
        self.total_trades_label.pack()

        self.winrate_card = ctk.CTkFrame(cards_row, width=210, height=140)
        self.winrate_card.pack(side="left", padx=15)
        self.winrate_card.pack_propagate(False)

        ctk.CTkLabel(self.winrate_card, text="Win Rate", font=title_font, text_color="gray").pack(pady=(20, 10))
        self.winrate_label = ctk.CTkLabel(self.winrate_card, text="0.0%", font=value_font)
        self.winrate_label.pack()

        self.pnl_card = ctk.CTkFrame(cards_row, width=210, height=140)
        self.pnl_card.pack(side="left", padx=15)
        self.pnl_card.pack_propagate(False)

        ctk.CTkLabel(self.pnl_card, text="Net P&L", font=title_font, text_color="gray").pack(pady=(20, 10))
        self.net_pnl_label = ctk.CTkLabel(self.pnl_card, text="$0.00", font=value_font)
        self.net_pnl_label.pack()

        self.refresh_stats()

    def refresh_stats(self):
        rows = get_trades()
        total = len(rows)

        if total == 0:
            self.total_trades_label.configure(text="0")
            self.winrate_label.configure(text="0.0%")
            self.net_pnl_label.configure(text="$0.00", text_color="white")
            return

        wins = sum(1 for r in rows if r[3] > 0)
        win_rate = (wins / total) * 100
        net_pnl = sum(r[3] for r in rows)

        sign = "+" if net_pnl >= 0 else "-"
        color = "#2ecc71" if net_pnl >= 0 else "#ff5555"

        self.total_trades_label.configure(text=str(total))
        self.winrate_label.configure(text=f"{win_rate:.1f}%")
        self.net_pnl_label.configure(text=f"{sign}${abs(net_pnl):,.2f}", text_color=color)