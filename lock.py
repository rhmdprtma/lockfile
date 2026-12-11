#!/usr/bin/env python3
# =====================================================
# TAMA LOCKFILE
# Advanced File Encryption System
# Author  : Rahmad Pratama
# GitHub  : rhmdprtma
# Brand   : Tama-ID
# Version : 1.1.0 - MUSIC EDITION
# =====================================================

import os
import sys
import time
import struct
import getpass
import subprocess
import threading
from pathlib import Path
from hashlib import pbkdf2_hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# ================= CONFIGURATION =================

APP_NAME = "TAMA LOCKFILE"
AUTHOR = "Rahmad Pratama"
GITHUB = "rhmdprtma"
BRAND = "Tama-ID"
VERSION = "1.1.0"

MAGIC = b"TAMALOCK1"
CHUNK_SIZE = 1024 * 1024
ITERATIONS = 600000

# ================= COLORS =================

R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[94m"
M = "\033[95m"
C = "\033[96m"
W = "\033[97m"
D = "\033[90m"
RESET = "\033[0m"
BOLD = "\033[1m"

# ================= MUSIC - TAMA VIBES =================

music_process = None
music_on = False
music_file = "sound.mp3"

def putar_musik():
    global music_process, music_on
    if music_on:
        return
    # Cari sound.mp3 di folder yang sama dengan lock.py
    base_dir = Path(__file__).parent
    music_path = base_dir / music_file
    # Kalau tidak ada di situ, coba di folder sekarang
    if not music_path.exists():
        music_path = Path.cwd() / music_file
    if not music_path.exists():
        return
    try:
        # mpv --loop = muter terus, --no-video = cuma suara, --really-quiet = gak ganggu tampilan
        music_process = subprocess.Popen(
            ["mpv", "--loop", "--no-video", "--really-quiet", str(music_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        music_on = True
    except FileNotFoundError:
        # mpv belum diinstall, jangan error, diam aja biar program tetap jalan
        music_on = False
    except Exception:
        music_on = False

def stop_musik():
    global music_process, music_on
    if music_process:
        try:
            music_process.terminate()
            # Tunggu bentar biar benar-benar mati
            try:
                music_process.wait(timeout=1)
            except:
                music_process.kill()
        except:
            pass
        music_process = None
    music_on = False

def toggle_musik():
    global music_on
    if music_on:
        stop_musik()
        message("Musik dimatikan. 🔇", Y)
    else:
        putar_musik()
        if music_on:
            message("Musik dinyalakan. 🎵 TAMA VIBES", G)
        else:
            message("sound.mp3 tidak ditemukan atau mpv belum diinstall!", R)
            message("Ketik di Termux: pkg install mpv", Y)
            message("Download musik: curl -L -o sound.mp3 https://raw.githubusercontent.com/rhmdprtma/lockfile/main/sound.mp3", Y)
    time.sleep(1.2)

def start_musik_auto():
    # Jalan di background biar tidak nge-block menu
    threading.Thread(target=putar_musik, daemon=True).start()

# ================= UI FUNCTIONS =================

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def line():
    print(C + "━" * 48 + RESET)

def center(text):
    print(text.center(48))

def banner():
    clear()
    print(C + BOLD)
    print(r"""
 _____ _   __  __    _    _     ___   ____ _  ______
|_   _/ | |  \/  |  / \  | |   / _ \ / ___| |/ / ___|
  | | | | | |\/| | / _ \ | |  | | | | |   | ' / |
  | | | | | |  | |/ ___ \| |__| |_| | |___| . \ |___
  |_| |_| |_|  |_/_/   \_\_____\___/ \____|_|\_\____|
""")
    print(RESET)
    line()
    center(BOLD + W + "ADVANCED FILE ENCRYPTION" + RESET)
    center(G + "AES-256-GCM SECURITY" + RESET)
    center(M + "BY TAMA-ID" + RESET)
    line()
    print(f" {W}AUTHOR  : {C}{AUTHOR}{RESET}")
    print(f" {W}GITHUB  : {C}{GITHUB}{RESET}")
    print(f" {W}VERSION : {C}{VERSION}{RESET}")
    print(f" {W}STATUS  : {G}SECURE SYSTEM{RESET}")
    # MUSIK STATUS DI BANNER - KAYA DI WEB TADI
    if music_on:
        print(f" {W}MUSIK   : {G}🎵 ON - sound.mp3{RESET}")
    else:
        print(f" {W}MUSIK   : {D}🔇 OFF - [04] untuk nyalain{RESET}")
    line()

def message(text, color=C):
    print(f"{color}[{BOLD}TAMA{RESET}{color}] {text}{RESET}")

def pause():
    input(f"\n{Y}Press ENTER to continue...{RESET}")

def format_size(size):
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(size)

    for unit in units:
        if value < 1024:
            return f"{value:.2f} {unit}"
        value /= 1024

    return f"{value:.2f} PB"

def progress(current, total):
    percent = 100 if total == 0 else min(100, current * 100 / total)
    width = 25
    filled = int(width * percent / 100)

    bar = G + "█" * filled + D + "░" * (width - filled) + RESET

    sys.stdout.write(
        f"\r {bar} {W}{percent:6.2f}%{RESET}"
    )
    sys.stdout.flush()

# ================= CRYPTOGRAPHY =================

def derive_key(password, salt):
    return pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS,
        dklen=32
    )

def get_nonce(prefix, counter):
    if counter > 0xFFFFFFFF:
        raise ValueError("File exceeds supported block count.")

    return prefix + struct.pack(">I", counter)

# ================= ENCRYPTION =================

def encrypt_file(path):
    source = Path(path).expanduser()

    if not source.is_file():
        message("File tidak ditemukan!", R)
        return

    output = Path(str(source) + ".tama")

    if output.exists():
        message("File hasil sudah tersedia!", Y)
        return

    size = source.stat().st_size

    print()
    line()
    message("ENCRYPTION PROCESS", B)
    print(f" {W}FILE   : {source.name}")
    print(f" {W}SIZE   : {format_size(size)}")
    print(f" {W}OUTPUT : {output.name}")
    line()

    password = getpass.getpass(
        f"{C} Create password : {RESET}"
    )

    confirm = getpass.getpass(
        f"{C} Confirm password: {RESET}"
    )

    if len(password) < 8:
        message("Password minimal 8 karakter!", R)
        return

    if password != confirm:
        message("Password tidak cocok!", R)
        return

    salt = os.urandom(16)
    prefix = os.urandom(8)

    header = (
        MAGIC + salt + prefix +
        struct.pack(">I", CHUNK_SIZE)
    )

    key = derive_key(password, salt)
    aes = AESGCM(key)

    print()
    message("Encrypting file...", Y)

    try:
        with open(source, "rb") as inp, open(output, "xb") as out:
            out.write(header)

            counter = 0
            processed = 0

            while True:
                chunk = inp.read(CHUNK_SIZE)

                if not chunk:
                    break

                counter += 1
                nonce = get_nonce(prefix, counter)

                encrypted = aes.encrypt(
                    nonce,
                    chunk,
                    header + b"DATA" + struct.pack(">I", counter)
                )

                out.write(struct.pack(">I", len(encrypted)))
                out.write(encrypted)

                processed += len(chunk)
                progress(processed, size)

            counter += 1
            nonce = get_nonce(prefix, counter)

            final_tag = aes.encrypt(
                nonce,
                b"",
                header + b"FINAL" + struct.pack(">I", counter)
            )

            out.write(struct.pack(">I", len(final_tag)))
            out.write(final_tag)

        print("\n")
        line()
        message("ENCRYPTION SUCCESSFUL!", G)
        print(f" {W}Encrypted : {output.name}")
        print(f" {W}Size      : {format_size(output.stat().st_size)}")
        print(f" {W}Algorithm : AES-256-GCM")
        print(f" {W}Status    : {G}PROTECTED{RESET}")
        line()
        message("Original file has been preserved.", G)

    except Exception as error:
        if output.exists():
            output.unlink()

        message(f"Encryption failed: {error}", R)

# ================= DECRYPTION =================

def decrypt_file(path):
    source = Path(path).expanduser()

    if not source.is_file():
        message("File tidak ditemukan!", R)
        return

    if not source.name.endswith(".tama"):
        message("File harus menggunakan ekstensi .tama!", R)
        return

    output = Path(str(source)[:-5])

    if output.exists():
        message("File asli sudah ada. Tidak ditimpa.", Y)
        return

    password = getpass.getpass(
        f"\n{C} Enter password: {RESET}"
    )

    print()
    line()
    message("DECRYPTION PROCESS", B)
    print(f" {W}FILE   : {source.name}")
    print(f" {W}OUTPUT : {output.name}")
    line()

    try:
        with open(source, "rb") as inp:
            header = inp.read(37)

            if len(header) != 37 or header[:9] != MAGIC:
                raise ValueError("Invalid TAMA file.")

            salt = header[9:25]
            prefix = header[25:33]

            chunk_size = struct.unpack(
                ">I", header[33:37]
            )[0]

            if chunk_size != CHUNK_SIZE:
                raise ValueError("Invalid chunk size.")

            key = derive_key(password, salt)
            aes = AESGCM(key)

            total = source.stat().st_size - 37
            processed = 0
            counter = 0
            finished = False

            print()
            message("Decrypting file...", Y)

            with open(output, "xb") as out:
                while True:
                    length_data = inp.read(4)

                    if len(length_data) != 4:
                        raise ValueError("Incomplete file.")

                    length = struct.unpack(">I", length_data)[0]

                    if length < 16 or length > CHUNK_SIZE + 16:
                        raise ValueError("Invalid block size.")

                    encrypted = inp.read(length)

                    if len(encrypted) != length:
                        raise ValueError("Corrupted data.")

                    counter += 1
                    nonce = get_nonce(prefix, counter)

                    if length == 16:
                        aes.decrypt(
                            nonce,
                            encrypted,
                            header + b"FINAL" +
                            struct.pack(">I", counter)
                        )

                        if inp.read(1):
                            raise ValueError("Unexpected trailing data.")

                        finished = True
                        break

                    decrypted = aes.decrypt(
                        nonce,
                        encrypted,
                        header + b"DATA" +
                        struct.pack(">I", counter)
                    )

                    out.write(decrypted)
                    processed += length + 4
                    progress(processed, total)

                if not finished:
                    raise ValueError("Missing final authentication tag.")

        print("\n")
        line()
        message("DECRYPTION SUCCESSFUL!", G)
        print(f" {W}Restored : {output.name}")
        print(f" {W}Size     : {format_size(output.stat().st_size)}")
        print(f" {W}Status   : {G}AUTHENTICATED{RESET}")
        line()

    except Exception:
        if output.exists():
            output.unlink()

        print()
        message("Wrong password or corrupted file!", R)

# ================= MAIN MENU =================

def main():
    # MUSIK AUTO PLAY PAS PROGRAM DIBUKA - KAYA DI WEB
    start_musik_auto()

    while True:
        banner()

        print()
        print(f" {C}[{W}01{C}] {W}🔒  ENCRYPT FILE{RESET}")
        print(f" {C}[{W}02{C}] {W}🔓  DECRYPT FILE{RESET}")
        print(f" {C}[{W}03{C}] {W}ℹ   ABOUT PROJECT{RESET}")
        # MENU MUSIK BARU
        musik_label = "🎵  MUSIK: ON - KLIK UNTUK MATIIN" if music_on else "🔇  MUSIK: OFF - KLIK UNTUK NYALAIN"
        print(f" {C}[{W}04{C}] {W}{musik_label}{RESET}")
        print(f" {C}[{W}00{C}] {R}✕   EXIT SYSTEM{RESET}")

        line()

        choice = input(f"\n {G}LOCKFILE{C}:// {RESET}").strip()

        if choice == "1" or choice == "01":
            path = input(f"\n {C}File location: {RESET}").strip()
            encrypt_file(path)
            pause()

        elif choice == "2" or choice == "02":
            path = input(f"\n {C}Encrypted file: {RESET}").strip()
            decrypt_file(path)
            pause()

        elif choice == "3" or choice == "03":
            print()
            line()
            center(BOLD + W + "TAMA LOCKFILE INFORMATION" + RESET)
            line()
            print(f" {W}Project : {C}{APP_NAME}")
            print(f" {W}Author  : {C}{AUTHOR}")
            print(f" {W}GitHub  : {C}{GITHUB}")
            print(f" {W}Brand   : {C}{BRAND}")
            print(f" {W}Version : {C}{VERSION}")
            print(f" {W}Crypto  : {C}AES-256-GCM")
            print(f" {W}KDF     : {C}PBKDF2-SHA256")
            print(f" {W}Music   : {C}sound.mp3 - TAMA VIBES")
            line()
            pause()

        elif choice == "4" or choice == "04":
            toggle_musik()
            # Balik lagi ke menu, banner bakal update status musiknya
            continue

        elif choice == "0" or choice == "00":
            stop_musik()
            clear()
            line()
            center(G + BOLD + "TAMA LOCKFILE CLOSED" + RESET)
            center(C + "THANK YOU FOR USING TAMA-ID" + RESET)
            line()
            break

        else:
            message("Invalid selection!", R)
            time.sleep(1)

# ================= START =================

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        stop_musik()
        print(f"\n\n{Y}[!] Program dihentikan.{RESET}")
