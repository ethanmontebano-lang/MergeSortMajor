import random
import tkinter as tk

BLUE = "#2250dc"
LIGHT = "#e8eef9"
DARK = "#111827"

SAMPLE_PRODUCTS = [
    ("Mouse", 350),
    ("Keyboard", 850),
    ("USB Flash Drive", 250),
    ("Headset", 1200),
    ("Mouse Pad", 150),
    ("Webcam", 950),
    ("Monitor", 5500),
    ("USB Hub", 450)
]


def merge_sort(products, steps):
    if len(products) <= 1:
        return products

    mid = len(products) // 2
    left = merge_sort(products[:mid], steps)
    right = merge_sort(products[mid:], steps)

    return merge(left, right, steps)


def merge(left, right, steps):
    result = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        # Compare the product prices, not their names.
        if left[i][1] <= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    steps.append((left[:], right[:], result[:], comparisons))
    return result


class StoreInventoryApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Store Inventory - Merge Sort")
        self.configure(bg="white")
        self.geometry("900x680")
        self.resizable(False, False)

        self.products = []
        self.steps = []
        self.step = 0

        tk.Label(
            self,
            text="Store Inventory: Merge Sort",
            font=("Segoe UI", 21, "bold"),
            bg="white",
            fg=DARK
        ).pack(pady=(16, 2))

        tk.Label(
            self,
            text="Arrange store products from the lowest price to the highest price",
            font=("Segoe UI", 11),
            bg="white",
            fg="#555"
        ).pack(pady=(0, 12))

        self.canvas = tk.Canvas(
            self,
            width=860,
            height=160,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack()

        self.merge_label = tk.Label(
            self,
            text="",
            font=("Segoe UI", 11),
            bg="white",
            fg="#555"
        )
        self.merge_label.pack(pady=(2, 6))

        self.status_label = tk.Label(
            self,
            text="",
            font=("Segoe UI", 15, "bold"),
            bg="white",
            fg=DARK
        )
        self.status_label.pack()

        self.description_label = tk.Label(
            self,
            text="",
            font=("Segoe UI", 11),
            bg="white",
            fg="#555",
            wraplength=820
        )
        self.description_label.pack(pady=(4, 8))

        self.slider = tk.Scale(
            self,
            from_=0,
            to=1,
            orient="horizontal",
            label="Merge step",
            length=650,
            bg="white",
            highlightthickness=0,
            command=self.on_slide
        )
        self.slider.pack()

        button_bar = tk.Frame(self, bg="white")
        button_bar.pack(pady=10)

        self.make_button(button_bar, "< Back", self.back, BLUE, "white")
        self.make_button(button_bar, "Next >", self.forward, BLUE, "white")
        self.make_button(button_bar, "Load sample store", self.load_sample, LIGHT, DARK)
        self.make_button(button_bar, "Shuffle products", self.shuffle_products, LIGHT, DARK)

        tk.Label(
            self,
            text="Enter products as Product:Price, separated by semicolons",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=DARK
        ).pack(pady=(8, 3))

        self.entry = tk.Entry(
            self,
            width=95,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1
        )
        self.entry.pack(ipady=5, padx=20)
        self.entry.insert(0, self.sample_text())

        self.make_button(
            self,
            "Sort my store products",
            self.use_products,
            BLUE,
            "white"
        ).pack(pady=8)

        self.message_label = tk.Label(
            self,
            text="Example: Mouse:350; Keyboard:850; Monitor:5500",
            font=("Segoe UI", 10),
            bg="white",
            fg="#555"
        )
        self.message_label.pack()

        self.load_products(SAMPLE_PRODUCTS)

    def make_button(self, parent, text, command, bg, fg):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2"
        )
        button.pack(side="left", padx=5)
        return button

    def sample_text(self):
        return "; ".join(
            f"{name}:{price}" for name, price in SAMPLE_PRODUCTS
        )

    def load_sample(self):
        self.entry.delete(0, "end")
        self.entry.insert(0, self.sample_text())
        self.load_products(SAMPLE_PRODUCTS)

    def shuffle_products(self):
        shuffled = self.products[:]
        random.shuffle(shuffled)
        self.entry.delete(0, "end")
        self.entry.insert(
            0, "; ".join(f"{name}:{price:g}" for name, price in shuffled)
        )
        self.load_products(shuffled)

    def use_products(self):
        raw_items = self.entry.get().split(";")
        products = []

        try:
            for item in raw_items:
                if not item.strip():
                    continue

                name, price_text = item.rsplit(":", 1)
                name = name.strip()
                price = float(price_text.strip())

                if not name or price < 0:
                    raise ValueError

                products.append((name, price))

        except ValueError:
            self.message_label.config(
                text="Check your format. Use Product:Price; Product:Price",
                fg="#c0392b"
            )
            return

        if not 2 <= len(products) <= 12:
            self.message_label.config(
                text="Please enter between 2 and 12 products.",
                fg="#c0392b"
            )
            return

        self.message_label.config(
            text="Products loaded. Use Next to watch Merge Sort work.",
            fg="#555"
        )
        self.load_products(products)

    def load_products(self, products):
        self.products = products[:]
        self.steps = []
        merge_sort(self.products[:], self.steps)
        self.step = 0

        self.slider.config(to=len(self.steps))
        self.slider.set(0)
        self.render()

    def on_slide(self, value):
        self.step = int(float(value))
        self.render()

    def back(self):
        if self.step > 0:
            self.slider.set(self.step - 1)

    def forward(self):
        if self.step < len(self.steps):
            self.slider.set(self.step + 1)

    def replay_positions(self):
        ranges = []

        def walk(lo, hi):
            if hi - lo <= 1:
                return

            mid = (lo + hi) // 2
            walk(lo, mid)
            walk(mid, hi)
            ranges.append((lo, hi))

        walk(0, len(self.products))
        return ranges

    def render(self):
        current = self.products[:]
        cuts = set(range(1, len(current)))
        total_comparisons = 0
        positions = self.replay_positions()

        for index in range(self.step):
            lo, hi = positions[index]
            current[lo:hi] = self.steps[index][2]
            cuts -= set(range(lo + 1, hi))
            total_comparisons += self.steps[index][3]

        last_step = self.steps[self.step - 1] if self.step > 0 else None
        last_range = positions[self.step - 1] if self.step > 0 else None

        self.canvas.delete("all")

        count = len(current)
        gap = 7
        extra_gap = 15
        box_width = min(100, int((840 - (count - 1) * (gap + extra_gap)) / count))
        box_width = max(55, box_width)

        total_width = (
            count * box_width
            + (count - 1) * gap
            + len(cuts) * extra_gap
        )
        x = (860 - total_width) / 2

        for index, product in enumerate(current):
            if index > 0:
                x += gap + (extra_gap if index in cuts else 0)

            highlighted = (
                last_range is not None
                and last_range[0] <= index < last_range[1]
            )

            fill = BLUE if highlighted else LIGHT
            text_color = "white" if highlighted else DARK

            self.canvas.create_rectangle(
                x, 38, x + box_width, 112,
                fill=fill,
                outline=BLUE if highlighted else "#b8c2d6",
                width=2
            )

            name = product[0]
            if len(name) > 13:
                name = name[:12] + "..."

            self.canvas.create_text(
                x + box_width / 2,
                60,
                text=name,
                font=("Segoe UI", 9, "bold"),
                fill=text_color,
                width=box_width - 6
            )

            self.canvas.create_text(
                x + box_width / 2,
                88,
                text=f"₱{product[1]:,.2f}",
                font=("Segoe UI", 9),
                fill=text_color
            )

            x += box_width

        finished = self.step == len(self.steps)

        if last_step:
            left_names = ", ".join(
                f"{name} (₱{price:,.2f})" for name, price in last_step[0]
            )
            right_names = ", ".join(
                f"{name} (₱{price:,.2f})" for name, price in last_step[1]
            )
            result_names = ", ".join(
                f"{name} (₱{price:,.2f})" for name, price in last_step[2]
            )

            self.merge_label.config(
                text=f"Compared and merged: [{left_names}] + [{right_names}]"
            )
        else:
            self.merge_label.config(text="Original store inventory")

        if self.step == 0:
            self.status_label.config(text="Starting inventory")
            message = (
                "The products are still in their original order. "
                "Merge Sort will divide them into smaller groups."
            )
        elif finished:
            self.status_label.config(
                text=f"Inventory sorted · {total_comparisons} price comparisons"
            )
            message = (
                "All product groups have been merged. "
                "The store inventory is now arranged from cheapest to most expensive."
            )
        else:
            self.status_label.config(
                text=f"Merge step {self.step} · {total_comparisons} comparisons so far"
            )
            message = (
                f"The highlighted group has been merged using "
                f"{last_step[3]} price comparison(s). "
                "The program always places the lower-priced product first."
            )

        self.description_label.config(text=message)


if __name__ == "__main__":
    app = StoreInventoryApp()
    app.mainloop()
