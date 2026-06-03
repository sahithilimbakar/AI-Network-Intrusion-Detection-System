from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    try:
        with open("../stats.txt", "r") as f:
            data = f.read()

        packets, attacks = data.split(",")

    except:
        packets = 0
        attacks = 0

    packets = int(packets)
    attacks = int(attacks)

    normal = packets - attacks

    if packets > 0:
        attack_percent = round((attacks / packets) * 100, 2)
        health = round((normal / packets) * 100, 2)
    else:
        attack_percent = 0
        health = 100

    return render_template(
        "index.html",
        packets=packets,
        normal=normal,
        attacks=attacks,
        attack_percent=attack_percent,
        health=health
    )

if __name__ == "__main__":
    app.run(debug=True)