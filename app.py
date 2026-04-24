from flask import Flask, render_template, request, redirect, url_for
from logic.expert_engine import diagnose_fatigue, SYMPTOMS_DB

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Mengambil list value dari checkbox yang dicentang oleh pengguna
        selected_symptoms = request.form.getlist('symptoms')
        
        # Mengirim fakta ke mesin inferensi
        diagnosis = diagnose_fatigue(selected_symptoms)
        
        # Merender ulang halaman dengan membawa hasil diagnosis
        return render_template('index.html', 
                               symptoms=SYMPTOMS_DB, 
                               result=diagnosis, 
                               selected=selected_symptoms)
    
    # Jika request method GET (Halaman pertama kali dibuka)
    return render_template('index.html', symptoms=SYMPTOMS_DB, result=None, selected=[])

@app.route('/reset')
def reset():
    # Mengembalikan pengguna ke halaman awal tanpa data
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)