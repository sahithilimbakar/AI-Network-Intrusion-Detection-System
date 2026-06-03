from scapy.all import *
import joblib
import pandas as pd

model = joblib.load("model/nids_model.pkl")

packets = 0
attacks = 0

def process_packet(packet):
    
    global packets
    global attacks

    packets += 1

    try:
        length = len(packet)

        protocol = 1

        if packet.haslayer(UDP):
            protocol = 2

        sample = pd.DataFrame({
            "Packet_Length":[length],
            "Protocol":[protocol]
        })

        prediction = model.predict(sample)

        if prediction[0] == 1:

        attacks += 1

        print("⚠ ATTACK DETECTED")

        with open("alerts.txt","a") as f:
        f.write("⚠ ATTACK DETECTED\n")

        else:

    print("✓ NORMAL TRAFFIC")

    with open("alerts.txt","a") as f:
        f.write("✓ NORMAL TRAFFIC\n")
                  
        with open("stats.txt","w") as f:
            f.write(f"{packets},{attacks}")

    except:
        pass

print("Monitoring Network...")

sniff(prn=process_packet, store=False)