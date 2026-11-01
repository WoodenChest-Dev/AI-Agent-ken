import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav
from pathlib import Path
import os

encoder = VoiceEncoder()
# Arahkan Path ke folder utama (root) KenAI biar ga kebingungan lokasi file .npy
BASE_DIR = Path(__file__).resolve().parent.parent
USER_EMBEDDING_FILE = BASE_DIR / "my_voice.npy"

def enroll_user_voice(audio_file_path):
    """Simpan sampel suara master lu"""
    wav = preprocess_wav(Path(audio_file_path))
    embed = encoder.embed_utterance(wav)
    np.save(USER_EMBEDDING_FILE, embed)
    print(f"[Voice Auth]: Profile suara berhasil disimpan di {USER_EMBEDDING_FILE}, boss!")

def verify_speaker(audio_file_path, threshold=0.55):  # Lower dikit ke 0.75 biar ga kelewatan tegas
    """Verifikasi apakah suara yang masuk itu beneran vokal lu"""
    try:
        if not USER_EMBEDDING_FILE.exists():
            # Kalau file .npy belum dibuat, kasih peringatan jelas di terminal
            print("[Voice Auth Warning]: File 'my_voice.npy' BELUM ADA! Jalankan record_voice.py dulu!")
            return True  
            
        user_embed = np.load(USER_EMBEDDING_FILE)
        wav = preprocess_wav(Path(audio_file_path))
        test_embed = encoder.embed_utterance(wav)
        
        # Hitung skor kemiripan
        similarity = np.dot(user_embed, test_embed) / (np.linalg.norm(user_embed) * np.linalg.norm(test_embed))
        print(f"[Voice Match Score]: {similarity:.2f}")
        
        return similarity >= threshold
    except Exception as e:
        print(f"[Voice Auth Error]: {e}")
        return True