import tkinter as tk
from tkinter import ttk

# ================= THEMES =================
LIGHT_THEME = {
    "bg": "#f5f5f5",
    "fg": "#000000",
    "btn_bg": "#222222",
    "btn_fg": "#ffffff"
}

DARK_THEME = {
    "bg": "#121212",
    "fg": "#ffffff",
    "btn_bg": "#ffffff",
    "btn_fg": "#000000"
}

current_theme = LIGHT_THEME

# ================= CONVERSION =================
def convert():
    animate_button(convert_btn)
    try:
        value = float(entry_value.get())
        category = category_var.get()
        f = from_var.get()
        t = to_var.get()

        if category == "Length":
            u = {
                "Meter": 1, "Kilometer": 1000, "Centimeter": 0.01,
                "Millimeter": 0.001, "Mile": 1609.34, "Foot": 0.3048
            }
            result = value * u[f] / u[t]

        elif category == "Weight":
            u = {
                "Kilogram": 1, "Gram": 0.001, "Milligram": 0.000001,
                "Pound": 0.453592, "Ton": 1000
            }
            result = value * u[f] / u[t]

        elif category == "Temperature":
            if f == "Celsius":
                c = value
            elif f == "Fahrenheit":
                c = (value - 32) * 5 / 9
            elif f == "Kelvin":
                c = value - 273.15
            else:
                c = (value - 491.67) * 5 / 9

            if t == "Celsius":
                result = c
            elif t == "Fahrenheit":
                result = (c * 9 / 5) + 32
            elif t == "Kelvin":
                result = c + 273.15
            else:
                result = (c + 273.15) * 9 / 5

        elif category == "Energy":
            u = {
                "Joule": 1, "Kilojoule": 1000,
                "Calorie": 4.184, "Kilocalorie": 4184,
                "Watt-hour": 3600
            }
            result = value * u[f] / u[t]

        elif category == "Frequency":
            u = {
                "Hertz": 1, "Kilohertz": 1e3,
                "Megahertz": 1e6, "Gigahertz": 1e9
            }
            result = value * u[f] / u[t]

        elif category == "Speed":
            u = {
                "m/s": 1, "km/h": 0.277778, "mph": 0.44704
            }
            result = value * u[f] / u[t]

        elif category == "Time":
            u = {
                "Second": 1, "Minute": 60,
                "Hour": 3600, "Day": 86400
            }
            result = value * u[f] / u[t]

        elif category == "Volume":
            u = {
                "Liter": 1, "Milliliter": 0.001,
                "Cubic meter": 1000, "Gallon": 3.78541
            }
            result = value * u[f] / u[t]

        # 🔹 8 DECIMAL PLACES HERE 🔹
        result_label.config(text=f"Result: {result:.8f}")

    except:
        result_label.config(text="Invalid Input")

# ================= UPDATE UNITS =================
def update_units(*args):
    units_map = {
        "Length": ["Meter","Kilometer","Centimeter","Millimeter","Mile","Foot"],
        "Weight": ["Kilogram","Gram","Milligram","Pound","Ton"],
        "Temperature": ["Celsius","Fahrenheit","Kelvin","Rankine"],
        "Energy": ["Joule","Kilojoule","Calorie","Kilocalorie","Watt-hour"],
        "Frequency": ["Hertz","Kilohertz","Megahertz","Gigahertz"],
        "Speed": ["m/s","km/h","mph"],
        "Time": ["Second","Minute","Hour","Day"],
        "Volume": ["Liter","Milliliter","Cubic meter","Gallon"]
    }

    units = units_map[category_var.get()]
    from_menu["values"] = units
    to_menu["values"] = units
    from_var.set(units[0])
    to_var.set(units[1])

# ================= THEME =================
def toggle_theme():
    global current_theme
    current_theme = DARK_THEME if current_theme == LIGHT_THEME else LIGHT_THEME
    apply_theme()

def apply_theme():
    root.configure(bg=current_theme["bg"])
    main_frame.configure(bg=current_theme["bg"])
    for w in main_frame.winfo_children():
        try:
            if isinstance(w, tk.Label):
                w.configure(bg=current_theme["bg"], fg=current_theme["fg"])
            elif isinstance(w, tk.Button):
                w.configure(bg=current_theme["btn_bg"], fg=current_theme["btn_fg"])
            elif isinstance(w, tk.Entry):
                w.configure(
                    bg="white" if current_theme == LIGHT_THEME else "#333333",
                    fg=current_theme["fg"],
                    insertbackground=current_theme["fg"]
                )
        except tk.TclError:
            # some widgets (ttk widgets) don't accept bg/fg options; skip them
            pass

# ================= ANIMATIONS =================
def fade_in(alpha=0):
    if alpha <= 1:
        root.attributes("-alpha", alpha)
        root.after(20, fade_in, alpha + 0.05)

def animate_button(btn):
    btn.config(width=18)
    root.after(120, lambda: btn.config(width=20))

# ================= GUI =================
root = tk.Tk()
root.title("Unit Converter")
root.state("zoomed")
root.attributes("-alpha", 0)

main_frame = tk.Frame(root)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(main_frame, text="UNIT CONVERTER", font=("Arial", 30, "bold")).pack(pady=30)

tk.Button(main_frame, text="🌙 Toggle Dark Mode", font=("Arial", 12),
          command=toggle_theme).pack(pady=10)

category_var = tk.StringVar(value="Length")
category_menu = ttk.Combobox(
    main_frame,
    textvariable=category_var,
    values=["Length","Weight","Temperature","Energy","Frequency","Speed","Time","Volume"],
    font=("Arial", 16),
    width=25,
    state="readonly"
)
category_menu.pack(pady=15)
category_menu.bind("<<ComboboxSelected>>", update_units)

entry_value = tk.Entry(main_frame, font=("Arial", 18), width=25, justify="center")
entry_value.pack(pady=20)

from_var = tk.StringVar()
to_var = tk.StringVar()

from_menu = ttk.Combobox(main_frame, textvariable=from_var,
                         font=("Arial", 16), width=25, state="readonly")
from_menu.pack(pady=10)

to_menu = ttk.Combobox(main_frame, textvariable=to_var,
                       font=("Arial", 16), width=25, state="readonly")
to_menu.pack(pady=10)

update_units()

convert_btn = tk.Button(main_frame, text="CONVERT",
                        font=("Arial", 16, "bold"),
                        width=20, height=2,
                        command=convert)
convert_btn.pack(pady=30)

result_label = tk.Label(main_frame, text="Result:", font=("Arial", 18))
result_label.pack(pady=20)

apply_theme()
fade_in()
root.mainloop()
