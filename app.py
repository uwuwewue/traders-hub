import os

import customtkinter as ctk
from database import init_db
from views.portfolio import PortfolioFrame
from views.journal import JournalFrame
from views.stats import StatsFrame

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

#font
ctk.FontManager.load_font(os.path.join(ASSETS, "IBMPlexSans-Regular.ttf"))
ctk.FontManager.load_font(os.path.join(ASSETS, "IBMPlexSans-Bold.ttf"))


class TraderHubApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        #window properties
        self.title("Trader's Hub")
        self.geometry("950x600")

        #font configuration
        self.heading_font = ctk.CTkFont(family="IBM Plex Sans", size=24, weight="bold")
        self.body_font = ctk.CTkFont(family="IBM Plex Sans", size=14)

        #grid configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        #sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(column=0, row=0, sticky="nsew")
        self.sidebar.pack_propagate(False)

        self.logo_label = ctk.CTkLabel(self.sidebar, text="Trader's Hub", font=self.heading_font)
        self.logo_label.pack(pady=(30,25), padx=20)

        #sidebar buttons
        self.portfolio_btn = ctk.CTkButton(self.sidebar, text="Portfolio", font=self.body_font,
                                           command=lambda:self.show_view("portfolio"))
        self.portfolio_btn.pack(pady=8, padx=20, fill="x")

        self.journal_btn = ctk.CTkButton(self.sidebar, text="Journal", font=self.body_font,
                                         command=lambda:self.show_view("journal"))
        self.journal_btn.pack(pady=8, padx=20, fill="x")

        self.stats_btn = ctk.CTkButton(self.sidebar, text="Stats", font=self.body_font,
                                       command=lambda:self.show_view("stats"))
        self.stats_btn.pack(pady=8, padx=20, fill="x")

        init_db()
        
        #show view
        self.views = {"portfolio": PortfolioFrame(self),
                      "journal": JournalFrame(self),
                      "stats": StatsFrame(self),}

        self.nav_buttons = {
            "portfolio": self.portfolio_btn,
            "journal": self.journal_btn,
            "stats": self.stats_btn,
        }
        self.show_view("portfolio")

    def show_view(self, view_name):
        for view in self.views.values():
            view.grid_forget()
        self.views[view_name].grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        for name, btn in self.nav_buttons.items():
            if name == view_name:
                btn.configure(fg_color=("#3B8ED0", "#1F6AA5"))
            else:
                btn.configure(fg_color="transparent")
        if view_name == "stats":
            self.views["stats"].refresh_stats()

if __name__ == "__main__":
    app = TraderHubApp()
    app.mainloop()