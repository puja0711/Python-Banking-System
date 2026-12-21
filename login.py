
# ==================================================
# NOVA BANK
# File: login.py
# Description: Customer login and registration system.
# Project: Python Banking Management System
# ==================================================


# Import Tkinter to build the graphical user interface.
import tkinter as tk

# Import ttk to create modern-looking input fields.
from tkinter import ttk, messagebox, simpledialog

# Import regular expressions for email validation.
import re

# Import the Bank class to manage customer accounts.
from bank import Bank

# Import the Database class to store customer information permanently.
from database import Database

# Import BankAccount to restore saved customer accounts.
from bank_account import BankAccount


# ==================================================
# LOGIN WINDOW CLASS
# ==================================================

class LoginWindow:

    # --------------------------------------------------
    # INITIALIZE THE APPLICATION
    # --------------------------------------------------

    def __init__(self, root):

        # Store the main application window.
        self.root = root

        # Keep an in-memory cache for the current customer session.
        self.users = {}
        self.bank = Bank()
        # Connect the application to the SQLite database.
        self.database = Database()

        # Store the currently signed-in customer.
        self.current_user = None

        # Define the application colour scheme.
        self.bg_color = "#081426"
        self.card_color = "#12243B"
        self.input_color = "#172B45"
        self.blue_color = "#0284C7"
        self.cyan_color = "#38BDF8"
        self.text_color = "#FFFFFF"
        self.muted_color = "#94A3B8"

        # Configure the appearance of input fields.
        self.setup_styles()

        # Show the login page when the application starts.
        self.show_login()

    # ==================================================
    # CONFIGURE APPLICATION STYLES
    # ==================================================

    def setup_styles(self):
        """Configure the appearance of input fields."""

        # Create a ttk style object.
        style = ttk.Style()

        # Use the clam theme to allow custom colours.
        style.theme_use("clam")

        # Configure the NOVA BANK input field style.
        style.configure(
            "Nova.TEntry",
            padding=12,
            font=("Arial", 11),
            fieldbackground=self.input_color,
            foreground="white"
        )

    # ==================================================
    # CREATE MAIN APPLICATION WINDOW
    # ==================================================

    def create_window(self, width, height):
        """Configure the main application window."""

        # Set the application window title.
        self.root.title("NOVA BANK | Secure Banking")

        # Set the window dimensions.
        self.root.geometry(f"{width}x{height}")

        # Prevent the user from resizing the window.
        self.root.resizable(False, False)

        # Set the background colour.
        self.root.configure(bg=self.bg_color)

    # ==================================================
    # CREATE COMMON SCREEN LAYOUT
    # ==================================================

    def create_shell(self, card_width, card_height):
        """Create the main card used by each screen."""

        # Remove all widgets from the previous screen.
        for widget in self.root.winfo_children():
            widget.destroy()

        # Create the main card.
        self.card = tk.Frame(
            self.root,
            bg=self.card_color,
            width=card_width,
            height=card_height,
            highlightbackground="#1769AA",
            highlightthickness=1
        )

        # Place the card in the centre of the window.
        self.card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # Keep the card dimensions fixed.
        self.card.pack_propagate(False)

        # Display the NOVA BANK heading.
        tk.Label(
            self.card,
            text="✦ NOVA BANK",
            font=("Arial", 27, "bold"),
            fg=self.cyan_color,
            bg=self.card_color
        ).pack(pady=(25, 5))

        # Display the bank slogan.
        tk.Label(
            self.card,
            text="SECURE TODAY. PROSPER TOMORROW.",
            font=("Arial", 9, "bold"),
            fg=self.muted_color,
            bg=self.card_color
        ).pack(pady=(0, 20))

        # Create an area for login or registration content.
        self.form_area = tk.Frame(
            self.card,
            bg=self.card_color
        )

        # Allow the form area to use the available space.
        self.form_area.pack(
            fill="both",
            expand=True,
            padx=35
        )

        # Display the footer at the bottom of the card.
        tk.Label(
            self.card,
            text="NOVA BANK  |  Secure Banking Experience",
            font=("Arial", 9),
            fg="#64748B",
            bg=self.card_color
        ).pack(
            side="bottom",
            pady=15
        )

    # ==================================================
    # CREATE REUSABLE FORM LABEL
    # ==================================================

    def create_label(self, parent, text):
        """Create a consistent label for form fields."""

        return tk.Label(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            fg="#CBD5E1",
            bg=self.card_color,
            anchor="w"
        )

    # ==================================================
    # CREATE REUSABLE INPUT FIELD
    # ==================================================

    def create_entry(self, parent, show=None):
        """Create a consistent input field."""

        return ttk.Entry(
            parent,
            style="Nova.TEntry",
            show=show
        )

    # ==================================================
    # CREATE REUSABLE BUTTON
    # ==================================================

    def create_button(self, parent, text, command):
        """Create a professional action button."""

        return tk.Button(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            bg=self.blue_color,
            fg="white",
            activebackground="#0369A1",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=command,
            pady=11
        )

    # ==================================================
    # CREATE REUSABLE NAVIGATION LINK
    # ==================================================

    def create_link(self, parent, text, command):
        """Create a clickable navigation link."""

        # Create a label that looks like a link.
        link = tk.Label(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            fg=self.cyan_color,
            bg=self.card_color,
            cursor="hand2"
        )

        # Display the link.
        link.pack(pady=8)

        # Run the specified function when clicked.
        link.bind(
            "<Button-1>",
            lambda event: command()
        )

        return link

    # ==================================================
    # LOGIN SCREEN
    # ==================================================

    def show_login(self, message=""):
        """Display the customer login screen."""

        # Set the login window dimensions.
        self.create_window(900, 750)

        # Create the login card.
        self.create_shell(470, 590)

        # Display the welcome heading.
        tk.Label(
            self.form_area,
            text="Welcome Back",
            font=("Arial", 21, "bold"),
            fg="white",
            bg=self.card_color
        ).pack(pady=(10, 5))

        # Display a short instruction.
        tk.Label(
            self.form_area,
            text="Sign in to access your banking account",
            font=("Arial", 10),
            fg=self.muted_color,
            bg=self.card_color
        ).pack(pady=(0, 25))

        # Display the username label.
        self.create_label(
            self.form_area,
            "USERNAME"
        ).pack(fill="x")

        # Create the username input field.
        self.username_entry = self.create_entry(
            self.form_area
        )

        self.username_entry.pack(
            fill="x",
            pady=(6, 15)
        )

        # Display the password label.
        self.create_label(
            self.form_area,
            "PASSWORD"
        ).pack(fill="x")

        # Create the password input field.
        self.password_entry = self.create_entry(
            self.form_area,
            show="*"
        )

        self.password_entry.pack(
            fill="x",
            pady=(6, 15)
        )

        # Create a variable to control password visibility.
        self.show_password = tk.BooleanVar(value=False)

        # Add a checkbox to show or hide the password.
        tk.Checkbutton(
            self.form_area,
            text="Show password",
            variable=self.show_password,
            command=self.toggle_login_password,
            bg=self.card_color,
            fg="#CBD5E1",
            activebackground=self.card_color,
            activeforeground="white",
            selectcolor=self.card_color,
            font=("Arial", 9)
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        # Create the Sign In button.
        self.create_button(
            self.form_area,
            "SIGN IN",
            self.login
        ).pack(
            fill="x",
            pady=(5, 15)
        )

        # Add a link to open the registration screen.
        self.create_link(
            self.form_area,
            "New to NOVA BANK? Create New Account",
            self.show_register
        )

        # Display login success or error messages.
        self.login_message = tk.Label(
            self.form_area,
            text=message,
            font=("Arial", 9),
            fg="#4ADE80" if message else "#F87171",
            bg=self.card_color,
            wraplength=350
        )

        self.login_message.pack(pady=5)

        # Place the cursor in the username field.
        self.username_entry.focus_set()

    # ==================================================
    # SHOW OR HIDE LOGIN PASSWORD
    # ==================================================

    def toggle_login_password(self):
        """Show or hide the login password."""

        # Check whether the checkbox is selected.
        if self.show_password.get():

            # Display the password as normal text.
            self.password_entry.config(show="")

        else:

            # Hide the password using asterisks.
            self.password_entry.config(show="*")

    # ==================================================
    # REGISTRATION SCREEN
    # ==================================================

    def show_register(self):
        """Display the new customer registration screen."""

        # Set a taller registration window.
        self.create_window(1000, 800)

        # Create a taller card while keeping its width unchanged.
        self.create_shell(790, 720)

        # Display the registration heading.
        tk.Label(
            self.form_area,
            text="Create New Account",
            font=("Arial", 23, "bold"),
            fg="white",
            bg=self.card_color
        ).pack(pady=(5, 3))

        # Display the registration instructions.
        tk.Label(
            self.form_area,
            text="Please fill in your personal details to register.",
            font=("Arial", 10),
            fg=self.muted_color,
            bg=self.card_color
        ).pack(pady=(0, 12))

        # Create a frame to organise registration fields.
        form_frame = tk.Frame(
            self.form_area,
            bg=self.card_color
        )

        form_frame.pack(
            fill="x",
            padx=12
        )

        # --------------------------------------------------
        # HELPER FUNCTION FOR REGISTRATION FORM ROWS
        # --------------------------------------------------

        def add_form_row(row, label_text, placeholder, show=None):

            # Create the label for the current field.
            label = self.create_label(
                form_frame,
                label_text
            )

            # Position the label in the first column.
            label.grid(
                row=row,
                column=0,
                sticky="w",
                padx=(5, 20),
                pady=4
            )

            # Create the input field.
            entry = self.create_entry(
                form_frame,
                show=show
            )

            # Position the input field in the second column.
            entry.grid(
                row=row,
                column=1,
                sticky="ew",
                pady=4
            )

            # Insert placeholder text.
            entry.insert(0, placeholder)

            # Use a muted colour for the placeholder.
            entry.config(foreground="#94A3B8")

            # Remove the placeholder when the customer clicks.
            def clear_placeholder(event):

                if entry.get() == placeholder:
                    entry.delete(0, tk.END)
                    entry.config(foreground="white")

            # Restore the placeholder if the field is empty.
            def restore_placeholder(event):

                if not entry.get():
                    entry.insert(0, placeholder)
                    entry.config(foreground="#94A3B8")

            # Connect placeholder functions to focus events.
            entry.bind("<FocusIn>", clear_placeholder)
            entry.bind("<FocusOut>", restore_placeholder)

            # Return the input field for later use.
            return entry

        # Allow the input column to expand.
        form_frame.grid_columnconfigure(
            1,
            weight=1
        )

        # Create the first name field.
        self.first_name_entry = add_form_row(
            0,
            "FIRST NAME",
            "Enter your first name"
        )

        # Create the last name field.
        self.last_name_entry = add_form_row(
            1,
            "LAST NAME",
            "Enter your last name"
        )

        # Create the email address field.
        self.email_entry = add_form_row(
            2,
            "EMAIL ADDRESS",
            "Enter your email address"
        )

        # Create the username field.
        self.new_username_entry = add_form_row(
            3,
            "USERNAME",
            "Choose a username"
        )

        # Create the password field.
        self.new_password_entry = add_form_row(
            4,
            "PASSWORD",
            "Create a password",
            show="*"
        )

        # Create the confirm password field.
        self.confirm_password_entry = add_form_row(
            5,
            "CONFIRM PASSWORD",
            "Confirm your password",
            show="*"
        )

        # Create a variable to control password visibility.
        self.show_register_password = tk.BooleanVar(
            value=False
        )

        # Add a checkbox to show or hide both passwords.
        tk.Checkbutton(
            self.form_area,
            text="Show password",
            variable=self.show_register_password,
            command=self.toggle_register_password,
            bg=self.card_color,
            fg="#CBD5E1",
            activebackground=self.card_color,
            activeforeground="white",
            selectcolor=self.card_color,
            font=("Arial", 10)
        ).pack(
            anchor="w",
            padx=20,
            pady=5
        )

        # Create the registration button.
        self.create_button(
            self.form_area,
            "CREATE ACCOUNT",
            self.register
        ).pack(
            fill="x",
            padx=12,
            pady=(5, 8)
        )

        # --------------------------------------------------
        # BACK TO LOGIN NAVIGATION
        # --------------------------------------------------

        # Create a separate frame for the navigation link.
        navigation_frame = tk.Frame(
            self.form_area,
            bg=self.card_color
        )

        # Display the navigation frame below the button.
        navigation_frame.pack(
            fill="x",
            pady=(5, 10)
        )

        # Create the Back to Login link.
        back_link = tk.Label(
            navigation_frame,
            text="Already have an account?  Back to Login",
            font=("Arial", 11, "bold"),
            fg=self.cyan_color,
            bg=self.card_color,
            cursor="hand2"
        )

        # Position the link in the centre.
        back_link.pack(pady=5)

        # Return to the login screen when the link is clicked.
        back_link.bind(
            "<Button-1>",
            lambda event: self.show_login()
        )

        # Display registration validation messages.
        self.register_message = tk.Label(
            self.form_area,
            text="",
            font=("Arial", 9),
            fg="#F87171",
            bg=self.card_color
        )

        self.register_message.pack(pady=2)

    # ==================================================
    # SHOW OR HIDE REGISTRATION PASSWORDS
    # ==================================================

    def toggle_register_password(self):
        """Show or hide both registration password fields."""

        # Check whether Show Password is selected.
        if self.show_register_password.get():

            # Display both passwords as normal text.
            self.new_password_entry.config(show="")
            self.confirm_password_entry.config(show="")

        else:

            # Hide both passwords.
            self.new_password_entry.config(show="*")
            self.confirm_password_entry.config(show="*")

    # ==================================================
    # GET INPUT WITHOUT PLACEHOLDER TEXT
    # ==================================================

    def get_entry_value(self, entry, placeholder):
        """Return the actual input value without its placeholder."""

        # Read the input and remove spaces from the ends.
        value = entry.get().strip()

        # Return an empty string if the placeholder is present.
        if value == placeholder:
            return ""

        # Return the customer's actual input.
        return value

    # ==================================================
    # REGISTER NEW CUSTOMER
    # ==================================================

    def register(self):
        """Validate registration details and create a customer."""

        # Read the first name.
        first_name = self.get_entry_value(
            self.first_name_entry,
            "Enter your first name"
        )

        # Read the last name.
        last_name = self.get_entry_value(
            self.last_name_entry,
            "Enter your last name"
        )

        # Read the email address.
        email = self.get_entry_value(
            self.email_entry,
            "Enter your email address"
        )

        # Read the chosen username.
        username = self.get_entry_value(
            self.new_username_entry,
            "Choose a username"
        )

        # Read the password.
        password = self.get_entry_value(
            self.new_password_entry,
            "Create a password"
        )

        # Read the password confirmation.
        confirm_password = self.get_entry_value(
            self.confirm_password_entry,
            "Confirm your password"
        )

        # --------------------------------------------------
        # VALIDATION 1: CHECK REQUIRED FIELDS
        # --------------------------------------------------

        # Make sure all registration fields are completed.
        if not all([
            first_name,
            last_name,
            email,
            username,
            password,
            confirm_password
        ]):

            # Display an error if any field is empty.
            self.register_message.config(
                text="Please complete all fields.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # VALIDATION 2: CHECK EMAIL FORMAT
        # --------------------------------------------------

        # Define a basic email validation pattern.
        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        # Check whether the email address is valid.
        if not re.match(email_pattern, email):

            self.register_message.config(
                text="Please enter a valid email address.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # VALIDATION 3: CHECK USERNAME AVAILABILITY
        # --------------------------------------------------

        # Prevent customers from using an existing username.
        if self.database.username_exists(username):

            self.register_message.config(
                text="This username is already registered.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # VALIDATION 4: CHECK PASSWORD LENGTH
        # --------------------------------------------------

        # Require a password of at least 8 characters.
        if len(password) < 8:

            self.register_message.config(
                text="Password must contain at least 8 characters.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # VALIDATION 5: CONFIRM PASSWORD
        # --------------------------------------------------

        # Check whether both password fields match.
        if password != confirm_password:

            self.register_message.config(
                text="Passwords do not match.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # SAVE CUSTOMER DETAILS
        # --------------------------------------------------

        # Save the new customer's details in the SQLite database.
        registration_successful = self.database.register_user(
            first_name,
            last_name,
            email,
            username,
            password
        )

        # Check whether the registration was successful.
        if not registration_successful:

            self.register_message.config(
                text="This username or email is already registered.",
                fg="#F87171"
            )
            return

        # Return to the login screen after successful registration.
        self.show_login(
            "Account created successfully! Please sign in."
        )

        # Automatically fill in the new username.
        self.username_entry.insert(0, username)

    # ==================================================
    # CUSTOMER LOGIN
    # ==================================================

    def login(self):
        """Check the customer's username and password."""

        # Read the entered username.
        username = self.username_entry.get().strip()

        # Read the entered password.
        password = self.password_entry.get()

        # --------------------------------------------------
        # VALIDATION 1: CHECK LOGIN FIELDS
        # --------------------------------------------------

        # Make sure both fields contain information.
        if not username or not password:

            self.login_message.config(
                text="Please enter username and password.",
                fg="#F87171"
            )
            return

        # --------------------------------------------------
        # VALIDATION 2: CHECK CUSTOMER DETAILS
        # --------------------------------------------------

        # Find the registered customer using the username.
        user = self.database.authenticate_user(username, password)

        # Compare the entered password with the stored password.
        if user:

            # Store the signed-in customer.
            self.current_user = user

            # Load the customer's previously saved bank accounts.
            self.load_customer_accounts(user)

            # Open the customer dashboard after successful login.
            self.show_dashboard(user)

        else:

            # Display an error for incorrect login details.
            self.login_message.config(
                text="Invalid username or password.",
                fg="#F87171"
            )

    # ==================================================
    # LOAD CUSTOMER BANK ACCOUNTS
    # ==================================================

    def load_customer_accounts(self, user):
        """Restore the customer's saved accounts from the database."""

        # Clear the current account list.
        user["accounts"] = []

        # Clear the bank's current account collection.
        self.bank.accounts = {}

        # Load all accounts belonging to this customer.
        saved_accounts = self.database.get_accounts(user["id"])

        # Recreate each BankAccount object.
        for account_data in saved_accounts:
            account = BankAccount(
                account_data["account_number"],
                account_data["account_holder"],
                account_data["balance"]
            )

            # Restore the transaction history.
            account.transactions = account_data["transactions"]

            # Add the account to the customer's account list.
            user["accounts"].append(account)

            # Add the account to the bank's account collection.
            self.bank.accounts[account.account_number] = account

        # Update the next account number.
        if self.bank.accounts:
            self.bank.next_account_number = max(self.bank.accounts) + 1


    # ==================================================
    # CUSTOMER DASHBOARD
    # ==================================================

    def show_dashboard(self, user):
        """Display the NOVA BANK customer dashboard."""

        # Set the dashboard window dimensions.
        self.create_window(1200, 800)

        # Remove all widgets from the previous screen.
        for widget in self.root.winfo_children():
            widget.destroy()

        # --------------------------------------------------
        # MAIN DASHBOARD LAYOUT
        # --------------------------------------------------

        # Create the left navigation sidebar.
        sidebar = tk.Frame(
            self.root,
            bg="#101D35",
            width=280
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        
        # Create a container for the main dashboard content.
        main_container = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        main_container.pack(
            side="right",
            fill="both",
            expand=True
        )

        # Create a canvas to make the dashboard scrollable.
        dashboard_canvas = tk.Canvas(
            main_container,
            bg=self.bg_color,
            highlightthickness=0
        )

        dashboard_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Add a vertical scrollbar.
        scrollbar = ttk.Scrollbar(
            main_container,
            orient="vertical",
            command=dashboard_canvas.yview
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Connect the scrollbar to the dashboard canvas.
        dashboard_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        # Create the frame that holds all dashboard sections.
        main_area = tk.Frame(
            dashboard_canvas,
            bg=self.bg_color
        )

        # Place the dashboard frame inside the canvas.
        canvas_window = dashboard_canvas.create_window(
            (0, 0),
            window=main_area,
            anchor="nw"
        )

        # Update the scrolling area when content changes.
        main_area.bind(
            "<Configure>",
            lambda event: dashboard_canvas.configure(
                scrollregion=dashboard_canvas.bbox("all")
            )
        )

        # Keep the dashboard content as wide as the canvas.
        dashboard_canvas.bind(
            "<Configure>",
            lambda event: dashboard_canvas.itemconfigure(
                canvas_window,
                width=event.width
            )
        )


        # --------------------------------------------------
        # SIDEBAR BRANDING
        # --------------------------------------------------

        # Display the NOVA BANK name.
        tk.Label(
            sidebar,
            text="✦ NOVA BANK",
            font=("Arial", 22, "bold"),
            fg=self.cyan_color,
            bg="#101D35"
        ).pack(
            anchor="w",
            padx=22,
            pady=(35, 5)
        )

        # Display the banking section name.
        tk.Label(
            sidebar,
            text="PERSONAL BANKING",
            font=("Arial", 9, "bold"),
            fg=self.muted_color,
            bg="#101D35"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 35)
        )

        # --------------------------------------------------
        # SIDEBAR NAVIGATION
        # --------------------------------------------------

        # Create a reusable function for sidebar links.
        def create_sidebar_link(text, command):

            button = tk.Button(
                sidebar,
                text=text,
                font=("Arial", 11, "bold"),
                fg="#CBD5E1",
                bg="#101D35",
                activebackground="#1E3A5F",
                activeforeground="white",
                relief="flat",
                anchor="w",
                cursor="hand2",
                command=command,
                padx=25,
                pady=15
            )

            button.pack(fill="x", padx=10, pady=3)

            return button

        # Add the dashboard navigation link.
        create_sidebar_link(
            "▣  Dashboard",
            lambda: self.show_dashboard(user)
        )

        # Add the My Accounts navigation link.
        create_sidebar_link(
            "▤  My Accounts",
            lambda: self.show_accounts(user)
        )

        # Add the Transactions navigation link.
        create_sidebar_link(
            "↔  Transactions",
            lambda: self.show_transactions(user)
        )

        # Add the My Profile navigation link.
        create_sidebar_link(
            "♙  My Profile",
            lambda: self.show_profile(user)
        )

        # --------------------------------------------------
        # SIDEBAR FOOTER
        # --------------------------------------------------

        # Display the system status at the bottom.
        tk.Label(
            sidebar,
            text="● SYSTEM ONLINE",
            font=("Arial", 9, "bold"),
            fg="#4ADE80",
            bg="#101D35"
        ).pack(
            side="bottom",
            anchor="w",
            padx=25,
            pady=30
        )

        # --------------------------------------------------
        # MAIN CONTENT HEADER
        # --------------------------------------------------

        # Create the top header area.
        header = tk.Frame(
            main_area,
            bg=self.bg_color
        )

        header.pack(
            fill="x",
            padx=40,
            pady=(30, 10)
        )

        # Display the customer's welcome message.
        full_name = (
            f"{user['first_name'].title()} "
            f"{user['last_name'].title()}"
        )

        tk.Label(
            header,
            text=f"Welcome back, {full_name}!",
            font=("Arial", 23, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(side="left")

        # Create the Sign Out button.
        tk.Button(
            header,
            text="SIGN OUT",
            font=("Arial", 10, "bold"),
            bg=self.blue_color,
            fg="white",
            activebackground="#0369A1",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.sign_out,
            padx=20,
            pady=10
        ).pack(side="right")

        # Display a short dashboard description.
        tk.Label(
            main_area,
            text="Here is your personal banking overview.",
            font=("Arial", 11),
            fg=self.muted_color,
            bg=self.bg_color
        ).pack(
            anchor="w",
            padx=40,
            pady=(0, 25)
        )

    
        # --------------------------------------------------
        # ACCOUNT SUMMARY CARDS
        # --------------------------------------------------

        # Calculate the total balance across all customer accounts.
        total_balance = sum(
            account.balance for account in user["accounts"]
        )

        # Calculate the number of customer accounts.
        account_count = len(user["accounts"])

        # Create a frame to hold both summary cards.
        summary_frame = tk.Frame(
            main_area,
            bg=self.bg_color
        )

        summary_frame.pack(
            fill="x",
            padx=40,
            pady=5
        )

        # Give both cards equal space.
        summary_frame.grid_columnconfigure(0, weight=1)
        summary_frame.grid_columnconfigure(1, weight=1)

        # --------------------------------------------------
        # TOTAL ACCOUNTS CARD
        # --------------------------------------------------

        accounts_card = tk.Frame(
            summary_frame,
            bg="#0755A5",
            padx=20,
            pady=22
        )

        accounts_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        tk.Label(
            accounts_card,
            text="TOTAL ACCOUNTS",
            font=("Arial", 11, "bold"),
            fg="#D9E9FF",
            bg="#0755A5"
        ).pack(anchor="w")

        tk.Label(
            accounts_card,
            text=str(account_count),
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#0755A5"
        ).pack(anchor="w", pady=8)

        tk.Label(
            accounts_card,
            text="Your active bank accounts",
            font=("Arial", 10),
            fg="#D9E9FF",
            bg="#0755A5"
        ).pack(anchor="w")

        # --------------------------------------------------
        # TOTAL BALANCE CARD
        # --------------------------------------------------

        balance_card = tk.Frame(
            summary_frame,
            bg="#087F75",
            padx=20,
            pady=22
        )

        balance_card.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(10, 0)
        )

        tk.Label(
            balance_card,
            text="TOTAL ACCOUNT BALANCE",
            font=("Arial", 11, "bold"),
            fg="#D9FFF5",
            bg="#087F75"
        ).pack(anchor="w")

        tk.Label(
            balance_card,
            text=f"€{total_balance:,.2f}",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#087F75"
        ).pack(anchor="w", pady=8)

        tk.Label(
            balance_card,
            text="Combined balance of your accounts",
            font=("Arial", 10),
            fg="#D9FFF5",
            bg="#087F75"
        ).pack(anchor="w")

    
        # --------------------------------------------------
        # QUICK BANKING ACTIONS
        # --------------------------------------------------

        # Create a heading for the banking actions.
        tk.Label(
            main_area,
            text="QUICK ACTIONS",
            font=("Arial", 14, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(
            anchor="w",
            padx=40,
            pady=(25, 12)
        )

        # Create a frame to hold the action buttons.
        actions_frame = tk.Frame(
            main_area,
            bg=self.bg_color
        )

        actions_frame.pack(
            fill="x",
            padx=40
        )

        # Allow the action columns to share available space.
        for column in range(4):
            actions_frame.grid_columnconfigure(
                column,
                weight=1
            )

        # Define the available banking actions.
        actions = [
            ("＋ DEPOSIT", "Add money to your account",
             lambda: self.deposit_money(user)),

            ("↗ WITHDRAW", "Withdraw money",
             lambda: self.withdraw_money(user)),

            ("↔ TRANSACTIONS", "View account activity",
             lambda: self.show_transactions(user)),

            ("▤ MY ACCOUNTS", "Manage your accounts",
             lambda: self.show_accounts(user))
        ]

        # Create a card for each banking action.
        for column, (title, description, command) in enumerate(actions):
            # Create the action card.
            action_card = tk.Frame(
                actions_frame,
                bg=self.card_color,
                padx=12,
                pady=18
            )

            action_card.grid(
                row=0,
                column=column,
                sticky="nsew",
                padx=5
            )

            # Display the action title.
            tk.Label(
                action_card,
                text=title,
                font=("Arial", 10, "bold"),
                fg=self.cyan_color,
                bg=self.card_color
            ).pack(pady=(0, 8))

            # Display a short action description.
            tk.Label(
                action_card,
                text=description,
                font=("Arial", 9),
                fg=self.muted_color,
                bg=self.card_color,
                wraplength=130
            ).pack()

            # Create a button to perform the selected banking action.
            tk.Button(
                action_card,
                text="OPEN",
                font=("Arial", 9, "bold"),
                bg=self.blue_color,
                fg="white",
                activebackground="#0369A1",
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                command=command,
                padx=15,
                pady=6
            ).pack(pady=(12, 0))


    
    
        # --------------------------------------------------
        # ACCOUNT OVERVIEW AND RECENT TRANSACTIONS
        # --------------------------------------------------

        # Create a frame to display both sections side by side.
        lower_sections_frame = tk.Frame(
            main_area,
            bg=self.bg_color
        )

        lower_sections_frame.pack(
            fill="x",
            padx=40,
            pady=(30, 20)
        )

        # Create two equal columns.
        lower_sections_frame.grid_columnconfigure(0, weight=1)
        lower_sections_frame.grid_columnconfigure(1, weight=1)

        # --------------------------------------------------
        # ACCOUNT OVERVIEW COLUMN
        # --------------------------------------------------

        account_column = tk.Frame(
            lower_sections_frame,
            bg=self.bg_color
        )

        account_column.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 15)
        )

        tk.Label(
            account_column,
            text="ACCOUNT OVERVIEW",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.bg_color
        ).pack(anchor="w", pady=(0, 15))

        if user["accounts"]:

            for account in user["accounts"]:

                account_card = tk.Frame(
                    account_column,
                    bg="#172B49",
                    padx=18,
                    pady=16
                )

                account_card.pack(
                    fill="x",
                    pady=(0, 12)
                )

                tk.Label(
                    account_card,
                    text=f"Account #{account.account_number}",
                    font=("Arial", 11, "bold"),
                    fg=self.text_color,
                    bg="#172B49"
                ).pack(anchor="w")

                tk.Label(
                    account_card,
                    text=account.account_holder,
                    font=("Arial", 10),
                    fg=self.muted_color,
                    bg="#172B49"
                ).pack(anchor="w", pady=(5, 8))

                tk.Label(
                    account_card,
                    text=f"€{account.balance:,.2f}",
                    font=("Arial", 16, "bold"),
                    fg="#36C98F",
                    bg="#172B49"
                ).pack(anchor="w")

        else:

            tk.Label(
                account_column,
                text="No bank accounts yet.",
                font=("Arial", 10),
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(anchor="w")

        # --------------------------------------------------
        # RECENT TRANSACTIONS COLUMN
        # --------------------------------------------------

        transaction_column = tk.Frame(
            lower_sections_frame,
            bg=self.bg_color
        )

        transaction_column.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(15, 0)
        )

        tk.Label(
            transaction_column,
            text="RECENT TRANSACTIONS",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.bg_color
        ).pack(anchor="w", pady=(0, 15))

        recent_transactions = []

        for account in user["accounts"]:

            for transaction in account.transactions:

                recent_transactions.append(
                    (account.account_number, transaction)
                )

        # Sort transactions by date, newest first.
        recent_transactions.sort(
            key=lambda item: item[1].get("date", ""),
            reverse=True
        )

        # Display only the five most recent transactions.
        recent_transactions = recent_transactions[:5]

        if recent_transactions:

            for account_number, transaction in recent_transactions:

                transaction_card = tk.Frame(
                    transaction_column,
                    bg="#172B49",
                    padx=15,
                    pady=12
                )

                transaction_card.pack(
                    fill="x",
                    pady=(0, 10)
                )

                transaction_type = transaction["type"]
                amount = transaction["amount"]

                transaction_color = (
                    "#36C98F"
                    if transaction_type == "Deposit"
                    else "#FF7777"
                )

                tk.Label(
                    transaction_card,
                    text=transaction_type.upper(),
                    font=("Arial", 10, "bold"),
                    fg=transaction_color,
                    bg="#172B49"
                ).pack(anchor="w")

                tk.Label(
                    transaction_card,
                    text=f"Account #{account_number}",
                    font=("Arial", 9),
                    fg=self.muted_color,
                    bg="#172B49"
                ).pack(anchor="w", pady=(3, 3))

                tk.Label(
                    transaction_card,
                    text=f"€{amount:,.2f}",
                    font=("Arial", 13, "bold"),
                    fg=self.text_color,
                    bg="#172B49"
                ).pack(anchor="w")

                transaction_date = transaction.get("date", "")

                if transaction_date:

                    tk.Label(
                        transaction_card,
                        text=transaction_date,
                        font=("Arial", 8),
                        fg=self.muted_color,
                        bg="#172B49"
                    ).pack(anchor="w", pady=(4, 0))

        else:

            tk.Label(
                transaction_column,
                text="No transactions yet.",
                font=("Arial", 10),
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(anchor="w")

    # ==================================================
    # CREATE CUSTOMER BANK ACCOUNT
    # ==================================================

    def create_customer_account(self, user):
        """Create a new bank account for the signed-in customer."""

        # Get the customer's full name.
        full_name = f"{user['first_name']} {user['last_name']}"

        # Create and save a new bank account in the database.
        account_number = self.database.create_account(
            user["id"],
            full_name
        )

        # Create the BankAccount object using the saved account number.
        account = BankAccount(account_number, full_name)

        # Add the new account to this customer's account list.
        user["accounts"].append(account)

        # Add the account to the bank's account collection.
        self.bank.accounts[account_number] = account

        # Update the next available account number.
        self.bank.next_account_number = account_number + 1

        # Refresh the dashboard to display the new account.
        self.show_dashboard(user)


    # ==================================================
    # DEPOSIT MONEY
    # ==================================================

    def deposit_money(self, user, selected_account=None):
        """Deposit money into the customer's selected account."""

        # Check whether the customer has any accounts.
        if not user["accounts"]:
            messagebox.showwarning(
                "No Accounts",
                "Please open a bank account before making a deposit."
            )
            return

        # Use the selected account if one was provided.
        if selected_account is not None:
            account = selected_account

        else:
            # Ask the customer for the account number.
            account_number = simpledialog.askstring(
                "Deposit Money",
                "Enter your account number:"
            )

            if account_number is None:
                return

            # Find the selected account among this customer's accounts.
            account = next(
                (
                    acc for acc in user["accounts"]
                    if str(acc.account_number) == account_number.strip()
                ),
                None
            )

        if account is None:
            messagebox.showerror(
                "Account Not Found",
                "Please enter a valid account number."
            )
            return

        # Ask for the deposit amount.
        amount = simpledialog.askfloat(
            "Deposit Money",
            "Enter the amount to deposit (€):",
            minvalue=0.01
        )

        if amount is None:
            return

        # Perform the deposit.
        if account.deposit(amount):

            # Save the updated balance and transaction in the database.
            saved = self.database.save_transaction(
                user["id"],
                account.account_number,
                "Deposit",
                amount,
                account.balance
            )

            # Check whether the transaction was saved successfully.
            if not saved:
                messagebox.showerror(
                    "Database Error",
                    "Could not save the transaction."
                )

                # Restore the account information from the database.
                self.load_customer_accounts(user)
                self.show_dashboard(user)
                return

            # Display a success message.
            messagebox.showinfo(
                "Deposit Successful",
                f"€{amount:,.2f} deposited successfully."
            )

            # Refresh the dashboard with the updated balance.
            self.show_dashboard(user)

        else:
            messagebox.showerror(
                "Deposit Failed",
                "Please enter a valid deposit amount."
            )

        
    # ==================================================
    # WITHDRAW MONEY
    # ==================================================

    def withdraw_money(self, user, selected_account=None):
        """Withdraw money from the customer's selected account."""

        # Check whether the customer has any accounts.
        if not user["accounts"]:
            messagebox.showwarning(
                "No Accounts",
                "Please open a bank account before making a withdrawal."
            )
            return

        # Use the selected account if one was provided.
        if selected_account is not None:
            account = selected_account

        else:
            # Ask the customer for the account number.
            account_number = simpledialog.askstring(
                "Withdraw Money",
                "Enter your account number:"
            )

            if account_number is None:
                return

            # Find the selected account among this customer's accounts.
            account = next(
                (
                    acc for acc in user["accounts"]
                    if str(acc.account_number) == account_number.strip()
                ),
                None
            )

        if account is None:
            messagebox.showerror(
                "Account Not Found",
                "Please enter a valid account number."
            )
            return

        # Ask for the withdrawal amount.
        amount = simpledialog.askfloat(
            "Withdraw Money",
            "Enter the amount to withdraw (€):",
            minvalue=0.01
        )

        if amount is None:
            return

        # Perform the withdrawal.
        if account.withdraw(amount):

            # Save the updated balance and transaction in the database.
            saved = self.database.save_transaction(
                user["id"],
                account.account_number,
                "Withdrawal",
                amount,
                account.balance
            )

            # Check whether the transaction was saved successfully.
            if not saved:
                messagebox.showerror(
                    "Database Error",
                    "Could not save the transaction."
                )

                # Restore the account information from the database.
                self.load_customer_accounts(user)
                self.show_dashboard(user)
                return

            # Display a success message.
            messagebox.showinfo(
                "Withdrawal Successful",
                f"€{amount:,.2f} withdrawn successfully."
            )

            # Refresh the dashboard with the updated balance.
            self.show_dashboard(user)

        else:
            messagebox.showerror(
                "Withdrawal Failed",
                "Insufficient balance or invalid withdrawal amount."
            )


    def show_accounts(self, user):
        """Display all bank accounts belonging to the customer."""

        # Create the accounts window.
        window = tk.Toplevel(self.root)
        window.title("NOVA BANK - My Accounts")
        window.geometry("700x550")
        window.configure(bg=self.bg_color)

        # Display the heading.
        tk.Label(
            window,
            text="MY BANK ACCOUNTS",
            font=("Arial", 20, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(pady=20)

        # Create the scrollable content area.
        content_frame = tk.Frame(
            window,
            bg=self.bg_color
        )
        content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Create the canvas.
        canvas = tk.Canvas(
            content_frame,
            bg=self.bg_color,
            highlightthickness=0
        )
        canvas.pack(side="left", fill="both", expand=True)

        # Add the vertical scrollbar.
        scrollbar = ttk.Scrollbar(
            content_frame,
            orient="vertical",
            command=canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        # Create the frame for account cards.
        accounts_frame = tk.Frame(
            canvas,
            bg=self.bg_color
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=accounts_frame,
            anchor="nw"
        )

        # Update the scrolling area.
        def update_scroll_region(event):
            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        accounts_frame.bind(
            "<Configure>",
            update_scroll_region
        )

        # Adjust the account frame width.
        def update_canvas_width(event):
            canvas.itemconfigure(
                canvas_window,
                width=event.width
            )

        canvas.bind(
            "<Configure>",
            update_canvas_width
        )

        # Display the customer's accounts.
        if user["accounts"]:

            for account in user["accounts"]:

                account_card = tk.Frame(
                    accounts_frame,
                    bg=self.card_color,
                    padx=20,
                    pady=15
                )

                account_card.pack(
                    fill="x",
                    padx=10,
                    pady=8
                )

                tk.Label(
                    account_card,
                    text=f"Account Number: {account.account_number}",
                    font=("Arial", 11, "bold"),
                    fg=self.cyan_color,
                    bg=self.card_color
                ).pack(anchor="w")

                tk.Label(
                    account_card,
                    text=f"Account Holder: {account.account_holder}",
                    fg="white",
                    bg=self.card_color
                ).pack(anchor="w", pady=5)

                tk.Label(
                    account_card,
                    text=f"Balance: €{account.balance:,.2f}",
                    font=("Arial", 11, "bold"),
                    fg="#4ADE80",
                    bg=self.card_color
                ).pack(anchor="w")

                # Create a frame for account actions.
                action_frame = tk.Frame(
                    account_card,
                    bg=self.card_color
                )
                action_frame.pack(anchor="w", pady=(15, 0))

                # Add the Deposit Money button.
                tk.Button(
                    action_frame,
                    text="DEPOSIT MONEY",
                    font=("Arial", 9, "bold"),
                    bg=self.blue_color,
                    fg="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda acc=account: self.deposit_money(user, acc),
                    padx=15,
                    pady=9
                ).pack(side="left", padx=(0, 10))

                # Add the Withdraw Money button.
                tk.Button(
                    action_frame,
                    text="WITHDRAW MONEY",
                    font=("Arial", 9, "bold"),
                    bg="#334155",
                    fg="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda acc=account: self.withdraw_money(user, acc),
                    padx=15,
                    pady=9
                ).pack(side="left")

                # Add the Transfer Money button.
                tk.Button(
                    action_frame,
                    text="TRANSFER MONEY",
                    font=("Arial", 9, "bold"),
                    bg="#7C3AED",
                    fg="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda acc=account: self.transfer_money(
                        user, acc, window
                    ),
                    padx=15,
                    pady=9
                ).pack(side="left", padx=(10, 0))# Add the Transfer Money button.

        else:

            tk.Label(
                accounts_frame,
                text="You do not have any bank accounts yet.",
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(pady=20)

        # Enable scrolling with the mouse wheel.
        def scroll_accounts(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind(
            "<MouseWheel>",
            scroll_accounts
        )

        # Create a function to open a new account.
        def open_new_account():
            window.destroy()
            self.create_customer_account(user)

        # Add the Open New Account button.
        tk.Button(
            window,
            text="+ OPEN NEW ACCOUNT",
            font=("Arial", 10, "bold"),
            bg=self.blue_color,
            fg="white",
            relief="flat",
            cursor="hand2",
            command=open_new_account,
            padx=20,
            pady=12
        ).pack(pady=15)

    
    # ==================================================
    # TRANSACTION HISTORY
    # ==================================================

    def show_transactions(self, user):
        """Display the customer's transaction history."""

        # Create the transaction history window.
        window = tk.Toplevel(self.root)
        window.title("NOVA BANK - Transactions")
        window.geometry("850x600")
        window.configure(bg=self.bg_color)

        # Display the page heading.
        tk.Label(
            window,
            text="TRANSACTION HISTORY",
            font=("Arial", 22, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(pady=(20, 8))

        # Display a short description.
        tk.Label(
            window,
            text="View all your deposits and withdrawals.",
            font=("Arial", 10),
            fg=self.muted_color,
            bg=self.bg_color
        ).pack(pady=(0, 15))

        # Create the scrollable content area.
        content_frame = tk.Frame(
            window,
            bg=self.bg_color
        )
        content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Create the canvas.
        canvas = tk.Canvas(
            content_frame,
            bg=self.bg_color,
            highlightthickness=0
        )
        canvas.pack(side="left", fill="both", expand=True)

        # Add the vertical scrollbar.
        scrollbar = ttk.Scrollbar(
            content_frame,
            orient="vertical",
            command=canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        # Create the frame for transaction cards.
        transaction_frame = tk.Frame(
            canvas,
            bg=self.bg_color
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=transaction_frame,
            anchor="nw"
        )

        # Update the scrolling area.
        def update_scroll_region(event):
            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        transaction_frame.bind(
            "<Configure>",
            update_scroll_region
        )

        # Adjust the transaction frame width.
        def update_canvas_width(event):
            canvas.itemconfigure(
                canvas_window,
                width=event.width
            )

        canvas.bind(
            "<Configure>",
            update_canvas_width
        )

        # Collect transactions from all customer accounts.
        transactions = []

        for account in user["accounts"]:
            for transaction in account.transactions:
                transactions.append(
                    (account.account_number, transaction)
                )

        # Sort transactions by date, newest first.
        transactions.sort(
            key=lambda item: item[1].get("date", ""),
            reverse=True
)

        if transactions:

            for account_number, transaction in transactions:

                # Set a different colour for deposits and withdrawals.
                if transaction["type"] == "Deposit":
                    transaction_color = "#4ADE80"
                else:
                    transaction_color = "#F87171"

                # Create a transaction card.
                transaction_card = tk.Frame(
                    transaction_frame,
                    bg=self.card_color,
                    padx=20,
                    pady=15
                )
                transaction_card.pack(
                    fill="x",
                    padx=10,
                    pady=7
                )

                # Display transaction type and amount.
                tk.Label(
                    transaction_card,
                    text=(
                        f"{transaction['type'].upper()}  |  "
                        f"€{transaction['amount']:,.2f}"
                    ),
                    font=("Arial", 12, "bold"),
                    fg=transaction_color,
                    bg=self.card_color
                ).pack(anchor="w")

                # Display account number and balance.
                tk.Label(
                    transaction_card,
                    text=(
                        f"Account Number: {account_number}\n"
                        f"Balance after transaction: "
                        f"€{transaction['balance']:,.2f}"
                    ),
                    font=("Arial", 10),
                    fg="white",
                    bg=self.card_color,
                    justify="left"
                ).pack(anchor="w", pady=8)

                # Display transaction date and time.
                transaction_date = transaction.get(
                    "date",
                    "Date unavailable"
                )

                tk.Label(
                    transaction_card,
                    text=f"Date: {transaction_date}",
                    font=("Arial", 9),
                    fg=self.muted_color,
                    bg=self.card_color
                ).pack(anchor="w")

        else:
            tk.Label(
                transaction_frame,
                text="No transactions available yet.",
                font=("Arial", 11),
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(pady=30)

        # Enable scrolling with the mouse wheel.
        def scroll_transactions(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind(
            "<MouseWheel>",
            scroll_transactions
        )
    # ==================================================
    # TRANSFER MONEY
    # ==================================================

    def transfer_money(self, user, source_account, accounts_window):
        """Transfer money from one customer account to another."""

        destination_account = simpledialog.askinteger(
            "Transfer Money",
            "Enter destination account number:",
            parent=accounts_window
        )

        if destination_account is None:
            return

        amount = simpledialog.askfloat(
            "Transfer Money",
            "Enter amount to transfer (€):",
            minvalue=0.01,
            parent=accounts_window
        )

        if amount is None:
            return

        success, message = self.database.transfer_money(
            user["id"],
            source_account.account_number,
            destination_account,
            amount
        )

        if not success:
            messagebox.showerror(
                "Transfer Failed",
                message,
                parent=accounts_window
            )
            return

        self.load_customer_accounts(user)

        messagebox.showinfo(
            "Transfer Successful",
            f"€{amount:,.2f} transferred successfully.",
            parent=accounts_window
        )

        accounts_window.destroy()
        self.show_dashboard(user)
        self.show_accounts(user)


    
    # ==================================================
    # CUSTOMER PROFILE
    # ==================================================

    def show_profile(self, user):
        """Display the signed-in customer's profile."""

        # Create the profile window.
        window = tk.Toplevel(self.root)
        window.title("NOVA BANK - My Profile")
        window.geometry("550x450")
        window.configure(bg=self.bg_color)

        # Display the profile heading.
        tk.Label(
            window,
            text="MY PROFILE",
            font=("Arial", 20, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(pady=30)

        # Get the username from the signed-in customer's database record.
        username = user["username"]

        # Store the customer's profile information.
        profile_details = [
            ("First Name", user["first_name"]),
            ("Last Name", user["last_name"]),
            ("Username", username),
            ("Email Address", user["email"]),
            ("Number of Accounts", str(len(user["accounts"])))
        ]

        # Display each profile detail.
        for label, value in profile_details:

            tk.Label(
                window,
                text=f"{label}:  {value}",
                font=("Arial", 11),
                fg="white",
                bg=self.card_color,
                padx=20,
                pady=12
            ).pack(
                fill="x",
                padx=40,
                pady=5
            )
    # ==================================================
    # SIGN OUT
    # ==================================================

    def sign_out(self):
        """Sign out the current customer and return to login."""

        # Clear the current customer session.
        self.current_user = None

        # Return to the login screen.
        self.show_login()



if __name__ == "__main__":

    # Create the main Tkinter application window.
    root = tk.Tk()

    # Create the login application.
    app = LoginWindow(root)

    # Start the Tkinter event loop.
    root.mainloop()
