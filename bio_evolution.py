import os, sys, subprocess, threading, subprocess, threading
import math
import random
import tkinter as tk

try:
    from PIL import Image, ImageTk, ImageDraw
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

BG, CARD, BORDER, FG, MUTED, ACCENT = "#0b0f17", "#131a26", "#263244", "#e6edf3", "#8b949e", "#58a6ff"

STAGES = [
    {"branch": "1. Protocells & LUCA", "era": "Era 1: Prebiotic Protocells & LUCA (~4.0 - 3.8 Gya)", "o2": 0.1, "atp": 2.0, "genes": "0.5 Kb", "title": "Lipid Vesicles -> First Self-Replicating Cell (LUCA)", "desc": "Amphiphilic fatty acids form hollow lipid bilayers around catalytic RNA. Natural selection favors stable membranes and primitive glycolysis, giving rise to LUCA.", "fa": "Ã˜ÂªÃšÂ©Ã˜Â§Ã™â€¦Ã™â€ž Ã˜Â­Ã›Å’Ã˜Â§Ã˜Âª: Ã˜ÂªÃ˜Â¨Ã˜Â¯Ã›Å’Ã™â€ž Ã™Ë†Ã˜Â²Ã›Å’ÃšÂ©Ã™Ë†Ã™â€žÃ¢â‚¬Å’Ã™â€¡Ã˜Â§Ã›Å’ Ãšâ€ Ã˜Â±Ã˜Â¨Ã›Å’ Ã˜Â¨Ã™â€¡ Ã˜Â§Ã™Ë†Ã™â€žÃ›Å’Ã™â€  Ã˜Â³Ã™â€žÃ™Ë†Ã™â€ž Ã˜Â®Ã™Ë†Ã˜Â¯Ã™â€¡Ã™â€¦Ã˜Â§Ã™â€ Ã™â€ Ã˜Â¯Ã˜Â³Ã˜Â§Ã˜Â² (LUCA).", "color": "#38bdf8"},
    {"branch": "2. Prokaryotes & O2", "era": "Era 2: Prokaryotes & Great Oxidation (~3.5 - 2.4 Gya)", "o2": 12.0, "atp": 4.0, "genes": "4.6 Mb", "title": "Bacteria, Archaea & Oxygenic Photosynthesis", "desc": "Ancestral prokaryotes diverge into Bacteria and Archaea. Cyanobacteria evolve water-splitting photosynthesis, releasing free O2 that transforms Earth's atmosphere.", "fa": "Ã˜ÂµÃ˜Â¹Ã™Ë†Ã˜Â¯ Ã˜Â§ÃšÂ©Ã˜Â³Ã›Å’ÃšËœÃ™â€  Ã˜Â¬Ã™Ë†Ã›Å’ Ã˜Â²Ã™â€¦Ã›Å’Ã™â€  Ã˜Â¨Ã˜Â§ ÃšÂ¯Ã˜Â³Ã˜ÂªÃ˜Â±Ã˜Â´ Ã˜Â¨Ã˜Â§ÃšÂ©Ã˜ÂªÃ˜Â±Ã›Å’Ã¢â‚¬Å’Ã™â€¡Ã˜Â§ Ã™Ë† Ã˜Â¢Ã˜Â±Ã˜Â´Ã›Å’ Ã˜Â¨Ã˜Â§ÃšÂ©Ã˜ÂªÃ˜Â±Ã›Å’Ã¢â‚¬Å’Ã™â€¡Ã˜Â§.", "color": "#34d399"},
    {"branch": "3. Endosymbiosis", "era": "Era 3: Endosymbiosis & Eukaryogenesis (~2.0 - 1.5 Gya)", "o2": 18.0, "atp": 32.0, "genes": "12 Mb", "title": "Mitochondria, Chloroplasts & Compartmentalized Nucleus", "desc": "An archaeal host engulfs an aerobic bacterium without digesting it--forming mitochondria and chloroplasts. High ATP yield unlocks larger genomes and membrane-bound organelles.", "fa": "Ã™â€¡Ã™â€¦Ã˜Â²Ã›Å’Ã˜Â³Ã˜ÂªÃ›Å’ Ã˜Â¯Ã˜Â±Ã™Ë†Ã™â€ Ã¢â‚¬Å’Ã˜Â³Ã™â€žÃ™Ë†Ã™â€žÃ›Å’ Ã™Ë† Ã™Â¾Ã›Å’Ã˜Â¯Ã˜Â§Ã›Å’Ã˜Â´ Ã™â€¦Ã›Å’Ã˜ÂªÃ™Ë†ÃšÂ©Ã™â€ Ã˜Â¯Ã˜Â±Ã›Å’ Ã˜Â¨Ã˜Â±Ã˜Â§Ã›Å’ Ã˜ÂªÃ™Ë†Ã™â€žÃ›Å’Ã˜Â¯ Ã˜Â§Ã™â€ Ã˜Â±ÃšËœÃ›Å’ Ã™ÂÃ˜Â±Ã˜Â§Ã™Ë†Ã˜Â§Ã™â€ .", "color": "#a78bfa"},
    {"branch": "4. Multicellularity", "era": "Era 4: Colonial Adhesion -> Multicellularity (~1.0 Gya - 600 Mya)", "o2": 20.0, "atp": 36.0, "genes": "120 Mb", "title": "Cell-Cell Adhesion, Signaling & Germ-Soma Division of Labor", "desc": "Daughter cells remain bound via cadherin proteins, differentiating into motile outer somatic cells and inner reproductive germ cells--forming tissue layers.", "fa": "Ã˜Â§Ã˜ÂªÃ˜ÂµÃ˜Â§Ã™â€ž Ã˜Â³Ã™â€žÃ™Ë†Ã™â€žÃ¢â‚¬Å’Ã™â€¡Ã˜Â§ Ã™Ë† Ã˜ÂªÃ˜Â®Ã˜ÂµÃ˜ÂµÃ›Å’ Ã˜Â´Ã˜Â¯Ã™â€  Ã˜Â¨Ã˜Â±Ã˜Â§Ã›Å’ Ã˜ÂªÃ˜Â´ÃšÂ©Ã›Å’Ã™â€ž Ã˜Â¨Ã˜Â§Ã™ÂÃ˜Âª.", "color": "#f59e0b"},
    {"branch": "5. Cambrian & Vertebrates", "era": "Era 5: Cambrian Radiation & Early Vertebrates (541 - 375 Mya)", "o2": 21.0, "atp": 36.0, "genes": "1.2 Gb", "title": "Hox Gene Toolkit, Neural Crest & Tetrapod Transition", "desc": "Hox developmental genes sculpt body axes, nervous systems, and notochords. Lobe-finned fish evolve limbs and lungs to colonize land as early tetrapods.", "fa": "Ã˜Â§Ã™â€ Ã™ÂÃ˜Â¬Ã˜Â§Ã˜Â± ÃšÂ©Ã˜Â§Ã™â€¦Ã˜Â¨Ã˜Â±Ã›Å’Ã™â€  Ã™Ë† Ã™Â¾Ã›Å’Ã˜Â¯Ã˜Â§Ã›Å’Ã˜Â´ Ã™â€¦Ã™â€¡Ã˜Â±Ã™â€¡Ã¢â‚¬Å’Ã˜Â¯Ã˜Â§Ã˜Â±Ã˜Â§Ã™â€  Ã˜Â¨Ã˜Â±Ã˜Â§Ã›Å’ Ã˜ÂªÃ˜Â³Ã˜Â®Ã›Å’Ã˜Â± Ã˜Â¢Ã˜Â¨ Ã™Ë† Ã˜Â®Ã˜Â´ÃšÂ©Ã›Å’.", "color": "#f43f5e"},
    {"branch": "6. Mammals & Primates", "era": "Era 6: Early Mammals & Primate Neocortex (225 - 7 Mya)", "o2": 21.0, "atp": 36.0, "genes": "2.8 Gb", "title": "Endothermy, Six-Layered Neocortex & Binocular Vision", "desc": "Mammals evolve warm-blooded metabolism, layered neocortical neural circuits, and mammary glands. Arboreal primates develop opposable thumbs and stereoscopic vision.", "fa": "Ã˜ÂªÃšÂ©Ã˜Â§Ã™â€¦Ã™â€ž Ã™Â¾Ã˜Â³Ã˜ÂªÃ˜Â§Ã™â€ Ã˜Â¯Ã˜Â§Ã˜Â±Ã˜Â§Ã™â€  Ã™Ë† Ã™â€ Ã˜Â¦Ã™Ë†ÃšÂ©Ã˜Â±Ã˜ÂªÃšÂ©Ã˜Â³ Ã™â€¦Ã˜ÂºÃ˜Â² Ã˜Â¯Ã˜Â± Ã™â€ Ã˜Â®Ã˜Â³Ã˜ÂªÃ›Å’Ã™â€ Ã›Å’Ã¢â‚¬Å’Ã™â€¡Ã˜Â§.", "color": "#ec4899"},
    {"branch": "7. Hominins", "era": "Era 7: Bipedal Hominins & Brain Expansion (7 Mya - 300 kya)", "o2": 21.0, "atp": 36.0, "genes": "3.0 Gb", "title": "Bipedalism, Stone Tools, Controlled Fire & FOXP2 Gene", "desc": "Upright bipedal locomotion frees the hands for precision tool making. Controlled use of fire and cooking unlocks metabolic energy to triple cranial brain volume.", "fa": "Ã˜Â¯Ã™Ë†Ã™Â¾Ã˜Â§Ã›Å’Ã›Å’ Ã™Ë† Ã˜Â§Ã˜Â³Ã˜ÂªÃ™ÂÃ˜Â§Ã˜Â¯Ã™â€¡ Ã™â€¡Ã™â€ Ã˜Â±Ã™â€¦Ã™â€ Ã˜Â¯Ã˜Â§Ã™â€ Ã™â€¡ Ã˜Â§Ã˜Â¨Ã˜Â²Ã˜Â§Ã˜Â±Ã˜Â³Ã˜Â§Ã˜Â²Ã›Å’ Ã™Ë† ÃšÂ¯Ã˜Â³Ã˜ÂªÃ˜Â±Ã˜Â´ Ã˜Â§Ã™â€ Ã˜ÂªÃ™â€šÃ˜Â§Ã™â€ž Ã˜Â¯Ã˜Â± Ã˜Â§Ã™â€ Ã˜Â³Ã˜Â§Ã™â€ Ã¢â‚¬Å’Ã˜ÂªÃ˜Â¨Ã˜Â§Ã˜Â±Ã˜Â§Ã™â€ .", "color": "#14b8a6"},
    {"branch": "8. Homo sapiens", "era": "Era 8: Homo sapiens, Language & Cultural Evolution (300 kya - Present)", "o2": 21.0, "atp": 36.0, "genes": "3.1 Gb", "title": "Symbolic Language, Science & Continuing Genomic Evolution", "desc": "Anatomically modern Homo sapiens emerge in Africa with complex symbolic language, cumulative culture, and scientific inquiry--while DNA selection continues today.", "fa": "Ã™Â¾Ã›Å’Ã˜Â¯Ã˜Â§Ã›Å’Ã˜Â´ Ã˜Â²Ã˜Â¨Ã˜Â§Ã™â€ Ã˜Å’ Ã˜Â¹Ã™â€žÃ™â€¦ Ã˜Â§Ã™â€ Ã˜Â³Ã˜Â§Ã™â€ Ã›Å’ Ã™Ë† Ã˜ÂªÃšÂ©Ã˜Â§Ã™â€¦Ã™â€ž Ã˜Â¯Ã˜Â± Ã™â€ Ã˜Â³Ã™â€žÃ¢â‚¬Å’Ã™â€¡Ã˜Â§Ã›Å’ Ã˜Â§Ã™â€¦Ã˜Â±Ã™Ë†Ã˜Â².", "color": "#60a5fa"},
]


class EvolutionAgent:
    def __init__(self, x, y, stage):
        self.x, self.y, self.stage = x, y, stage
        ang = random.uniform(0, 2 * math.pi)
        spd = random.uniform(0.5, 1.5)
        self.vx, self.vy = math.cos(ang) * spd, math.sin(ang) * spd
        self.phase = random.uniform(0, 2 * math.pi)
        self.atp = random.uniform(50, 100)
        self.radius = {0: 11, 1: 13, 2: 19, 3: 32, 4: 38, 5: 36, 6: 38, 7: 42}[stage]

    def step(self, w, h, mut):
        self.phase += 0.06
        self.atp = min(100, self.atp + 0.05 * mut)
        jitter = 0.07 * mut
        self.vx += random.uniform(-jitter, jitter)
        self.vy += random.uniform(-jitter, jitter)
        spd = math.hypot(self.vx, self.vy)
        max_s = 1.6 if self.stage < 3 else 1.0
        if spd > max_s:
            self.vx, self.vy = (self.vx / spd) * max_s, (self.vy / spd) * max_s
        self.x += self.vx
        self.y += self.vy
        pad = self.radius + 14
        if self.x < pad:
            self.x, self.vx = pad, abs(self.vx)
        elif self.x > w - pad:
            self.x, self.vx = w - pad, -abs(self.vx)
        if self.y < pad:
            self.y, self.vy = pad, abs(self.vy)
        elif self.y > h - pad:
            self.y, self.vy = h - pad, -abs(self.vy)


class BioEvolutionStudio:
    def __init__(self, root):
        self.root = root
        self.root.title("Kamali Bio-Evolution Studio -- Protocells to Homo sapiens")
        self.root.geometry("1180x780")
        self.root.configure(bg=BG)

        self.stage_idx = 0
        self.running = True
        self.ticks = 0
        self.generations = 0
        self.stand_progress = 0.0

        self.auto_advance = tk.BooleanVar(value=True)
        self.mut_rate = tk.DoubleVar(value=1.0)
        self.o2_history = [0.1] * 80
        self.agents = []
        self.selected_info = tk.StringVar(value="Click any organism on the canvas to inspect its ATP & genomic profile.")

        self.head_avatar = self._load_circular_head_avatar(size=94)
        self._build_ui()
        self.set_stage(0)
        self._animate()

    def _load_circular_head_avatar(self, size=94):
        if not HAS_PIL:
            return None
        candidates = [
            r"C:\Users\samka\BioEvolution\sam.png",
            r"C:\Users\samka\BioEvolution\sam.jpg",
            "sam.png",
            "sam.jpg",
        ]
        for fname in candidates:
            if os.path.exists(fname):
                try:
                    img = Image.open(fname).convert("RGBA")
                    w, h = img.size
                    side = min(w, h)
                    left = (w - side) // 2
                    top = max(0, int((h - side) * 0.12))
                    img = img.crop((left, top, left + side, top + side))
                    img = img.resize((size, size), Image.Resampling.LANCZOS)

                    mask = Image.new("L", (size, size), 0)
                    draw = ImageDraw.Draw(mask)
                    draw.ellipse((2, 2, size - 2, size - 2), fill=255)
                    img.putalpha(mask)
                    return ImageTk.PhotoImage(img)
                except Exception:
                    pass
        return None

    def _build_ui(self):
        hdr = tk.Frame(self.root, bg=BG)
        hdr.pack(fill="x", padx=18, pady=(12, 6))
        tk.Label(hdr, text="Kamali Bio-Evolution Studio: Protocells to Homo sapiens", fg=ACCENT, bg=BG, font=("Segoe UI", 15, "bold")).pack(side="left")

        ctrl = tk.Frame(hdr, bg=BG)
        ctrl.pack(side="right")
        tk.Checkbutton(ctrl, text="Auto-Advance Eras", variable=self.auto_advance, bg=BG, fg=FG, selectcolor=CARD, activebackground=BG, activeforeground=FG, font=("Segoe UI", 9)).pack(side="left", padx=8)
        self.btn_pause = tk.Button(ctrl, text="Pause", command=self.toggle_run, bg=CARD, fg=FG, relief="flat", padx=10, pady=3)
        self.btn_pause.pack(side="left", padx=4)
        tk.Button(ctrl, text="Replay Rise", command=self.replay_stage, bg=CARD, fg=ACCENT, relief="flat", padx=10, pady=3).pack(side="left", padx=4)
        tk.Button(ctrl, text="Protein 3D ↗", command=self.open_protein_project, bg=CARD, fg="#34d399", relief="flat", padx=10, pady=3).pack(side="left", padx=4)

        nav = tk.Frame(self.root, bg=BG)
        nav.pack(fill="x", padx=18, pady=4)
        self.stage_btns = []
        for i, st in enumerate(STAGES):
            b = tk.Button(nav, text=st["branch"], command=lambda idx=i: self.set_stage(idx), bg=CARD, fg=FG, relief="flat", font=("Segoe UI", 8, "bold"), padx=7, pady=5)
            b.pack(side="left", expand=True, fill="x", padx=2)
            self.stage_btns.append(b)

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=18, pady=6)

        left = tk.Frame(body, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))
        self.canvas = tk.Canvas(left, bg="#080c14", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        right = tk.Frame(body, bg=CARD, width=360, highlightbackground=BORDER, highlightthickness=1)
        right.pack(side="right", fill="y")
        right.pack_propagate(False)

        self.lbl_era = tk.Label(right, text="", fg=ACCENT, bg=CARD, font=("Segoe UI", 10, "bold"), wraplength=330, justify="left")
        self.lbl_era.pack(anchor="w", padx=14, pady=(14, 4))

        self.lbl_title = tk.Label(right, text="", fg=FG, bg=CARD, font=("Segoe UI", 11, "bold"), wraplength=330, justify="left")
        self.lbl_title.pack(anchor="w", padx=14, pady=(0, 8))

        self.lbl_desc = tk.Label(right, text="", fg=MUTED, bg=CARD, font=("Segoe UI", 9), wraplength=330, justify="left")
        self.lbl_desc.pack(anchor="w", padx=14, pady=(0, 8))

        self.lbl_fa = tk.Label(right, text="", fg="#93c5fd", bg=CARD, font=("Tahoma", 9), wraplength=330, justify="right")
        self.lbl_fa.pack(anchor="e", padx=14, pady=(0, 12))


    def toggle_run(self):
        self.running = not self.running
        self.btn_pause.config(text="Resume" if not self.running else "Pause")

    def open_protein_project(self):
        p3d = r"C:\Users\samka\Documents\Protein Evolution\protein_evolution_3d.py"
        subprocess.Popen(["python", p3d], cwd=r"C:\Users\samka\Documents\Protein Evolution")

    def replay_stage(self):
        self.set_stage(self.stage_idx)

    def speak_era(self, t):
        if getattr(self, "voice_proc", None) and self.voice_proc.poll() is None:
            try:
                self.voice_proc.kill()
            except Exception:
                pass
        clean = t.replace('"', '').replace("'", "").replace("--", ". ").replace("->", " to ")
        cmd = f'Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate = 1; $s.Speak("{clean}")'
        self.voice_proc = subprocess.Popen(["PowerShell", "-NoProfile", "-Command", cmd], creationflags=0x08000000)

    def set_stage(self, idx):
        self.stage_idx = idx
        self.ticks = 0
        self.stand_progress = 0.0
        st = STAGES[idx]
        for i, b in enumerate(self.stage_btns):
            b.config(bg=st["color"] if i == idx else CARD, fg="#080c14" if i == idx else FG)
        self.lbl_era.config(text=st["era"], fg=st["color"])
        self.lbl_title.config(text=st["title"])
        self.lbl_desc.config(text=st["desc"])
        self.lbl_fa.config(text=st["fa"])
        self.speak_era(st["title"] + ". " + st["desc"])
        self.speak_era(st["title"] + ". " + st["desc"])
        count = 14 if idx < 3 else (7 if idx < 7 else 0)
        self.agents = [EvolutionAgent(random.randint(90, 680), random.randint(90, 560), idx) for _ in range(count)]

    def on_canvas_click(self, event):
        for ag in self.agents:
            if math.hypot(event.x - ag.x, event.y - ag.y) <= ag.radius + 8:
                st = STAGES[self.stage_idx]
                self.selected_info.set(f"Organism [{st['branch']}] | ATP: {ag.atp:.1f}% | Genome: {st['genes']}")
                return

    def _draw_human_rise_finale(self, w, h):
        ground_y = h - 75
        cx = w // 2
        self.canvas.create_line(60, ground_y, w - 60, ground_y, fill="#60a5fa", width=2)
        for gx in range(100, w - 80, 60):
            self.canvas.create_line(gx, ground_y, gx - 18, ground_y + 18, fill="#1e293b", width=1)
        if self.stand_progress < 1.0:
            self.stand_progress = min(1.0, self.stand_progress + 0.012 * self.mut_rate.get())
        t = 1.0 - (1.0 - self.stand_progress) ** 3
        foot_x, ankle_y = cx - 10, ground_y - 12
        knee_x, knee_y = cx + int(34 * (1 - t) + 6 * t), ground_y - int(28 * (1 - t) + 95 * t)
        hip_x, hip_y = cx - int(26 * (1 - t)), ground_y - int(48 * (1 - t) + 175 * t)
        sh_x, sh_y = cx + int(38 * (1 - t)), ground_y - int(105 * (1 - t) + 275 * t)
        hd_x, hd_y = sh_x + int(18 * (1 - t)), sh_y - int(48 * (1 - t) + 58 * t)
        hn_x, hn_y = sh_x + int(42 * (1 - t) + 14 * t), int((ground_y - 6) * (1 - t) + (hip_y + 20) * t)
        self.canvas.create_line(hip_x - 6, hip_y, knee_x - 14, knee_y, foot_x - 18, ankle_y, fill="#1e293b", width=16, capstyle="round", smooth=True)
        self.canvas.create_line(sh_x - 6, sh_y + 6, hn_x - 18, hn_y - 6, fill="#172554", width=12, capstyle="round")
        self.canvas.create_line(hip_x, hip_y, sh_x, sh_y, fill="#1e3a8a", width=36, capstyle="round")
        self.canvas.create_line(hip_x, hip_y, knee_x, knee_y, foot_x, ankle_y, fill="#334155", width=18, capstyle="round", smooth=True)
        self.canvas.create_line(sh_x, sh_y + 6, hn_x, hn_y, fill="#2563eb", width=13, capstyle="round")
        r = 49
        self.canvas.create_oval(hd_x - r - 3, hd_y - r - 3, hd_x + r + 3, hd_y + r + 3, outline="#60a5fa", width=3, fill="#0f172a")
        if self.head_avatar:
            self.canvas.create_image(hd_x, hd_y, image=self.head_avatar)
        else:
            self.canvas.create_text(hd_x, hd_y, text="SAM", fill=FG, font=("Segoe UI", 10, "bold"))
        if self.stand_progress < 0.98:
            self.canvas.create_text(cx, 42, text=f"Bipedal Upright Transition: {int(self.stand_progress*100)}%", fill="#93c5fd", font=("Segoe UI", 12, "bold"))
        else:
            self.canvas.create_text(cx, 38, text="FINAL EVOUTION: HOMO SAPIENS (MODERN HUMAN)", fill="#60a5fa", font=("Segoe UI", 14, "bold"))
            self.canvas.create_text(cx, 62, text="From Prebiotic Protocells -> Upright Conscious Observer", fill="#93c5fd", font=("Segoe UI", 10))

    def _draw_agents(self):
        st = STAGES[self.stage_idx]
        for ag in self.agents:
            r = ag.radius + math.sin(ag.phase) * 1.5
            self.canvas.create_oval(ag.x - r, ag.y - r, ag.x + r, ag.y + r, outline=st["color"], width=2, fill="#111927")
            if self.stage_idx >= 2:
                self.canvas.create_oval(ag.x - r * 0.4, ag.y - r * 0.4, ag.x + r * 0.4, ag.y + r * 0.4, fill=st["color"], outline="")

    def _draw_o2_chart(self):
        return
        if hasattr(self,"o2_canvas"): self.o2_canvas.delete("all")
        w = max(200, self.o2_canvas.winfo_width())
        pts = []
        for i, val in enumerate(self.o2_history):
            pts.extend([(i / (len(self.o2_history) - 1)) * w, 77 - (val / 25.0) * 69])
        if len(pts) >= 4:
            if hasattr(self,"o2_canvas"): self.o2_canvas.create_line(*pts, fill="#34d399", width=2)

    def _animate(self):
        if self.running:
            self.ticks += 1
            self.generations += 1
            st = STAGES[self.stage_idx]
            mut = self.mut_rate.get()
            w, h = max(500, self.canvas.winfo_width()), max(400, self.canvas.winfo_height())
            self.canvas.delete("all")
            if self.stage_idx == 7:
                self._draw_human_rise_finale(w, h)
            else:
                for ag in self.agents:
                    ag.step(w, h, mut)
                self._draw_agents()
            cur_o2 = st["O2"] if "O2" in st else st["o2"] + math.sin(self.ticks * 0.08) * 0.25
            self.o2_history.append(max(0.0, cur_o2))
            self.o2_history.pop(0)
            self._draw_o2_chart()
            if hasattr(self,"lbl_metrics"): self.lbl_metrics.config(text=f"Era Stage : {self.stage_idx + 1} / 8\nAtm. O2   : {cur_o2:.1f}%\nATP Yield : {st['atp']:.1f} mol/glucose\nGenome    : {st['genes']}\nGenerations: {self.generations:,}")
            if self.auto_advance.get() and self.stage_idx < 7 and self.ticks > 520:
                self.set_stage(self.stage_idx + 1)
        self.root.after(25, self._animate)

if __name__ == "__main__":
    root = tk.Tk()
    root.lift()
    root.attributes("-topmost", True)
    root.after(500, lambda: root.attributes("-topmost", False))
    app = BioEvolutionStudio(root)
    root.mainloop()




