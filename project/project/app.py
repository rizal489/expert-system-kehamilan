from flask import Flask, render_template, request

app = Flask(__name__)

def diagnosis(data):
    if not data.get("terlambat_haid"):
        return "Tidak Hamil"

    if data.get("mual"):
        if data.get("pusing"):
            if data.get("nyeri_payudara"):
                if data.get("tes_pack"):
                    return "Hamil"
                else:
                    return "Kemungkinan besar hamil, cek dokter"
            else:
                if data.get("tes_pack"):
                    return "Hamil"
                else:
                    return "Perlu pemeriksaan lanjut"
        else:
            if data.get("nafsu_makan"):
                if data.get("tes_pack"):
                    return "Hamil"
                else:
                    return "Perlu pemeriksaan lanjut"
            else:
                return "Kemungkinan kecil hamil"
    else:
        if data.get("lelah"):
            if data.get("nyeri_payudara"):
                if data.get("tes_pack"):
                    return "Hamil"
                else:
                    return "Perlu pemeriksaan lanjut"
            else:
                return "Kemungkinan kecil hamil"
        else:
            return "Kemungkinan kecil hamil"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = {
            "terlambat_haid": request.form.get("terlambat_haid") == "yes",
            "mual": request.form.get("mual") == "yes",
            "pusing": request.form.get("pusing") == "yes",
            "nyeri_payudara": request.form.get("nyeri_payudara") == "yes",
            "tes_pack": request.form.get("tes_pack") == "yes",
            "nafsu_makan": request.form.get("nafsu_makan") == "yes",
            "lelah": request.form.get("lelah") == "yes",
        }

        hasil = diagnosis(data)
        return render_template("result.html", hasil=hasil)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)