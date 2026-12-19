
# ==================================================
# NOVA BANK
# File: login.py
# Description: Customer login and registration system.
# Project: Python Banking Management System
# ==================================================


# Import Tkinter to build the graphical user interface.
import tkinter as tk

# Import ttk to create modern-looking input fields.
from tkinter import ttk

# Import regular expressions for email validation.
import re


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

        # Store customer information temporarily.
        # SQLite database storage will be added later.
        self.users[username] = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "password": password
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
        """Display the customer dashboard after successful login."""

        # Set the dashboard window dimensions.
        self.create_window(1000, 750)

        # Remove all widgets from the previous screen.
        for widget in self.root.winfo_children():
            widget.destroy()

        # --------------------------------------------------
        # TOP NAVIGATION BAR
        # --------------------------------------------------

        # Create the top navigation bar.
        header = tk.Frame(
            self.root,
            bg=self.card_color,
            height=85
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        # Display the bank name.
        tk.Label(
            header,
            text="✦ NOVA BANK",
            font=("Arial", 23, "bold"),
            fg=self.cyan_color,
            bg=self.card_color
        ).pack(
            side="left",
            padx=35,
            pady=20
        )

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
            command=self.show_login,
            padx=20,
            pady=10
        ).pack(
            side="right",
            padx=35
        )

        # --------------------------------------------------
        # WELCOME SECTION
        # --------------------------------------------------

        # Create the main dashboard content area.
        content = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        content.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=35
        )

        # Display a welcome message with the customer's name.
        full_name = f"{user['first_name']} {user['last_name']}"

        tk.Label(
            content,
            text=f"Welcome, {full_name}!",
            font=("Arial", 25, "bold"),
            fg="white",
            bg=self.bg_color
        ).pack(
            anchor="w",
            pady=(10, 5)
        )

        # Display a short dashboard description.
        tk.Label(
            content,
            text="Welcome to your NOVA BANK customer dashboard.",
            font=("Arial", 11),
            fg=self.muted_color,
            bg=self.bg_color
        ).pack(
            anchor="w",
            pady=(0, 30)
        )

        # --------------------------------------------------
        # ACCOUNT OVERVIEW CARD
        # --------------------------------------------------

        # Create a card for the customer's account overview.
        account_card = tk.Frame(
            content,
            bg=self.card_color,
            highlightbackground="#1769AA",
            highlightthickness=1
        )

        account_card.pack(
            fill="x",
            pady=10
        )

        # Display the account overview heading.
        tk.Label(
            account_card,
            text="ACCOUNT OVERVIEW",
            font=("Arial", 13, "bold"),
            fg=self.cyan_color,
            bg=self.card_color
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 15)
        )

        # Explain that the customer has not created a bank account yet.
        tk.Label(
            account_card,
            text="No bank account has been created yet.",
            font=("Arial", 15, "bold"),
            fg="white",
            bg=self.card_color
        ).pack(
            anchor="w",
            padx=25,
            pady=5
        )

        # Display information about the next development step.
        tk.Label(
            account_card,
            text="Your account details and balance will appear here "
                 "after you create a bank account.",
            font=("Arial", 10),
            fg=self.muted_color,
            bg=self.card_color,
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(5, 25)
        )

        # --------------------------------------------------
        # BANKING SERVICES INFORMATION
        # --------------------------------------------------

        # Create a section for future banking services.
        services_card = tk.Frame(
            content,
            bg=self.card_color
        )

        services_card.pack(
            fill="x",
            pady=20
        )

        # Display the services heading.
        tk.Label(
            services_card,
            text="YOUR BANKING SERVICES",
            font=("Arial", 13, "bold"),
            fg=self.cyan_color,
            bg=self.card_color
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 10)
        )

        # Explain which services will be added next.
        tk.Label(
            services_card,
            text="Account creation, deposits, withdrawals and "
                 "transaction history will be available here.",
            font=("Arial", 10),
            fg=self.muted_color,
            bg=self.card_color,
            wraplength=750,
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 20)
        )

        # --------------------------------------------------
        # DASHBOARD FOOTER
        # --------------------------------------------------

        # Display the dashboard footer.
        tk.Label(
            content,
            text="NOVA BANK  |  Secure Banking Experience",
            font=("Arial", 9),
            fg="#64748B",
            bg=self.bg_color
        ).pack(
            side="bottom",
            pady=15
        )


if __name__ == "__main__":

    # Create the main Tkinter application window.
    root = tk.Tk()

    # Create the login application.
    app = LoginWindow(root)

    # Start the Tkinter event loop.
    root.mainloop()
