import random
import time
import hashlib

def log_to_file(message):
    with open("lab/p5_sim_logs.txt", "a") as f:
        f.write(f"[{time.strftime('%H:%M:%S')}] {message}\n")

def simulate_wpa2_handshake():
    print("\n" + "="*50)
    print("MODULE 1: WPA2 4-WAY HANDSHAKE SIMULATION")
    print("="*50)
    log_to_file("Starting WPA2 Handshake Simulation")

    # 1. Setup Identities
    ssid = "SkillInfyTech_Secure"
    psk = "password123"  # The secret we want to protect
    client_mac = "AA:BB:CC:DD:EE:01"
    ap_mac = "FF:EE:DD:CC:BB:02"

    print(f"[*] Access Point: {ssid} ({ap_mac})")
    print(f"[*] Client connecting: {client_mac}\n")

    # Message 1: AP -> Client (ANonce)
    anonce = hex(random.getrandbits(256))
    print(f"[STEP 1] AP sends ANonce to Client.")
    print(f"          ANonce: {anonce[:20]}...")
    log_to_file(f"M1 sent: ANonce={anonce[:20]}")

    # Message 2: Client -> AP (SNonce + MIC)
    snonce = hex(random.getrandbits(256))
    # Simulate MIC (Message Integrity Check)
    mic = hashlib.sha256(f"{psk}{anonce}{snonce}".encode()).hexdigest()
    print(f"[STEP 2] Client derives keys and sends SNonce + MIC to AP.")
    print(f"          SNonce: {snonce[:20]}...")
    print(f"          MIC: {mic[:20]}...")
    log_to_file(f"M2 sent: SNonce={snonce[:20]}, MIC={mic[:20]}")

    # Message 3: AP -> Client (Install PTK + GTK)
    print(f"[STEP 3] AP verifies MIC and sends GTK (Group Temporal Key).")
    log_to_file("M3: GTK installation")

    # Message 4: Client -> AP (ACK)
    print(f"[STEP 4] Client sends ACK. Connection secured.")
    log_to_file("M4: Handshake ACK")

    print("\n[!] ATTACKER PERSPECTIVE:")
    print("    An attacker using aircrack-ng captures all 4 messages.")
    print("    By knowing ANonce, SNonce, and the MAC addresses, they can perform")
    print("    an OFFLINE DICTIONARY ATTACK to find the PSK.")
    print("    If (hash(candidate_psk + captured_data) == captured_MIC), the password is FOUND.")

def simulate_wep_weakness():
    print("\n" + "="*50)
    print("MODULE 2: WEP IV REUSE VULNERABILITY")
    print("="*50)
    log_to_file("Starting WEP Simulation")

    print("[*] WEP uses 24-bit Initialization Vectors (IVs).")
    print("[*] There are only 16,777,216 possible IVs.")
    
    # Simulate a busy network where IVs are reused
    packets_sent = 0
    iv_database = {}
    repeats_found = 0
    
    print("[*] Simulating high traffic on a WEP network...")
    for i in range(1, 1000001):
        iv = random.randint(0, 16777215)
        if iv in iv_database:
            repeats_found += 1
            if repeats_found <= 5:
                print(f"    [!] IV Collision! Packet {i} used IV {hex(iv)} (Already used in packet {iv_database[iv]})")
        else:
            iv_database[iv] = i
        
        if i % 250000 == 0:
            print(f"    - Processed {i} packets...")

    print(f"\n[*] Result: Found {repeats_found} IV collisions in 1 million packets.")
    print("[*] In a real attack, these collisions allow an attacker to perform")
    print("    statistical analysis (FMS/PTW attack) to recover the secret key.")
    log_to_file(f"WEP Sim: {repeats_found} collisions in 1M packets")

if __name__ == "__main__":
    simulate_wpa2_handshake()
    simulate_wep_weakness()
    print("\n" + "="*50)
    print("DONE: SIMULATION COMPLETE. Logs saved to lab/p5_sim_logs.txt")
