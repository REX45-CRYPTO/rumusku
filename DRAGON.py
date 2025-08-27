#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prediksi 2D – CLI Modern Edition
Author : You
Python : 3.7+
"""

import itertools
import os
import random
import sys
import time
from typing import List

# ──────────────────────────────────────────────────────────────
# ANSI color & style helpers
# ──────────────────────────────────────────────────────────────
RESET = "\033[0m"

def colored(text: str, color: str = "white", style: str = "normal") -> str:
    styles = {
        "normal": 0,
        "bold": 1,
        "dim": 2,
        "italic": 3,
        "underline": 4,
    }
    colors = {
        "red": 31,
        "green": 32,
        "yellow": 33,
        "blue": 34,
        "magenta": 35,
        "cyan": 36,
        "white": 37,
        "bright_red": 91,
        "bright_green": 92,
        "bright_yellow": 93,
        "bright_blue": 94,
        "bright_magenta": 95,
        "bright_cyan": 96,
    }
    s = styles.get(style, 0)
    c = colors.get(color, 37)
    return f"\033[{s};{c}m{text}{RESET}"

def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")

# ──────────────────────────────────────────────────────────────
# Banner ASCII
# ──────────────────────────────────────────────────────────────
BANNER = colored(
    r"""
  ____       _      _____ _  __   ____  ____  ____  _____
 |  _ \ ___ | |_   |_   _| |/ /  |  _ \| __ )|  _ \| ____|
 | |_) / _ \| __|    | | | ' /   | | | |  _ \| | | |  _|
 |  _ < (_) | |_     | | | . \   | |_| | |_) | |_| | |___
 |_| \_\___/ \__|    |_| |_|\_\  |____/|____/|____/|_____|
""",
    "cyan",
    "bold",
)

# ──────────────────────────────────────────────────────────────
# Data asli Anda (tanpa perubahan logika)
# ──────────────────────────────────────────────────────────────
tabel_ekor_abadi = {
    0: [4, 6, 8, 1, 3, 7],
    1: [3, 5, 9, 2, 4, 8],
    2: [0, 6, 4, 7, 5, 9],
    3: [1, 7, 2, 8, 9, 0],
    4: [0, 2, 6, 1, 5, 9],
    5: [1, 3, 6, 4, 0, 2],
    6: [0, 4, 8, 1, 7, 9],
    7: [1, 3, 5, 2, 4, 8],
    8: [0, 6, 4, 7, 5, 9],
    9: [1, 5, 7, 0, 2, 6],
}

tabel_besar = {
    0: [13, 26, 3, 37, 38, 39, 61, 86, 63, 97, 98, 99, 64, 29, 6, 43, 53, 66, 19, 65, 90, 76, 32, 33, 49, 59, 69],
    1: [1, 14, 15, 2, 27, 3, 13, 87, 37, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87, 28, 89, 76],
    2: [3, 1, 4, 15, 2, 27, 1, 2, 3, 1, 14, 15, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87],
    3: [5, 2, 1, 1, 3, 1, 14, 15, 37, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87, 28, 89, 76, 91],
    4: [2, 7, 1, 2, 3, 1, 14, 15, 37, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87, 28, 89],
    5: [1, 2, 3, 1, 14, 15, 37, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87, 28, 89, 76, 91, 74, 91],
    6: [1, 14, 15, 37, 50, 75, 61, 61, 85, 13, 39, 13, 87, 97, 74, 87, 28, 89, 76, 91, 74, 91, 64],
    7: [1, 3, 5, 2, 4, 8, 13, 25, 37, 49, 61, 73, 85, 97, 2, 14, 26, 38, 50, 62, 74, 86, 98, 7, 19, 31, 43, 55, 67, 79, 91],
    8: [0, 6, 4, 7, 5, 9, 6, 18, 30, 42, 54, 66, 78, 90, 8, 20, 32, 44, 56, 68, 80, 92, 15, 27, 39],
    9: [1, 5, 7, 0, 2, 6, 9, 21, 33, 45, 57, 69, 81, 93, 4, 16, 28, 40, 52, 64, 76, 88],
}

mistik_baru = {0: 8, 1: 7, 2: 6, 3: 9, 4: 5}
mistik_lama = {0: 1, 2: 5, 3: 8, 4: 7, 6: 9}

# ──────────────────────────────────────────────────────────────
# Fungsi inti (tanpa perubahan logika)
# ──────────────────────────────────────────────────────────────
def variasi_mistik(angka_str: str) -> set:
    digit1 = int(angka_str[0])
    digit2 = int(angka_str[1])
    options1 = {str(digit1)}
    if digit1 in mistik_baru:
        options1.add(str(mistik_baru[digit1]))
    if digit1 in mistik_lama:
        options1.add(str(mistik_lama[digit1]))
    options2 = {str(digit2)}
    if digit2 in mistik_baru:
        options2.add(str(mistik_baru[digit2]))
    if digit2 in mistik_lama:
        options2.add(str(mistik_lama[digit2]))
    return {''.join(pair) for pair in itertools.product(options1, options2)}

def generate_angka_2d(previous_full: str = "5287") -> List[str]:
    hasil_set = set()
    as_ = int(previous_full[0])
    kepala = int(previous_full[1])
    ekor_sebelumnya = int(previous_full[3])
    sum_h = as_ + kepala
    sum_str = str(sum_h % 10).zfill(1)
    variasi_sum = variasi_mistik(sum_str + "0")
    additional_digits = {int(v[0]) for v in variasi_sum}
    possible_ekor_main = tabel_ekor_abadi.get(ekor_sebelumnya, [])
    kandidat_angka = []
    for main in possible_ekor_main:
        kandidat_angka.extend(tabel_besar.get(main, []))
    kandidat_plus_kebalik = set(kandidat_angka)
    for ang in kandidat_angka:
        ang_str = str(ang).zfill(2)
        kebalik = int(ang_str[::-1])
        kandidat_plus_kebalik.add(kebalik)
    for digit in additional_digits:
        for e in possible_ekor_main:
            new_ang = digit * 10 + e
            kandidat_plus_kebalik.add(new_ang)
            kandidat_plus_kebalik.add((e * 10) + digit)
    for ang in kandidat_plus_kebalik:
        ang_str = str(ang).zfill(2)
        for var in variasi_mistik(ang_str):
            hasil_set.add(var.zfill(2))
            hasil_set.add(var[::-1].zfill(2))

    # 🔒 PASTIKAN HASIL SELALU 90 ANGKA
    result = sorted(hasil_set)
    if len(result) < 90:
        # Tambahkan angka acak yang belum ada sampai 90
        existing = set(result)
        while len(result) < 90:
            rand = random.randint(0, 99)
            rand_str = str(rand).zfill(2)
            if rand_str not in existing:
                result.append(rand_str)
                existing.add(rand_str)
    elif len(result) > 90:
        # Potong hingga 90
        result = result[:90]

    return result
# ──────────────────────────────────────────────────────────────
# Animasi loading simpel
# ──────────────────────────────────────────────────────────────
def loading_animation(duration: float = 1.2):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    for _ in range(int(duration * 10)):
        sys.stdout.write("\r" + colored(frames[_ % len(frames)], "cyan") + " Sedang memproses...")
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write("\r" + " " * 50 + "\r")

# ──────────────────────────────────────────────────────────────
# Menu interaktif
# ──────────────────────────────────────────────────────────────
def menu() -> None:
    while True:
        clear_screen()
        print(BANNER)
        print(colored("\n [1] Prediksi 2D baru", "bright_green"))
        print(colored(" [2] Keluar\n", "bright_red"))
        choice = input(colored("Pilih menu: ", "yellow")).strip()
        if choice == "1":
            previous = input(colored("\nMasukkan 4 digit hasil sebelumnya (contoh 5287): ", "cyan")).strip()
            if not previous.isdigit() or len(previous) != 4:
                print(colored("Input harus 4 digit angka!", "red"))
                input(colored("\nTekan Enter untuk kembali...", "dim"))
                continue
            loading_animation()
            result = generate_angka_2d(previous)
            clear_screen()
            print(BANNER)
            print(colored(f"\n✅ Total angka 2D hasil prediksi: {len(result)}", "green", "bold"))
            # Pretty print 10 kolom
            for idx, val in enumerate(result, 1):
                end = "\n" if idx % 10 == 0 else " "
                print(colored(f"{val}", "bright_blue"), end=end)
            if len(result) % 10:
                print()
            input(colored("\n\nTekan Enter untuk kembali ke menu...", "dim"))
        elif choice == "2":
            print(colored("\nTerima kasih! Sampai jumpa 👋", "bright_yellow"))
            break
        else:
            print(colored("Pilihan tidak valid!", "red"))
            input(colored("\nTekan Enter untuk coba lagi...", "dim"))

# ──────────────────────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(colored("\n\nProgram dihentikan paksa.", "red"))