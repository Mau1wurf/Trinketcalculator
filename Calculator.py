import tkinter as tk
from tkinter import ttk

class TrinketCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Trinket Calculator")
        self.resizable(False, False)
        self._create_widgets()
        self.bind("<Escape>", lambda event: self.destroy())

    def _create_widgets(self):
        frame = ttk.Frame(self, padding=16)
        frame.grid(row=0, column=0, sticky="NSEW")

        # Linke Spalte
        labels_left = ["Cooldown 1:", "ZM/AP 2:", "Dauer:"]
        labels_right = ["Cooldown 3:", "ZM/AP 4:", "Dauer:"]
        self.entries = []

        for i, text in enumerate(labels_left):
            ttk.Label(frame, text=text).grid(row=i, column=0, sticky="W", pady=4)
            entry = ttk.Entry(frame, width=20)
            entry.grid(row=i, column=1, pady=4, padx=(0, 16))
            self.entries.append(entry)

        for i, text in enumerate(labels_right):
            ttk.Label(frame, text=text).grid(row=i, column=2, sticky="W", pady=4)
            entry = ttk.Entry(frame, width=20)
            entry.grid(row=i, column=3, pady=4)
            self.entries.append(entry)

        self.result_label = ttk.Label(frame, text="Ergebnis: ", font=(None, 11, "bold"))
        self.result_label.grid(row=3, column=0, columnspan=4, sticky="W", pady=(12, 4))

        button_frame = ttk.Frame(frame)
        button_frame.grid(row=4, column=0, columnspan=4, pady=(8, 0))

        calculate_button = ttk.Button(button_frame, text="Berechnen", command=self.calculate)
        calculate_button.grid(row=0, column=0, padx=(0, 8))

        clear_button = ttk.Button(button_frame, text="Zurücksetzen", command=self.reset_fields)
        clear_button.grid(row=0, column=1)

    def parse_time(self, time_str):
        time_str = time_str.strip().replace(',', '.')
        if ':' in time_str:
            parts = time_str.split(':')
            if len(parts) == 2:
                try:
                    minutes = int(parts[0])
                    seconds = float(parts[1])
                    return minutes * 60 + seconds
                except ValueError:
                    raise ValueError("Ungültiges Zeitformat")
            else:
                raise ValueError("Ungültiges Zeitformat")
        else:
            try:
                return float(time_str)
            except ValueError:
                raise ValueError("Ungültige Zahl")

    def calculate(self):
        try:
            # Gruppe 1
            icd1 = self.parse_time(self.entries[0].get().strip())
            wert1 = float(self.entries[1].get().strip().replace(',', '.'))
            dauer1 = self.parse_time(self.entries[2].get().strip())
            if icd1 == 0:
                self.result_label.config(text="Ergebnis: ICD 1 darf nicht 0 sein.")
                return
            durchschnitt1 = wert1 * dauer1 / icd1

            # Gruppe 2
            icd2 = self.parse_time(self.entries[3].get().strip())
            wert2 = float(self.entries[4].get().strip().replace(',', '.'))
            dauer2 = self.parse_time(self.entries[5].get().strip())
            if icd2 == 0:
                self.result_label.config(text="Ergebnis: ICD 2 darf nicht 0 sein.")
                return
            durchschnitt2 = wert2 * dauer2 / icd2

            gesamt = durchschnitt1 + durchschnitt2
            self.result_label.config(
                text=(
                    f"Ergebnis: Gruppe 1 = {durchschnitt1:.2f}, "
                    f"Gruppe 2 = {durchschnitt2:.2f}, Gesamt = {gesamt:.2f}"
                )
            )
        except ValueError:
            self.result_label.config(text="Ergebnis: Bitte gib gültige Werte ein.")

    def reset_fields(self):
        for entry in self.entries:
            entry.delete(0, tk.END)
        self.result_label.config(text="Ergebnis: ")

if __name__ == "__main__":
    app = TrinketCalculator()
    app.mainloop()

