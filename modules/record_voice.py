import os
import sys
import subprocess
import numpy as np
import librosa
from pathlib import Path
import imageio_ffmpeg

# Fix import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from modules.voice_auth import encoder, USER_EMBEDDING_FILE

def convert_m4a_to_wav(m4a_path, wav_path):
    """Convert M4A ke WAV pake binary ffmpeg dari imageio_ffmpeg (tanpa butuh install Windows ffmpeg)"""
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg_exe,
        "-y",               # Overwrite file kalau udah ada
        "-i", str(m4a_path),
        "-ar", "16000",     # Sample rate 16kHz
        "-ac", "1",         # Mono channel
        str(wav_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

def enroll_multiple_voices(file_list):
    """Mereset dan menggabungkan variasi sampel suara menjadi 1 master voiceprint"""
    embeddings = []

    print("\n=== MULAI PROSES PENDAFTARAN VARIASI SUARA ===")
    
    for filename in file_list:
        file_path = BASE_DIR / filename
        if not file_path.exists():
            print(f"[Warning]: File '{filename}' gak ditemukan di folder root, dilewati...")
            continue
            
        print(f"-> Memproses '{filename}'...")
        temp_wav = BASE_DIR / f"temp_{file_path.stem}.wav"
        
        try:
            # Convert m4a ke temp wav via imageio_ffmpeg
            convert_m4a_to_wav(file_path, temp_wav)
            
            # Load audio via librosa
            audio_data, _ = librosa.load(str(temp_wav), sr=16000)
            
            # Extract embedding
            embed = encoder.embed_utterance(audio_data)
            embeddings.append(embed)
            print(f"   [OK] '{filename}' berhasil di-extract!")
            
        except Exception as e:
            print(f"   [Error] Gagal membaca '{filename}': {e}")
        finally:
            # Bersihkan file temp wav
            if temp_wav.exists():
                os.remove(temp_wav)

    if not embeddings:
        print("\n[Error]: Gak ada file audio yang berhasil diproses, boss!")
        return

    # Hitung rata-rata (mean) dari seluruh variasi suara
    master_embedding = np.mean(embeddings, axis=0)
    
    # Timpa/Buat ulang file my_voice.npy
    np.save(USER_EMBEDDING_FILE, master_embedding)
    print(f"\n[SUKSES TOTAL]: File '{USER_EMBEDDING_FILE.name}' berhasil diperbarui dari {len(embeddings)} sampel suara!")

if __name__ == "__main__":
    DAFTAR_SUARA = [
        "suara1.m4a",
        "suara2.m4a",
        "suara3.m4a",
        "suara4.m4a"
    ]
    enroll_multiple_voices(DAFTAR_SUARA)