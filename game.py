import tkinter as tk
from tkinter import messagebox, ttk

from bst import BST, AVLTree


STARTING_PANELS = [
    (40, 5),
    (30, 4),
    (50, 7),
    (25, 2),
    (35, 6),
    (45, 3),
    (60, 8),
]


class SkybridgeGame:
    def __init__(self, root):
        self.root_window = root
        self.root_window.title("Skybridge Builders")
        self.root_window.geometry("1180x760")
        self.root_window.configure(bg="#101827")

        self.player_name = tk.StringVar()
        self.key_entry = tk.StringVar()
        self.status = tk.StringVar(value="Enter your name, then press Start Game.")
        self.turn_label = tk.StringVar(value="Turn: 0 of 4")
        self.length_label = tk.StringVar(value="Bridge: 0 / 18 m")
        self.inorder_label = tk.StringVar(value="Inorder: --")
        self.report_label = tk.StringVar(value="Tree report: --")
        self.special_label = tk.StringVar(value="Stretch rule: --")
        self.search_label = tk.StringVar(value="Search path: --")
        self.traversal_label = tk.StringVar(value="Traversals: --")
        self.avl_label = tk.StringVar(value="AVL repair: not demonstrated")

        self.turn = 0
        self.bridge_length = 0
        self.placed = []
        self.started = False
        self.finished = False
        self.used_scaffolding = False
        self.won = False
        self.tree = BST()
        self.reset_tree()

        self.build_interface()
        self.refresh_ui()

    def reset_tree(self):
        self.tree = BST()
        for key, length in STARTING_PANELS:
            self.tree.insert(key, {"length": length, "type": "Panel"})

    def build_interface(self):
        header = tk.Frame(self.root_window, bg="#101827")
        header.pack(fill="x", padx=16, pady=10)
        tk.Label(
            header,
            text="SKYBRIDGE BUILDERS",
            font=("Segoe UI", 24, "bold"),
            fg="#f8fafc",
            bg="#101827",
        ).pack(side="left")
        tk.Label(
            header,
            text="Build exactly 18 meters with four panels.",
            font=("Segoe UI", 11),
            fg="#94a3b8",
            bg="#101827",
        ).pack(side="left", padx=20)

        main = tk.Frame(self.root_window, bg="#101827")
        main.pack(fill="both", expand=True, padx=16)

        left = tk.Frame(main, bg="#182235", width=360)
        left.pack(side="left", fill="both", padx=(0, 10))
        right = tk.Frame(main, bg="#101827")
        right.pack(side="left", fill="both", expand=True)

        tk.Label(left, text="Player", fg="#f8fafc", bg="#182235",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
        tk.Entry(left, textvariable=self.player_name, font=("Segoe UI", 11),
                 relief="flat").pack(fill="x", padx=14)
        ttk.Button(left, text="Start / Replay", command=self.start_game).pack(
            fill="x", padx=14, pady=8)

        tk.Label(left, textvariable=self.turn_label, fg="#38bdf8", bg="#182235",
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=14)
        tk.Label(left, textvariable=self.length_label, fg="#fbbf24", bg="#182235",
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=14, pady=4)

        tk.Label(left, text="Place Panel", fg="#f8fafc", bg="#182235",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=14, pady=(10, 4))
        tk.Entry(left, textvariable=self.key_entry, font=("Segoe UI", 13),
                 relief="flat").pack(fill="x", padx=14)
        ttk.Button(left, text="Place Panel", command=self.place_panel).pack(
            fill="x", padx=14, pady=8)
        ttk.Button(left, text="Use Scaffolding (+1 m once)",
                   command=self.use_scaffolding).pack(fill="x", padx=14)

        tk.Label(left, text="Search / Demo", fg="#f8fafc", bg="#182235",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
        ttk.Button(left, text="Search Entered ID",
                   command=self.search_entered).pack(fill="x", padx=14)
        ttk.Button(left, text="Show All Traversals",
                   command=self.show_traversals).pack(fill="x", padx=14, pady=6)
        ttk.Button(left, text="Demonstrate AVL Repair",
                   command=self.demonstrate_avl).pack(fill="x", padx=14)

        tk.Label(left, textvariable=self.status, wraplength=320, justify="left",
                 fg="#cbd5e1", bg="#182235", font=("Segoe UI", 10)).pack(
                     anchor="w", padx=14, pady=12, fill="x")

        right_top = tk.Frame(right, bg="#101827")
        right_top.pack(fill="x")
        self.bridge_canvas = tk.Canvas(right_top, height=210, bg="#0b1220", highlightthickness=0)
        self.bridge_canvas.pack(fill="x")

        report_frame = tk.Frame(right, bg="#182235")
        report_frame.pack(fill="x", pady=(8, 8))
        for variable in (self.inorder_label, self.special_label, self.search_label,
                         self.report_label, self.traversal_label, self.avl_label):
            tk.Label(report_frame, textvariable=variable, anchor="w", justify="left",
                     fg="#cbd5e1", bg="#182235", font=("Consolas", 10)).pack(
                         fill="x", padx=10, pady=2)

        tree_frame = tk.Frame(right, bg="#101827")
        tree_frame.pack(fill="both", expand=True)
        self.tree_canvas = tk.Canvas(tree_frame, bg="#101827", highlightthickness=0)
        self.tree_canvas.pack(fill="both", expand=True)

    def start_game(self):
        name = self.player_name.get().strip()
        if not name:
            self.status.set("Enter a player name before starting.")
            return
        self.turn = 0
        self.bridge_length = 0
        self.placed = []
        self.started = True
        self.finished = False
        self.used_scaffolding = False
        self.won = False
        self.reset_tree()
        self.key_entry.set("")
        self.search_label.set("Search path: --")
        self.avl_label.set("AVL repair: not demonstrated")
        self.status.set("Game started. Choose one of the available panel IDs.")
        self.refresh_ui()

    def parse_key(self):
        raw = self.key_entry.get().strip()
        if not raw:
            self.status.set("Panel ID cannot be blank.")
            return None
        try:
            key = int(raw)
        except ValueError:
            self.status.set("Panel ID must be a whole number.")
            return None
        if key < 0:
            self.status.set("Panel ID cannot be negative.")
            return None
        return key

    def place_panel(self):
        if not self.started:
            self.status.set("Start the game before placing a panel.")
            return
        if self.finished:
            self.status.set("The game is over. Use Start / Replay.")
            return

        key = self.parse_key()
        if key is None:
            return

        node, path = self.tree.search(key)
        self.search_label.set("Search path: " + (" -> ".join(map(str, path)) if path else "empty"))
        if node is None:
            self.status.set("Invalid or missing ID. This costs no turn or length.")
            self.refresh_ui()
            return

        inorder = self.tree.inorder()
        stretchable = {inorder[0], inorder[-1]} if inorder else set()
        stored_length = node.data["length"]
        effective_length = stored_length + 1 if key in stretchable else stored_length

        self.turn += 1
        self.bridge_length += effective_length
        self.placed.append((key, stored_length, effective_length))
        self.status.set(
            f"Placed panel {key}: stored {stored_length} m, effective {effective_length} m.")

        deleted = self.tree.delete(key)
        if not deleted:
            self.status.set("The panel could not be removed; no turn was charged.")
            self.turn -= 1
            self.bridge_length -= effective_length
            self.refresh_ui()
            return

        if self.turn == 1:
            inserted = self.tree.insert(47, {"length": 4, "type": "Panel"})
            self.status.set(
                f"Placed panel {key}: effective {effective_length} m. "
                f"Panel 47 (4 m) inserted: {inserted}.")

        self.check_outcome()
        self.refresh_ui()

    def use_scaffolding(self):
        if not self.started or self.finished:
            self.status.set("Start a game before using scaffolding.")
            return
        if self.used_scaffolding:
            self.status.set("Scaffolding was already used.")
            return
        if self.turn < 2:
            self.status.set("Scaffolding is available from turn 2.")
            return
        self.used_scaffolding = True
        self.bridge_length += 1
        self.status.set("Original power-up: scaffolding adds 1 meter once.")
        self.check_outcome()
        self.refresh_ui()

    def search_entered(self):
        key = self.parse_key()
        if key is None:
            return
        node, path = self.tree.search(key)
        self.search_label.set("Search path: " + (" -> ".join(map(str, path)) if path else "empty"))
        if node is None:
            self.status.set("Missing ID: stop at an empty link; no turn was charged.")
        else:
            self.status.set(f"Found panel {key} with stored length {node.data['length']} m.")
        self.refresh_ui()

    def show_traversals(self):
        self.traversal_label.set(
            "Traversals | Pre: " + str(self.tree.preorder())
            + " | In: " + str(self.tree.inorder())
            + " | Post: " + str(self.tree.postorder())
            + " | Level: " + str(self.tree.levelorder())
        )
        self.status.set("Traversal orders recomputed from the active BST.")
        self.refresh_ui()

    def demonstrate_avl(self):
        avl = AVLTree()
        for key, length in [(40, 5), (30, 4), (50, 7), (25, 2),
                            (35, 6), (45, 3), (60, 8), (47, 4)]:
            avl.insert(key, {"length": length})
        self.avl_label.set(
            "AVL repair: inserted 40..60,47; rotations restore balance; "
            "inorder " + str(avl.inorder())
        )
        self.status.set("AVL demonstration completed. Inorder remains 25,30,35,40,45,47,50,60.")

    def check_outcome(self):
        if self.turn >= 4:
            if self.bridge_length == 18:
                self.finished = True
                self.won = True
                self.status.set(
                    f"WIN. {self.player_name.get().strip()} built exactly "
                    f"{self.bridge_length} m.")
                self.root_window.after_idle(self.show_victory_popup)
            else:
                self.finished = True
                self.won = False
                direction = "short" if self.bridge_length < 18 else "past"
                self.status.set(
                    f"LOSE. The bridge is {direction}: {self.bridge_length} m, target 18 m.")

    def show_victory_popup(self):
        messagebox.showinfo(
            "Victory!",
            f"Congratulations, {self.player_name.get().strip()}!\n"
            "You built the bridge to exactly 18 meters!",
            parent=self.root_window,
        )

    def refresh_ui(self):
        self.turn_label.set(f"Turn: {self.turn} of 4")
        self.length_label.set(f"Bridge: {self.bridge_length} / 18 m")
        inorder = self.tree.inorder()
        self.inorder_label.set("Inorder: " + (", ".join(map(str, inorder)) if inorder else "empty"))
        if len(inorder) >= 2:
            stretch = f"Stretch +1 m: {inorder[0]} and {inorder[-1]}"
        elif len(inorder) == 1:
            stretch = f"Stretch +1 m: {inorder[0]}"
        else:
            stretch = "Stretch rule: no panels"
        self.special_label.set(stretch)

        minimum = self.tree.minimum()
        maximum = self.tree.maximum()
        height = self.tree.height()
        balance = self.tree.balance_factor()
        self.report_label.set(
            f"Tree report | Min: {minimum if minimum is not None else '-'}"
            f" | Max: {maximum if maximum is not None else '-'}"
            f" | Height: {height} | Root BF: {balance}"
        )
        self.draw_bridge()
        self.draw_tree()

    def draw_bridge(self):
        canvas = self.bridge_canvas
        canvas.delete("all")
        width = canvas.winfo_width() or 800
        bank_y = 155
        canvas.create_rectangle(0, 115, 120, bank_y, fill="#334155", outline="")
        canvas.create_rectangle(width - 120, 115, width, bank_y, fill="#334155", outline="")
        canvas.create_line(120, bank_y, width - 120, bank_y, fill="#f8fafc", width=3)
        canvas.create_text(width // 2, 28, text="18 m target",
                           fill="#f8fafc", font=("Segoe UI", 12, "bold"))

        if getattr(self, "won", False):
            banner_width = 430
            banner_x1 = (width - banner_width) // 2
            banner_x2 = banner_x1 + banner_width
            canvas.create_rectangle(
                banner_x1, 58, banner_x2, 112,
                fill="#166534",
                outline="#86efac",
                width=4,
            )
            canvas.create_text(
                width // 2,
                85,
                text=f"VICTORY!  {self.player_name.get().strip()} built 18 m",
                fill="#ffffff",
                font=("Segoe UI", 16, "bold"),
            )
            confetti = [
                (banner_x1 - 18, 72, "#fbbf24"),
                (banner_x1 - 38, 95, "#38bdf8"),
                (banner_x2 + 18, 72, "#f472b6"),
                (banner_x2 + 38, 95, "#86efac"),
            ]
            for x, y, color in confetti:
                canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill=color, outline="")

        if not self.placed:
            canvas.create_text(width // 2, 85, text="No panels placed",
                               fill="#94a3b8", font=("Segoe UI", 11))
            return

        available = max(10, width - 240)
        scale = 18
        x = 120
        for key, stored, effective in self.placed:
            segment_width = available * effective / scale
            segment_width = min(segment_width, available - (x - 120))
            if segment_width <= 0:
                break
            canvas.create_rectangle(x, 125, x + segment_width, 155,
                                    fill="#38bdf8", outline="#e0f2fe")
            canvas.create_text(x + segment_width / 2, 140, text=str(key),
                               fill="#0f172a", font=("Segoe UI", 9, "bold"))
            x += segment_width

        canvas.create_text(120, 180, text=f"Built: {self.bridge_length} m",
                           fill="#fbbf24", font=("Segoe UI", 11, "bold"),
                           anchor="w")

    def draw_tree(self):
        canvas = self.tree_canvas
        canvas.delete("all")
        if self.tree.root is None:
            canvas.create_text(300, 100, text="Empty BST",
                               fill="#94a3b8", font=("Segoe UI", 12))
            return

        width = canvas.winfo_width() or 800
        height = canvas.winfo_height() or 300

        def draw_node(node, x, y, x_offset, level):
            if node is None:
                return
            if node.left is not None:
                lx = x - x_offset
                ly = y + 58
                canvas.create_line(x, y + 18, lx, ly - 18, fill="#64748b", width=2)
                draw_node(node.left, lx, ly, x_offset / 2, level + 1)
            if node.right is not None:
                rx = x + x_offset
                ry = y + 58
                canvas.create_line(x, y + 18, rx, ry - 18, fill="#64748b", width=2)
                draw_node(node.right, rx, ry, x_offset / 2, level + 1)

            color = "#38bdf8" if node is self.tree.root else "#1d4ed8"
            canvas.create_oval(x - 24, y - 24, x + 24, y + 24,
                               fill=color, outline="#e0f2fe", width=2)
            canvas.create_text(x, y - 3, text=str(node.key),
                               fill="white", font=("Segoe UI", 10, "bold"))
            canvas.create_text(x, y + 10, text=f"{node.data['length']}m",
                               fill="#dbeafe", font=("Segoe UI", 8))

        draw_node(self.tree.root, width // 2, 40, width // 5, 0)


def main():
    root = tk.Tk()
    SkybridgeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
