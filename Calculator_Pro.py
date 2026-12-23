import tkinter as tk
import json
from urllib.request import urlopen
import winsound

root = tk.Tk()
root.title("Calculator Pro")
root.geometry("480x760")
root.configure(bg="#000000")

BG = "#000000"
BTN = "#292929"
ORANGE = "#F36B21"
WHITE = "#FFFFFF"

# Heading
title = tk.Label(
    root,
    text="CALCULATOR PRO",
    font=("Segoe UI", 20, "bold"),
    bg=BG,
    fg=ORANGE
)
title.pack(pady=15)

# Content area
content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, side="bottom")

# History Storage
history_data = []

# Calculation function
def calculate(expression):
    try:
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")
        expression = expression.replace("%", "/100")

        allowed = set("0123456789+-*/.() ")

        if not expression or not all(ch in allowed for ch in expression):
            return "Error"

        result = eval(expression, {"__builtins__": None}, {})
        return str(result)

    except:
        return "Error"


# Open selected converter
def open_converter(name):

    for widget in content.winfo_children():
        widget.destroy()

    # Length Converter
    if name == "Length":

        units = {
            "Kilometer": 1000,
            "Meter": 1,
            "Centimeter": 0.01,
            "Millimeter": 0.001,
            "Mile": 1609.344,
            "Foot": 0.3048,
            "Inch": 0.0254
        }

        tk.Label(
            content,
            text="LENGTH CONVERTER",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        amount = tk.StringVar()
        from_unit = tk.StringVar(value="Meter")
        to_unit = tk.StringVar(value="Kilometer")

        tk.Label(
            content,
            text="Enter Value",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 12)
        ).pack(pady=5)

        entry = tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        )
        entry.pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content,
            text="From Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content,
            from_unit,
            *units.keys()
        ).pack()

        tk.Label(
            content,
            text="To Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content,
            to_unit,
            *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result: 0",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=30)

        def convert(*args):

            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"Result: {result:,.6g}"
                )

            except ValueError:
                result_label.config(text="Enter a valid number")

        amount.trace_add("write", convert)
        from_unit.trace_add("write", convert)
        to_unit.trace_add("write", convert)

        tk.Button(
            content,
            text="← Back",
            font=("Segoe UI", 12, "bold"),
            bg=ORANGE,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

    # WEIGHT CONVERTER
    elif name == "Weight":

        units = {
            "Kilogram": 1,
            "Gram": 0.001,
            "Milligram": 0.000001,
            "Pound": 0.45359237,
            "Ounce": 0.028349523125,
            "Tonne": 1000
        }

        tk.Label(
            content,
            text="WEIGHT CONVERTER",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        amount = tk.StringVar()
        from_unit = tk.StringVar(value="Kilogram")
        to_unit = tk.StringVar(value="Gram")

        tk.Label(
            content,
            text="Enter Weight",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 12)
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content,
            text="From Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content,
            text="To Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result: 0",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=30)

        def convert_weight(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"Result: {result:,.6g}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_weight)
        from_unit.trace_add("write", convert_weight)
        to_unit.trace_add("write", convert_weight)

        tk.Button(
            content,
            text="← Back",
            font=("Segoe UI", 12, "bold"),
            bg=ORANGE,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

    # AREA CONVERTER
    elif name == "Area":

        tk.Label(
            content,
            text="AREA CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        units = {
            "Square Kilometer": 1000000,
            "Square Meter": 1,
            "Square Centimeter": 0.0001,
            "Square Foot": 0.09290304,
            "Acre": 4046.8564224,
            "Hectare": 10000
        }

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(value="Square Meter")
        to_unit = tk.StringVar(value="Square Foot")

        tk.Label(
            content, text="Enter Amount",
            bg=BG, fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN, fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content, text="From Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content, text="To Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG, fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_area(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"{result:,.4f} {to_unit.get()}"
                )

            except ValueError:
                result_label.config(text="Enter a valid number")

        amount.trace_add("write", convert_area)
        from_unit.trace_add("write", convert_area)
        to_unit.trace_add("write", convert_area)

        convert_area()

        tk.Button(
            content,
            text="← Back",
            bg=BTN, fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)


    # VOLUME CONVERTER
    elif name == "Volume":

        tk.Label(
            content,
            text="VOLUME CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        units = {
            "Cubic Meter": 1000000,
            "Liter": 1000,
            "Milliliter": 1,
            "Cubic Centimeter": 1,
            "Cubic Foot": 28316.8466,
            "US Gallon": 3785.411784
        }

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(value="Liter")
        to_unit = tk.StringVar(value="Milliliter")

        tk.Label(
            content, text="Enter Amount",
            bg=BG, fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN, fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content, text="From Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content, text="To Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG, fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_volume(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"{result:,.4f} {to_unit.get()}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_volume)
        from_unit.trace_add("write", convert_volume)
        to_unit.trace_add("write", convert_volume)

        convert_volume()

        tk.Button(
            content,
            text="← Back",
            bg=BTN, fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)


    # SPEED CONVERTER
    elif name == "Speed":

        tk.Label(
            content,
            text="SPEED CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        # All values are in meters per second
        units = {
            "Meter/Second (m/s)": 1,
            "Kilometer/Hour (km/h)": 1 / 3.6,
            "Miles/Hour (mph)": 0.44704,
            "Knot": 0.514444,
            "Foot/Second (ft/s)": 0.3048
        }

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(
            value="Kilometer/Hour (km/h)"
        )
        to_unit = tk.StringVar(
            value="Meter/Second (m/s)"
        )

        tk.Label(
            content, text="Enter Amount",
            bg=BG, fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content, text="From Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content, text="To Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_speed(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"{result:,.4f} {to_unit.get()}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_speed)
        from_unit.trace_add("write", convert_speed)
        to_unit.trace_add("write", convert_speed)

        convert_speed()

        tk.Button(
            content,
            text="← Back",
            bg=BTN,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

    # PRESSURE CONVERTER
    elif name == "Pressure":

        tk.Label(
            content,
            text="PRESSURE CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        # All values are in Pascal
        units = {
            "Pascal (Pa)": 1,
            "Kilopascal (kPa)": 1000,
            "Bar": 100000,
            "PSI": 6894.757293,
            "Atmosphere (atm)": 101325,
            "mmHg": 133.322368
        }

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(value="Bar")
        to_unit = tk.StringVar(value="PSI")

        tk.Label(
            content, text="Enter Amount",
            bg=BG, fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content, text="From Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content, text="To Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_pressure(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"{result:,.4f} {to_unit.get()}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_pressure)
        from_unit.trace_add("write", convert_pressure)
        to_unit.trace_add("write", convert_pressure)

        convert_pressure()

        tk.Button(
            content,
            text="← Back",
            bg=BTN,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)


    # POWER CONVERTER
    elif name == "Power":

        tk.Label(
            content,
            text="POWER CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        # All values are in Watts
        units = {
            "Watt (W)": 1,
            "Kilowatt (kW)": 1000,
            "Megawatt (MW)": 1000000,
            "Milliwatt (mW)": 0.001,
            "Horsepower (hp)": 745.699872
        }

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(value="Kilowatt (kW)")
        to_unit = tk.StringVar(value="Watt (W)")

        tk.Label(
            content, text="Enter Amount",
            bg=BG, fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content, text="From Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units.keys()
        ).pack()

        tk.Label(
            content, text="To Unit",
            bg=BG, fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_power(*args):
            try:
                value = float(amount.get())

                result = (
                    value * units[from_unit.get()]
                    / units[to_unit.get()]
                )

                result_label.config(
                    text=f"{result:,.4f} {to_unit.get()}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_power)
        from_unit.trace_add("write", convert_power)
        to_unit.trace_add("write", convert_power)

        convert_power()

        tk.Button(
            content,
            text="← Back",
            bg=BTN,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)


    # NUMBER SYSTEM CONVERTER
    elif name == "Number System":

        tk.Label(
            content,
            text="NUMBER SYSTEM CONVERTER",
            font=("Segoe UI", 19, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        number = tk.StringVar(value="25")
        from_base = tk.StringVar(value="Decimal")
        to_base = tk.StringVar(value="Binary")

        bases = {
            "Binary": 2,
            "Octal": 8,
            "Decimal": 10,
            "Hexadecimal": 16
        }

        tk.Label(
            content,
            text="Enter Number",
            bg=BG,
            fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=number,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content,
            text="From System",
            bg=BG,
            fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_base, *bases.keys()
        ).pack()

        tk.Label(
            content,
            text="To System",
            bg=BG,
            fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_base, *bases.keys()
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_number(*args):
            try:
                value = int(
                    number.get().strip(),
                    bases[from_base.get()]
                )

                result = format(
                    value,
                    "b" if to_base.get() == "Binary"
                    else "o" if to_base.get() == "Octal"
                    else "d" if to_base.get() == "Decimal"
                    else "X"
                )

                result_label.config(text=result)

            except ValueError:
                result_label.config(
                    text="Invalid Number!"
                )

        number.trace_add("write", convert_number)
        from_base.trace_add("write", convert_number)
        to_base.trace_add("write", convert_number)

        convert_number()

        tk.Button(
            content,
            text="← Back",
            bg=BTN,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

            # TEMPERATURE CONVERTER
    elif name == "Temperature":

        tk.Label(
            content,
            text="TEMPERATURE CONVERTER",
            font=("Segoe UI", 20, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        amount = tk.StringVar()
        from_unit = tk.StringVar(value="Celsius")
        to_unit = tk.StringVar(value="Fahrenheit")

        units = ["Celsius", "Fahrenheit", "Kelvin"]

        tk.Label(
            content,
            text="Enter Temperature",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 12)
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content,
            text="From Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *units
        ).pack()

        tk.Label(
            content,
            text="To Unit",
            bg=BG,
            fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *units
        ).pack()

        result_label = tk.Label(
            content,
            text="Result: 0",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_temperature(*args):

            try:
                value = float(amount.get())

                # Convert to Celsius first
                if from_unit.get() == "Celsius":
                    celsius = value

                elif from_unit.get() == "Fahrenheit":
                    celsius = (value - 32) * 5 / 9

                else:
                    celsius = value - 273.15

                # Convert Celsius to target unit
                if to_unit.get() == "Celsius":
                    result = celsius

                elif to_unit.get() == "Fahrenheit":
                    result = (celsius * 9 / 5) + 32

                else:
                    result = celsius + 273.15

                result_label.config(
                    text=f"Result: {result:,.6g}"
                )

            except ValueError:
                result_label.config(
                    text="Enter a valid number"
                )

        amount.trace_add("write", convert_temperature)
        from_unit.trace_add("write", convert_temperature)
        to_unit.trace_add("write", convert_temperature)

        tk.Button(
            content,
            text="← Back",
            font=("Segoe UI", 12, "bold"),
            bg=ORANGE,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

    # CURRENCY CONVERTER
    elif name == "Currency":

        tk.Label(
            content,
            text="CURRENCY CONVERTER",
            font=("Segoe UI", 21, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        currencies = [
            "INR", "USD", "EUR", "GBP",
            "JPY", "AUD", "CAD", "CHF"
        ]

        amount = tk.StringVar(value="1")
        from_unit = tk.StringVar(value="USD")
        to_unit = tk.StringVar(value="INR")

        tk.Label(
            content,
            text="Enter Amount",
            bg=BG,
            fg=WHITE
        ).pack(pady=5)

        tk.Entry(
            content,
            textvariable=amount,
            font=("Segoe UI", 20),
            bg=BTN,
            fg=WHITE,
            insertbackground=WHITE,
            justify="center",
            relief="flat"
        ).pack(padx=30, fill="x", ipady=10)

        tk.Label(
            content,
            text="From Currency",
            bg=BG,
            fg=WHITE
        ).pack(pady=(20, 5))

        tk.OptionMenu(
            content, from_unit, *currencies
        ).pack()

        tk.Label(
            content,
            text="To Currency",
            bg=BG,
            fg=WHITE
        ).pack(pady=(15, 5))

        tk.OptionMenu(
            content, to_unit, *currencies
        ).pack()

        result_label = tk.Label(
            content,
            text="Result will appear here",
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=ORANGE
        )
        result_label.pack(pady=25)

        def convert_currency():

            try:
                value = float(amount.get())

                if value <= 0:
                    raise ValueError

                source = from_unit.get()
                target = to_unit.get()

                if source == target:
                    result = value

                else:
                    url = (
                        "https://api.frankfurter.dev/v1/latest"
                        f"?base={source}&symbols={target}"
                    )

                    with urlopen(url, timeout=10) as response:
                        data = json.loads(response.read())

                    rate = data["rates"][target]
                    result = value * rate

                result_label.config(
                    text=f"{result:,.2f} {target}"
                )

            except Exception:
                result_label.config(
                    text="Conversion failed. Check internet."
                )

        tk.Button(
            content,
            text="CONVERT",
            font=("Segoe UI", 13, "bold"),
            bg=ORANGE,
            fg=WHITE,
            relief="flat",
            command=convert_currency
        ).pack(pady=10, ipadx=25, ipady=8)

        tk.Button(
            content,
            text="← Back",
            bg=BTN,
            fg=WHITE,
            relief="flat",
            command=lambda: show_page("Converter")
        ).pack(pady=10)

    else:
        tk.Label(
            content,
            text=f"{name} Converter",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=50)

        tk.Label(
            content,
            text="Coming Soon!",
            bg=BG,
            fg=WHITE
        ).pack()
current_theme = "Dark"
decimal_precision = 2
button_sound = False

def play_button_sound():
    if button_sound:
     winsound.Beep(800, 50)

# SETTINGS VARIABLES
current_theme = "Dark"
decimal_precision = 2
button_sound = False


def play_button_sound():
    if button_sound:
        winsound.Beep(800, 50)


# MAIN PAGE FUNCTION
def show_page(page_name):

    global calculator_display

    if hasattr(root, "unbind_all"):
        root.unbind_all("<MouseWheel>")

    for widget in content.winfo_children():
        widget.destroy()

    # Reuse history result
    def reuse_result(result):
        show_page("Calculator")
        calculator_display.delete(0, tk.END)
        calculator_display.insert(0, result)

    # CALCULATOR PAGE
    if page_name == "Calculator":

        display = tk.Entry(
            content,
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE,
            insertbackground=WHITE,
            justify="right",
            bd=0
        )
        display.pack(fill="x", padx=15, pady=20, ipady=15)

        calculator_display = display

        def button_click(value):

            play_button_sound()

            if value == "AC":
                display.delete(0, tk.END)

            elif value == "⌫":
                current = display.get()
                display.delete(0, tk.END)
                display.insert(0, current[:-1])

            elif value == "=":

                expression = display.get()
                result = calculate(expression)

                if result != "Error":
                    try:
                        result = str(
                            round(float(result), decimal_precision)
                        )
                    except (ValueError, TypeError):
                        pass

                    history_data.append(
                        expression + " = " + result
                    )

                display.delete(0, tk.END)
                display.insert(0, result)

            else:
                display.insert(tk.END, value)

        buttons = [
            ["AC", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["(", "0", ")", "="]
        ]

        keypad = tk.Frame(content, bg=BG)
        keypad.pack(expand=True, fill="both", padx=10, pady=10)

        for r, row in enumerate(buttons):
            for c, value in enumerate(row):

                color = ORANGE if value == "=" else BTN

                btn = tk.Button(
                    keypad,
                    text=value,
                    font=("Segoe UI", 20, "bold"),
                    bg=color,
                    fg=WHITE,
                    activebackground=ORANGE,
                    activeforeground=WHITE,
                    relief="flat",
                    bd=0,
                    command=lambda v=value: button_click(v)
                )

                btn.grid(
                    row=r,
                    column=c,
                    padx=5,
                    pady=5,
                    sticky="nsew",
                    ipadx=5,
                    ipady=12
                )

        for i in range(4):
            keypad.grid_columnconfigure(i, weight=1)

        for i in range(5):
            keypad.grid_rowconfigure(i, weight=1)

    # HISTORY PAGE
    elif page_name == "History":

        tk.Label(
            content,
            text="CALCULATION HISTORY",
            font=("Segoe UI", 20, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=15)

        def clear_history():
            history_data.clear()
            show_page("History")

        tk.Button(
            content,
            text="Clear History",
            bg=ORANGE,
            fg=WHITE,
            command=clear_history
        ).pack(pady=10)

        if history_data:

            for item in reversed(history_data):

                result = item.rsplit(" = ", 1)[-1]

                tk.Button(
                    content,
                    text=item,
                    font=("Segoe UI", 14),
                    bg=BTN,
                    fg=WHITE,
                    activebackground=ORANGE,
                    activeforeground=WHITE,
                    command=lambda r=result: reuse_result(r)
                ).pack(pady=5, fill="x", padx=15)

        else:

            tk.Label(
                content,
                text="No calculation history yet",
                font=("Segoe UI", 13),
                bg=BG,
                fg=WHITE
            ).pack(pady=20)

    # CONVERTER PAGE
    elif page_name == "Converter":

        canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            content,
            orient="vertical",
            command=canvas.yview
        )

        scroll_frame = tk.Frame(canvas, bg=BG)

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=scroll_frame,
            anchor="nw",
            width=460
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        def on_mousewheel(event):
            if event.delta > 0:
                canvas.yview_scroll(-1, "units")
            elif event.delta < 0:
                canvas.yview_scroll(1, "units")
            return "break"

        canvas.bind_all("<MouseWheel>", on_mousewheel)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        tk.Label(
            scroll_frame,
            text="UNIT CONVERTER",
            font=("Segoe UI", 23, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=(25, 5))

        tk.Label(
            scroll_frame,
            text="Convert anything, effortlessly.",
            font=("Segoe UI", 11),
            bg=BG,
            fg="#A0A6B2"
        ).pack(pady=(0, 25))

        tk.Label(
            scroll_frame,
            text="POPULAR CONVERSIONS",
            font=("Segoe UI", 11, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(anchor="w", padx=20, pady=(5, 12))

        popular_frame = tk.Frame(scroll_frame, bg=BG)
        popular_frame.pack(fill="x", padx=15, pady=5)

        conversions = [
            ("📏", "Length"),
            ("⚖️", "Weight"),
            ("🌡️", "Temperature"),
            ("💱", "Currency")
        ]

        for icon, name in conversions:

            tk.Button(
                popular_frame,
                text=f"{icon}\n\n{name}\n↗",
                font=("Segoe UI", 13, "bold"),
                bg="#242A35",
                fg=WHITE,
                activebackground=ORANGE,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                height=4,
                command=lambda n=name: open_converter(n)
            ).pack(
                side="left",
                expand=True,
                fill="both",
                padx=5,
                pady=5
            )

        tk.Label(
            scroll_frame,
            text="ALL CATEGORIES",
            font=("Segoe UI", 11, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(anchor="w", padx=20, pady=(20, 10))

        other_conversions = [
            "Pressure",
            "Area",
            "Volume",
            "Speed",
            "Power",
            "Number System"
        ]

        for name in other_conversions:

            tk.Button(
                scroll_frame,
                text=f"  {name}                         ›",
                font=("Segoe UI", 12, "bold"),
                bg="#242A35",
                fg=WHITE,
                activebackground=ORANGE,
                activeforeground=WHITE,
                relief="flat",
                command=lambda n=name: open_converter(n)
            ).pack(fill="x", padx=20, pady=3, ipady=8)

    # SETTINGS PAGE
    elif page_name == "Settings":

        tk.Label(
            content,
            text="SETTINGS",
            font=("Segoe UI", 24, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=25)

        # APPEARANCE
        tk.Label(
            content,
            text="APPEARANCE",
            font=("Segoe UI", 13, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(anchor="w", padx=25, pady=(15, 5))

        theme_var = tk.StringVar(value=current_theme)

        def change_theme(*args):

            global BG, BTN, WHITE, current_theme

            current_theme = theme_var.get()

            if current_theme == "Light":
                BG = "#F2F2F2"
                BTN = "#DDDDDD"
                WHITE = "#111111"
            else:
                BG = "#000000"
                BTN = "#292929"
                WHITE = "#FFFFFF"

            root.configure(bg=BG)
            content.configure(bg=BG)
            title.configure(bg=BG, fg=ORANGE)

            show_page("Settings")

        theme_menu = tk.OptionMenu(
            content,
            theme_var,
            "Dark",
            "Light"
        )

        theme_menu.config(
            bg=BTN,
            fg=WHITE,
            font=("Segoe UI", 12)
        )
        theme_menu.pack(fill="x", padx=25)

        theme_var.trace_add("write", change_theme)

        # DECIMAL PRECISION
        tk.Label(
            content,
            text="DECIMAL PRECISION",
            font=("Segoe UI", 13, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(anchor="w", padx=25, pady=(20, 5))

        precision_var = tk.StringVar(
            value=str(decimal_precision)
        )

        def change_precision(*args):
            global decimal_precision
            decimal_precision = int(precision_var.get())

        precision_var.trace_add("write", change_precision)

        tk.OptionMenu(
            content,
            precision_var,
            "2",
            "4",
            "6"
        ).pack(fill="x", padx=25)

        # BUTTON SOUND
        sound_var = tk.BooleanVar(value=button_sound)

        def change_sound():
            global button_sound
            button_sound = sound_var.get()

        tk.Checkbutton(
            content,
            text="Button Sound",
            variable=sound_var,
            command=change_sound,
            bg=BG,
            fg=WHITE,
            selectcolor=BTN,
            activebackground=BG,
            activeforeground=ORANGE
        ).pack(anchor="w", padx=25, pady=20)

        # ABOUT
        tk.Label(
            content,
            text="ABOUT CALCULATOR PRO",
            font=("Segoe UI", 16, "bold"),
            bg=BG,
            fg=ORANGE
        ).pack(pady=(25, 10))

        tk.Label(
            content,
            text=(
                "Calculator Pro v1.0\n\n"
                "A smart calculator application\n"
                "developed using Python and Tkinter.\n\n"
                "FEATURES\n"
                "• Standard Calculator\n"
                "• Calculation History\n"
                "• 10 Unit Converters\n"
                "• Dark & Light Theme\n"
                "• Adjustable Decimal Precision\n"
                "• Button Sound\n\n"
                "Project: Internship Project 2\n"
                "Technology: Python + Tkinter"
            ),
            font=("Segoe UI", 11),
            bg=BG,
            fg=WHITE,
            justify="left"
        ).pack(anchor="w", padx=25, pady=5)    
# NAVIGATION
navigation = tk.Frame(root, bg="#202020")

navigation.pack(
    side="bottom",
    fill="x",
    padx=5,
    pady=5,
    before=content
)

navigation.configure(height=60)
navigation.pack_propagate(False)

for name in ["Calculator", "Converter", "History", "Settings"]:

    tk.Button(
        navigation,
        text=name,
        font=("Segoe UI", 10, "bold"),
        bg=ORANGE,
        fg=WHITE,
        activebackground="#FF8C42",
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        command=lambda n=name: show_page(n)
    ).pack(
        side="left",
        expand=True,
        fill="both",
        padx=3,
        pady=5
    )


# OPEN CALCULATOR
show_page("Calculator")

root.mainloop()