import os
import subprocess
import tkinter as tk

BG, CARD, BORDER, FG, MUTED, ACCENT = "#0b0f17", "#131a26", "#263244", "#e6edf3", "#8b949e", "#58a6ff"

BIO_APP = r"C:\Users\samka\BioEvolution\KamaliBioEvolutionStudio.pyw"
PROTEIN_APP = r"C:\Users\samka\Documents\Protein Evolution\protein_evolution_3d.py"
PROTEIN_DIR = r"C:\Users\samka\Documents\Protein Evolution"


class KamaliEvolutionSuite:
    def __init__(self, root):
        self.root = root
        self.root.title("Kamali Evolution Suite — Unified Launcher")
        self.root.geometry("620x390")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        tk.Label(root, text="Kamali Evolution Suite", fg=ACCENT, bg=BG, font=("Segoe UI", 18, "bold")).pack(pady=(22, 4))
        tk.Label(root, text="Macro-Evolution & 3D Molecular Protein Folding Studio", fg=MUTED, bg=BG, font=("Segoe UI", 10)).pack(pady=(0, 18))

        cards = tk.Frame(root, bg=BG)
        cards.pack(fill="both", expand=True, padx=26, pady=(0, 14))

        # Card 1: Macro-Evolution Studio
        c1 = tk.Frame(cards, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        c1.pack(side="left", fill="both", expand=True, padx=(0, 8))
        tk.Label(c1, text="Macro-Evolution", fg="#60a5fa", bg=CARD, font=("Segoe UI", 12, "bold")).pack(pady=(18, 4))
        tk.Label(c1, text="Protocells & LUCA -> Homo sapiens\nBilingual Telemetry + Voiceover\nPersonalized Standing Finale", fg=MUTED, bg=CARD, font=("Segoe UI", 9), justify="center").pack(pady=(0, 16))
        tk.Button(c1, text="Launch Bio-Evolution", command=self.launch_bio, bg="#2563eb", fg="white", relief="flat", font=("Segoe UI", 9, "bold"), padx=14, pady=7, cursor="hand2").pack(pady=(0, 16))

        # Card 2: Protein Evolution 3D
        c2 = tk.Frame(cards, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        c2.pack(side="right", fill="both", expand=True, padx=(8, 0))
        tk.Label(c2, text="Molecular Folding 3D", fg="#34d399", bg=CARD, font=("Segoe UI", 12, "bold")).pack(pady=(18, 4))
        tk.Label(c2, text="DNA -> mRNA -> 3D Protein Fold\n50-Generation Fitness Optimization\nMilestone Voice Narration", fg=MUTED, bg=CARD, font=("Segoe UI", 9), justify="center").pack(pady=(0, 16))
        tk.Button(c2, text="Launch Protein 3D", command=self.launch_protein, bg="#059669", fg="white", relief="flat", font=("Segoe UI", 9, "bold"), padx=14, pady=7, cursor="hand2").pack(pady=(0, 16))

        # Launch Both button at bottom
        tk.Button(root, text="Launch Both Simulations Together", command=self.launch_both, bg=CARD, fg=ACCENT, relief="flat", font=("Segoe UI", 9, "bold"), padx=18, pady=7, cursor="hand2").pack(pady=(0, 18))

    def launch_bio(self):
        subprocess.Popen(["pythonw", BIO_APP], cwd=os.path.dirname(BIO_APP))

    def launch_protein(self):
        subprocess.Popen(["python", PROTEIN_APP], cwd=PROTEIN_DIR)

    def launch_both(self):
        self.launch_bio()
        self.launch_protein()


if __name__ == "__main__":
    root = tk.Tk()
    app = KamaliEvolutionSuite(root)
    root.mainloop()
