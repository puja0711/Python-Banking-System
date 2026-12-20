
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

        # Store registered customers temporarily.
        # We will connect this to an SQLite database later.
        self.users = {}
        self.bank = Bank()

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
        if username in self.users:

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

        # Store the new customer's details in the users dictionary.
        self.users[username] = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "password": password,
             
        # Store this customer's bank accounts.
            "accounts": []
            
        }

        # Return to the login screen after registration.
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
        user = self.users.get(username)

        # Compare the entered password with the stored password.
        if user and user["password"] == password:

            # Store the signed-in customer.
            self.current_user = user

            # Open the customer dashboard after successful login.
            self.show_dashboard(user)

        else:

            # Display an error for incorrect login details.
            self.login_message.config(
                text="Invalid username or password.",
                fg="#F87171"
            )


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
            width=250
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
        full_name = f"{user['first_name']} {user['last_name']}"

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
        # TOTAL ACCOUNT BALANCE
        # --------------------------------------------------

        # Calculate the total balance across all customer accounts.
        total_balance = sum(
            account.balance for account in user["accounts"]
        )

        # Create the total balance card.
        balance_card = tk.Frame(
            main_area,
            bg="#173C70",
            padx=25,
            pady=22
        )

        balance_card.pack(
            fill="x",
            padx=40,
            pady=5
        )

        # Display the balance card heading.
        tk.Label(
            balance_card,
            text="TOTAL ACCOUNT BALANCE",
            font=("Arial", 10, "bold"),
            fg="#D9E9FF",
            bg="#173C70"
        ).pack(anchor="w")

        # Display the actual total balance.
        tk.Label(
            balance_card,
            text=f"€{total_balance:,.2f}",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#173C70"
        ).pack(anchor="w", pady=8)

        # Display the number of customer accounts.
        account_count = len(user["accounts"])

        tk.Label(
            balance_card,
            text=f"Across {account_count} bank account(s)",
            font=("Arial", 10),
            fg="#D9E9FF",
            bg="#173C70"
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
        # ACCOUNT OVERVIEW
        # --------------------------------------------------

        # Create a heading for the customer's accounts.
        tk.Label(
            main_area,
            text="ACCOUNT OVERVIEW",
            font=("Arial", 14, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(
            anchor="w",
            padx=40,
            pady=(30, 12)
        )

        # Check whether the customer has any bank accounts.
        if user["accounts"]:

            # Display each customer's bank account.
            for account in user["accounts"]:

                # Create an account information card.
                account_card = tk.Frame(
                    main_area,
                    bg=self.card_color,
                    padx=20,
                    pady=15
                )

                account_card.pack(
                    fill="x",
                    padx=40,
                    pady=5
                )

                # Display the account number.
                tk.Label(
                    account_card,
                    text=f"Account Number: {account.account_number}",
                    font=("Arial", 11, "bold"),
                    fg=self.cyan_color,
                    bg=self.card_color
                ).pack(anchor="w")

                # Display the account holder.
                tk.Label(
                    account_card,
                    text=f"Account Holder: {account.account_holder}",
                    font=("Arial", 10),
                    fg="white",
                    bg=self.card_color
                ).pack(anchor="w", pady=5)

                # Display the current account balance.
                tk.Label(
                    account_card,
                    text=f"Available Balance: €{account.balance:,.2f}",
                    font=("Arial", 11, "bold"),
                    fg="#4ADE80",
                    bg=self.card_color
                ).pack(anchor="w")

        else:

            # Inform the customer that no accounts exist.
            tk.Label(
                main_area,
                text="You have not opened a bank account yet.",
                font=("Arial", 10),
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(
                anchor="w",
                padx=40
            )



        # --------------------------------------------------
        # RECENT TRANSACTIONS
        # --------------------------------------------------

        # Create a heading for recent transactions.
        tk.Label(
            main_area,
            text="RECENT TRANSACTIONS",
            font=("Arial", 14, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(
            anchor="w",
            padx=40,
            pady=(30, 12)
        )

        # Collect transactions from all customer accounts.
        recent_transactions = []

        for account in user["accounts"]:
            for transaction in account.transactions:
                recent_transactions.append(
                    (account.account_number, transaction)
                )

        # Display the most recent five transactions.
        recent_transactions = recent_transactions[-5:]
        recent_transactions.reverse()

        if recent_transactions:

            for account_number, transaction in recent_transactions:

                tk.Label(
                    main_area,
                    text=(
                        f"{transaction['type']}  |  "
                        f"Account: {account_number}  |  "
                        f"€{transaction['amount']:,.2f}  |  "
                        f"Balance: €{transaction['balance']:,.2f}"
                    ),
                    font=("Arial", 10),
                    fg="white",
                    bg=self.card_color,
                    padx=15,
                    pady=12
                ).pack(
                    fill="x",
                    padx=40,
                    pady=3
                )

        else:

            tk.Label(
                main_area,
                text="No transactions yet.",
                font=("Arial", 10),
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(
                anchor="w",
                padx=40
            )

    # ==================================================
    # CREATE CUSTOMER BANK ACCOUNT
    # ==================================================

    def create_customer_account(self, user):
        """Create a new bank account for the signed-in customer."""

        # Get the customer's full name.
        full_name = f"{user['first_name']} {user['last_name']}"

        # Create a new bank account through the Bank class.
        account = self.bank.create_account(full_name)

        # Add the new account to this customer's account list.
        user["accounts"].append(account)

        # Refresh the dashboard to display the new account.
        self.show_dashboard(user)


    # Sign out the current customer and return to the login screen.
    def sign_out(self):
        # Clear the currently logged-in customer.
        self.current_user = None

        # Return to the login screen.
        self.show_login()  


    # ==================================================
    # DEPOSIT MONEY
    # ==================================================

    def deposit_money(self, user):
        """Deposit money into the customer's selected account."""

        # Check whether the customer has any accounts.
        if not user["accounts"]:
            messagebox.showwarning(
                "No Accounts",
                "Please open a bank account before making a deposit."
            )
            return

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
            messagebox.showinfo(
                "Deposit Successful",
                f"€{amount:,.2f} deposited successfully."
            )

            # Refresh the dashboard with the updated balance.
            self.show_dashboard(user)

        else:
            messagebox.showerror(
                "Deposit Failed",
                "The deposit could not be completed."
            )


    # ==================================================
    # WITHDRAW MONEY
    # ==================================================

    def withdraw_money(self, user):
        """Withdraw money from the customer's selected account."""

        # Check whether the customer has any accounts.
        if not user["accounts"]:
            messagebox.showwarning(
                "No Accounts",
                "Please open a bank account before withdrawing money."
            )
            return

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

    # ==================================================
    # MY ACCOUNTS
    # ==================================================

    def show_accounts(self, user):
        """Display all bank accounts belonging to the customer."""

        # Create the accounts window.
        window = tk.Toplevel(self.root)
        window.title("NOVA BANK - My Accounts")
        window.geometry("650x500")
        window.configure(bg=self.bg_color)

        # Display the heading.
        tk.Label(
            window,
            text="MY BANK ACCOUNTS",
            font=("Arial", 20, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(pady=25)

        # Display the customer's accounts.
        if user["accounts"]:

            for account in user["accounts"]:

                account_card = tk.Frame(
                    window,
                    bg=self.card_color,
                    padx=20,
                    pady=15
                )

                account_card.pack(fill="x", padx=30, pady=8)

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

        else:
            tk.Label(
                window,
                text="You do not have any bank accounts yet.",
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(pady=20)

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
        ).pack(pady=25)   


    # ==================================================
    # TRANSACTION HISTORY
    # ==================================================

    def show_transactions(self, user):
        """Display the customer's transaction history."""

        # Create the transaction history window.
        window = tk.Toplevel(self.root)
        window.title("NOVA BANK - Transactions")
        window.geometry("750x550")
        window.configure(bg=self.bg_color)

        # Display the page heading.
        tk.Label(
            window,
            text="TRANSACTION HISTORY",
            font=("Arial", 20, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(pady=25)

        # Collect transactions from the customer's accounts.
        transactions = []

        for account in user["accounts"]:
            for transaction in account.transactions:
                transactions.append(
                    (account.account_number, transaction)
                )

        # Display newest transactions first.
        transactions.reverse()

        if transactions:
            for account_number, transaction in transactions:

                # Create a card for each transaction.
                transaction_card = tk.Frame(
                    window,
                    bg=self.card_color,
                    padx=15,
                    pady=12
                )
                transaction_card.pack(
                    fill="x",
                    padx=25,
                    pady=5
                )

                tk.Label(
                    transaction_card,
                    text=f"{transaction['type']} - €{transaction['amount']:,.2f}",
                    font=("Arial", 11, "bold"),
                    fg=self.cyan_color,
                    bg=self.card_color
                ).pack(anchor="w")

                tk.Label(
                    transaction_card,
                    text=(
                        f"Account: {account_number}  |  "
                        f"Balance after transaction: "
                        f"€{transaction['balance']:,.2f}"
                    ),
                    font=("Arial", 9),
                    fg="white",
                    bg=self.card_color
                ).pack(anchor="w", pady=5)

        else:
            tk.Label(
                window,
                text="No transactions available yet.",
                fg=self.muted_color,
                bg=self.bg_color
            ).pack(pady=20)

    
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

        # Find the username of the signed-in customer.
        username = next(
            (
                name for name, details in self.users.items()
                if details is user
            ),
            "Unknown"
        )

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



if __name__ == "__main__":

    # Create the main Tkinter application window.
    root = tk.Tk()

    # Create the login application.
    app = LoginWindow(root)

    # Start the Tkinter event loop.
    root.mainloop()
