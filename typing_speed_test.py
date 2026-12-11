"""A small Tkinter typing-speed test."""

import random
import time
import tkinter as tk
from tkinter import ttk


PASSAGES = (
    "Practice makes progress. Stay focused, keep a steady rhythm, and enjoy the "
    "small improvements you make with every word.",
    "Clear thinking and careful practice can turn a difficult task into a skill "
    "that feels natural over time.",
    "A curious mind learns from every attempt. Take a deep breath, find your "
    "pace, and keep moving forward.",
)


def calculate_metrics(sample, typed, elapsed_seconds):
    """Return words per minute and character accuracy for the current attempt."""
    minutes = max(elapsed_seconds / 60, 1 / 60)
    words_per_minute = len(typed.split()) / minutes
    if not typed:
        accuracy = 100.0
    else:
        matching_characters = sum(
            expected == actual for expected, actual in zip(sample, typed)
        )
        accuracy = matching_characters / len(typed) * 100
    return words_per_minute, accuracy


class TypingSpeedTest(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Typing Speed Test")
        self.geometry("680x470")
        self.minsize(520, 400)
        self.configure(padx=24, pady=20)

        self.sample = random.choice(PASSAGES)
        self.started_at = None
        self.running = False

        self._build_ui()
        self._show_sample()
        self._update_clock()

    def _build_ui(self):
        ttk.Label(
            self, text="Typing Speed Test", font=("Segoe UI", 22, "bold")
        ).pack(anchor="w")
        ttk.Label(
            self,
            text="Type the passage below as quickly and accurately as you can.",
        ).pack(anchor="w", pady=(4, 18))

        ttk.Label(self, text="PASSAGE", font=("Segoe UI", 9, "bold")).pack(
            anchor="w"
        )
        self.sample_label = ttk.Label(
            self, wraplength=620, justify="left", font=("Segoe UI", 12)
        )
        self.sample_label.pack(fill="x", anchor="w", pady=(6, 18))

        ttk.Label(self, text="YOUR TYPING", font=("Segoe UI", 9, "bold")).pack(
            anchor="w"
        )
        self.input = tk.Text(
            self,
            height=5,
            wrap="word",
            font=("Segoe UI", 12),
            padx=10,
            pady=8,
            undo=True,
        )
        self.input.pack(fill="both", expand=True, pady=(6, 16))
        self.input.bind("<KeyRelease>", self._on_typing)

        stats = ttk.Frame(self)
        stats.pack(fill="x")
        self.wpm_label = ttk.Label(stats, text="WPM  0", font=("Segoe UI", 14, "bold"))
        self.wpm_label.pack(side="left")
        self.accuracy_label = ttk.Label(
            stats, text="Accuracy  100%", font=("Segoe UI", 12)
        )
        self.accuracy_label.pack(side="left", padx=(24, 0))
        self.time_label = ttk.Label(stats, text="Time  0:00", font=("Segoe UI", 12))
        self.time_label.pack(side="right")

        footer = ttk.Frame(self)
        footer.pack(fill="x", pady=(14, 0))
        self.status_label = ttk.Label(footer, text="Start typing to begin.")
        self.status_label.pack(side="left")
        ttk.Button(footer, text="New Test", command=self.new_test).pack(side="right")

    def _show_sample(self):
        self.sample_label.configure(text=self.sample)

    def _typed_text(self):
        return self.input.get("1.0", "end-1c")

    def _on_typing(self, _event=None):
        typed = self._typed_text()
        if typed and self.started_at is None:
            self.started_at = time.monotonic()
            self.running = True
            self.status_label.configure(text="Test in progress...")
        if self.started_at is not None:
            self._refresh_stats(typed)
        if len(typed) >= len(self.sample):
            self.running = False
            self.input.configure(state="disabled")
            self.status_label.configure(text="Complete! Select New Test to try again.")

    def _refresh_stats(self, typed):
        elapsed = time.monotonic() - self.started_at
        wpm, accuracy = calculate_metrics(self.sample, typed, elapsed)
        self.wpm_label.configure(text=f"WPM  {wpm:.0f}")
        self.accuracy_label.configure(text=f"Accuracy  {accuracy:.0f}%")
        self.time_label.configure(text=f"Time  {int(elapsed) // 60}:{int(elapsed) % 60:02}")

    def _update_clock(self):
        if self.running:
            self._refresh_stats(self._typed_text())
        self.after(200, self._update_clock)

    def new_test(self):
        self.sample = random.choice(PASSAGES)
        self.started_at = None
        self.running = False
        self._show_sample()
        self.input.configure(state="normal")
        self.input.delete("1.0", "end")
        self.wpm_label.configure(text="WPM  0")
        self.accuracy_label.configure(text="Accuracy  100%")
        self.time_label.configure(text="Time  0:00")
        self.status_label.configure(text="Start typing to begin.")
        self.input.focus_set()


if __name__ == "__main__":
    TypingSpeedTest().mainloop()
