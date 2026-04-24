# BASIS PENGETAHUAN: Database 20 Gejala
SYMPTOMS_DB = [
    {'id': 'mata_lelah', 'label': 'Mata lelah atau buram', 'category': 'Fisik', 'icon': '👁️'},
    {'id': 'nyeri_otot', 'label': 'Nyeri otot, bahu, punggung', 'category': 'Fisik', 'icon': '💪'},
    {'id': 'sakit_kepala', 'label': 'Sakit kepala berkelanjutan', 'category': 'Fisik', 'icon': '🤕'},
    {'id': 'jantung_debar', 'label': 'Jantung berdebar lebih cepat', 'category': 'Fisik', 'icon': '🫀'}, 
    {'id': 'pencernaan_buruk', 'label': 'Mual atau masalah lambung', 'category': 'Fisik', 'icon': '🤢'}, 
    {'id': 'pusing_lemas', 'label': 'Sering merasa pusing/lemas', 'category': 'Fisik', 'icon': '💫'},
    {'id': 'berat_badan', 'label': 'Perubahan berat badan drastis', 'category': 'Fisik', 'icon': '⚖️'},

    {'id': 'sulit_fokus', 'label': 'Sulit fokus/konsentrasi', 'category': 'Mental', 'icon': '🧠'},
    {'id': 'mudah_marah', 'label': 'Sensitif dan mudah marah', 'category': 'Mental', 'icon': '💢'},
    {'id': 'turun_motivasi', 'label': 'Kehilangan motivasi', 'category': 'Mental', 'icon': '📉'},
    {'id': 'cemas_berlebih', 'label': 'Cemas tanpa sebab jelas', 'category': 'Mental', 'icon': '😟'},
    {'id': 'mudah_lupa', 'label': 'Sering lupa hal-hal kecil', 'category': 'Mental', 'icon': '❓'},
    {'id': 'merasa_hampa', 'label': 'Merasa hampa atau kosong', 'category': 'Mental', 'icon': '🌫️'},
    {'id': 'pesimis', 'label': 'Menjadi sangat sinis/pesimis', 'category': 'Mental', 'icon': '🌧️'},

    {'id': 'gangguan_tidur', 'label': 'Gangguan tidur (insomnia)', 'category': 'Perilaku', 'icon': '🛌'},
    {'id': 'turun_produktivitas', 'label': 'Penurunan produktivitas', 'category': 'Perilaku', 'icon': '📊'},
    {'id': 'nafsu_makan', 'label': 'Pola makan tidak teratur', 'category': 'Perilaku', 'icon': '🍽️'},
    {'id': 'isolasi_sosial', 'label': 'Menarik diri dari pergaulan', 'category': 'Perilaku', 'icon': '🚪'},
    {'id': 'menunda_kerja', 'label': 'Sering menunda pekerjaan', 'category': 'Perilaku', 'icon': '⏳'},
    {'id': 'doomscrolling', 'label': 'Scroll sosmed berlebihan', 'category': 'Perilaku', 'icon': '📱'}
]

def diagnose_fatigue(selected_symptoms):
    """
    MESIN INFERENSI - FORWARD CHAINING
    """
    symptom_count = len(selected_symptoms)

    if symptom_count == 0:
        return {
            'error': True,
            'message': "Silakan pilih setidaknya satu gejala untuk dianalisis."
        }

    # BASIS ATURAN (Disesuaikan untuk 20 gejala)
    if symptom_count >= 12:
        diagnosis_level = 'BERAT'
    elif symptom_count >= 6:
        diagnosis_level = 'SEDANG'
    else:
        diagnosis_level = 'RINGAN'

    # KESIMPULAN
    if diagnosis_level == 'BERAT':
        return {
            'error': False,
            'level': 'Kelelahan Berat (Burnout)',
            'riskScore': 90,
            'color': '#FFB5A7', 
            'icon': '🫂',
            'recommendations': [
                'Pertimbangkan untuk konsultasi dengan profesional (psikolog/dokter).',
                'Ambil cuti atau luangkan "me time" secara penuh untuk memulihkan diri.',
                'Lakukan perubahan pola hidup total (evaluasi jam tidur, beban kerja, dan nutrisi).'
            ]
        }
    elif diagnosis_level == 'SEDANG':
        return {
            'error': False,
            'level': 'Kelelahan Sedang',
            'riskScore': 50,
            'color': '#CDB4DB', 
            'icon': '🔋',
            'recommendations': [
                'Lakukan manajemen waktu yang lebih terstruktur.',
                'Pastikan tidur lebih awal dari biasanya malam ini.',
                'Lakukan aktivitas fisik ringan seperti jalan kaki di sore hari.'
            ]
        }
    else:
        return {
            'error': False,
            'level': 'Kelelahan Ringan',
            'riskScore': 20,
            'color': '#A2D2FF',
            'icon': '🍵',
            'recommendations': [
                'Ambil istirahat singkat (5-10 menit) dari pekerjaan Anda.',
                'Minum segelas air putih dan konsumsi camilan sehat.',
                'Lakukan stretching atau peregangan ringan di tempat duduk.'
            ]
        }