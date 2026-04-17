import random
import time
import hashlib
from colorama import init, Fore, Style

# Initialize Colorama
init(autoreset=True)

def log_to_file(message):
    try:
        if not os.path.exists("lab"):
            os.makedirs("lab")
        with open("lab/p5_sim_logs.txt", "a") as f:
            f.write(f"[{time.strftime('%H:%M:%S')}] {message}\n")
    except:
        pass

def print_header(title):
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}{Style.BRIGHT}{title.center(60)}")
    print(f"{Fore.CYAN}{'='*60}")

def simulate_wpa2_handshake():
    print_header("MODULE 1: WPA2 4-WAY HANDSHAKE SIMULATION")
    log_to_file("Starting WPA2 Handshake Simulation")

    ssid = "SkillInfyTech_Secure"
    psk = "password123"
    client_mac = "AA:BB:CC:DD:EE:01"
    ap_mac = "FF:EE:DD:CC:BB:02"

    print(f"{Fore.YELLOW}[*] Access Point: {Fore.WHITE}{ssid} ({ap_mac})")
    print(f"{Fore.YELLOW}[*] Client connecting: {Fore.WHITE}{client_mac}\n")

    # Step 1
    anonce = hex(random.getrandbits(256))
    print(f"{Fore.GREEN}[STEP 1]{Fore.WHITE} AP sends ANonce to Client.")
    print(f"         ANonce: {Fore.BLUE}{anonce[:24]}...")
    
    # Step 2
    snonce = hex(random.getrandbits(256))
    mic = hashlib.sha256(f"{psk}{anonce}{snonce}".encode()).hexdigest()
    print(f"{Fore.GREEN}[STEP 2]{Fore.WHITE} Client derives keys and sends SNonce + MIC to AP.")
    print(f"         SNonce: {Fore.BLUE}{snonce[:24]}...")
    print(f"         MIC:    {Fore.RED}{mic[:24]}...")
    
    # Step 3
    print(f"{Fore.GREEN}[STEP 3]{Fore.WHITE} AP verifies MIC and sends GTK (Group Temporal Key).")
    
    # Step 4
    print(f"{Fore.GREEN}[STEP 4]{Fore.WHITE} Client sends ACK. {Fore.CYAN}Connection secured.")

    print(f"\n{Fore.MAGENTA}[!] ATTACKER PERSPECTIVE:")
    print(f"    {Fore.WHITE}An attacker using aircrack-ng captures all 4 messages.")
    print(f"    {Fore.WHITE}By knowing ANonce, SNonce, and the MAC addresses, they can perform")
    print(f"    {Fore.WHITE}an {Fore.RED}OFFLINE DICTIONARY ATTACK{Fore.WHITE} to find the PSK.")
    print(f"    {Fore.WHITE}If {Fore.YELLOW}hash(candidate_psk + captured_data) == captured_MIC{Fore.WHITE}, password is {Fore.RED}FOUND.")

def simulate_wep_weakness():
    print_header("MODULE 2: WEP IV REUSE VULNERABILITY")
    log_to_file("Starting WEP Simulation")

    print(f"{Fore.YELLOW}[*] WEP uses 24-bit Initialization Vectors (IVs).")
    print(f"{Fore.YELLOW}[*] There are only 16,777,216 possible IVs.")
    print(f"{Fore.BLUE}[*] Simulating high traffic on a WEP network...")
    
    iv_database = {}
    repeats_found = 0
    total_packets = 1000000
    
    for i in range(1, total_packets + 1):
        iv = random.randint(0, 16777215)
        if iv in iv_database:
            repeats_found += 1
            if repeats_found <= 5:
                print(f"    {Fore.RED}[!] IV Collision! {Fore.WHITE}Packet {i} used IV {Fore.YELLOW}{hex(iv)} {Fore.WHITE}(Used in packet {iv_database[iv]})")
        else:
            iv_database[iv] = i
        
        if i % 250000 == 0:
            print(f"    {Fore.WHITE}- Processed {i} packets...")

    print(f"\n{Fore.CYAN}[*] Result: {Fore.WHITE}Found {Fore.RED}{repeats_found} {Fore.WHITE}IV collisions in 1 million packets.")
    print(f"{Fore.YELLOW}[*] {Fore.WHITE}These collisions allow an attacker to perform statistical analysis")
    print(f"    {Fore.WHITE}(FMS/PTW attack) to recover the secret key.")

if __name__ == "__main__":
    import os
    simulate_wpa2_handshake()
    simulate_wep_weakness()
    print(f"\n{Fore.GREEN}{'='*60}")
    print(f"{Fore.GREEN}{Style.BRIGHT}{'SIMULATION COMPLETE'.center(60)}")
    print(f"{Fore.GREEN}{'='*60}")
    print(f"\n{Fore.WHITE}Logs saved to: {Fore.BLUE}lab/p5_sim_logs.txt")
