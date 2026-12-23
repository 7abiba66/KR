import os, tkinter as tk
from tkinter import ttk
from pyswip import Prolog

prolog = Prolog()
prolog.consult(os.path.join(os.path.dirname(os.path.abspath(__file__)), "medical.pl"))
q = lambda s: list(prolog.query(s))
t = lambda x: x.decode() if isinstance(x, bytes) else str(x)

root = tk.Tk()
root.title("Medical Advisor")
ttk.Label(root, text="Select your symptoms:", font=("Arial", 12, "bold")).pack(pady=6)

box = ttk.Frame(root)
box.pack(padx=10)
checks = {}
for i, r in enumerate(q("known_symptom(S)")):
    name = t(r["S"])
    checks[name] = tk.BooleanVar()
    ttk.Checkbutton(box, text=name.replace("_", " "), variable=checks[name]).grid(row=i // 3, column=i % 3, sticky="w", padx=10, pady=2)

output = tk.Text(root, height=7, width=48, state="disabled")
output.pack(padx=10, pady=10)

def diagnose():
    q("reset")
    for name, var in checks.items():
        if var.get():
            q(f"add({name})")
    diseases = [t(d) for d in q("diagnose(Ds)")[0]["Ds"]]
    if diseases:
        text = "Possible diagnosis:\n" + "\n".join("  - " + d.replace("_", " ") for d in diseases)
    else:
        text = "No diagnosis matches these symptoms."
    text += "\n\n(Not real medical advice. See a doctor.)"
    output.config(state="normal"); output.delete("1.0", "end")
    output.insert("end", text); output.config(state="disabled")

ttk.Button(root, text="Diagnose", command=diagnose).pack(pady=(0, 10))
root.mainloop()