import customtkinter as ctk
from database import add_trade, get_trades, delete_trade, clear_trades


class JournalFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.body_font = master.body_font
        self.bold_font = ctk.CTkFont(family="IBM Plex Sans", size=14, weight="bold")

        self.add_frame = ctk.CTkFrame(self)
        self.add_frame.pack(fill="x", padx=20, pady=20)

        self.symbol_menu = ctk.CTkOptionMenu(
            self.add_frame,
            values=["BTC", "ETH", "NQ", "ES", "GC"],
            width=85,
            font=self.body_font
        )
        self.symbol_menu.pack(side="left", padx=(15, 8), pady=15)

        self.dir_menu = ctk.CTkOptionMenu(
            self.add_frame,
            values=["Long", "Short"],
            width=85,
            font=self.body_font
        )
        self.dir_menu.pack(side="left", padx=8, pady=15)

        self.pnl_entry = ctk.CTkEntry(
            self.add_frame,
            placeholder_text="P&L ($), np. 120 lub -50",
            width=165,
            font=self.body_font
        )
        self.pnl_entry.pack(side="left", padx=8, pady=15)

        self.note_entry = ctk.CTkEntry(
            self.add_frame,
            placeholder_text="Note...",
            width=160,
            font=self.body_font
        )
        self.note_entry.pack(side="left", padx=8, pady=15)

        self.add_btn = ctk.CTkButton(
            self.add_frame,
            text="+ Add",
            width=75,
            font=self.body_font,
            command=self.handle_add_trade
        )
        self.add_btn.pack(side="left", padx=8, pady=15)

        self.reset_btn = ctk.CTkButton(
            self.add_frame,
            text="Reset",
            width=70,
            fg_color="#c0392b",
            hover_color="#922b21",
            font=self.body_font,
            command=self.handle_reset
        )
        self.reset_btn.pack(side="left", padx=(4, 15), pady=15)

        self.status_label = ctk.CTkLabel(self, text="", font=self.body_font)
        self.status_label.pack(anchor="w", padx=25)

        self.trades_list = ctk.CTkScrollableFrame(
            self,
            label_text="Trade History",
            label_font=self.bold_font
        )
        self.trades_list.pack(fill="both", expand=True, padx=20, pady=(5, 20))

        self.refresh_trades()

    def handle_add_trade(self):
        symbol = self.symbol_menu.get()
        direction = self.dir_menu.get()
        pnl_text = self.pnl_entry.get().replace(",", ".").strip()
        note = self.note_entry.get().strip()

        try:
            pnl = float(pnl_text)
        except ValueError:
            self.status_label.configure(text="Enter a valid P&L number (e.g. 150 or -40)!", text_color="#ff5555")
            return

        add_trade(symbol, direction, pnl, note)
        self.pnl_entry.delete(0, "end")
        self.note_entry.delete(0, "end")
        self.status_label.configure(text=f"Saved {symbol} ({direction}) trade!", text_color="#2ecc71")
        self.refresh_trades()

    def refresh_trades(self):
        for widget in self.trades_list.winfo_children():
            widget.destroy()

        rows = get_trades()
        if not rows:
            ctk.CTkLabel(
                self.trades_list,
                text="No trades logged yet.",
                font=self.body_font,
                text_color="gray"
            ).pack(pady=20)
            return

        for trade_id, symbol, direction, pnl, note in rows:
            row_frame = ctk.CTkFrame(self.trades_list)
            row_frame.pack(fill="x", padx=5, pady=4)

            sign = "+" if pnl >= 0 else "-"
            pnl_color = "#2ecc71" if pnl >= 0 else "#ff5555"

            ctk.CTkLabel(
                row_frame,
                text=f"{symbol}  |  {direction}",
                font=self.bold_font,
                width=120,
                anchor="w"
            ).pack(side="left", padx=15, pady=10)

            ctk.CTkLabel(
                row_frame,
                text=f"{sign}${abs(pnl):,.2f}",
                font=self.bold_font,
                text_color=pnl_color,
                width=110,
                anchor="w"
            ).pack(side="left", padx=10)

            if note:
                ctk.CTkLabel(
                    row_frame,
                    text=note,
                    font=self.body_font,
                    text_color="gray",
                    anchor="w"
                ).pack(side="left", padx=10)

            ctk.CTkButton(
                row_frame,
                text="X",
                width=32,
                fg_color="#c0392b",
                hover_color="#922b21",
                font=self.body_font,
                command=lambda i=trade_id: self.handle_delete(i)
            ).pack(side="right", padx=10, pady=8)

    def handle_delete(self, trade_id):
        delete_trade(trade_id)
        self.refresh_trades()

    def handle_reset(self):
        clear_trades()
        self.status_label.configure(text="Journal cleared!", text_color="gray")
        self.refresh_trades()