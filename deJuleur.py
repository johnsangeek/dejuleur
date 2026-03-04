#!/usr/bin/env python3
"""
Script pour scanner et supprimer les fichiers musicaux de Jul
Supporte les formats: MP3, M4A, FLAC, WAV, AAC, OGG, WMA
Les fichiers sont envoyés à la Corbeille (récupérables)
"""

import os
import sys
import re
from pathlib import Path
from mutagen import File
from mutagen.easyid3 import EasyID3
from mutagen.mp4 import MP4
from mutagen.flac import FLAC
import subprocess

# Extensions audio supportées
AUDIO_EXTENSIONS = {'.mp3', '.m4a', '.flac', '.wav', '.aac', '.ogg', '.wma'}

def get_audio_metadata(filepath):
    """Extrait les métadonnées d'un fichier audio"""
    try:
        audio = File(filepath, easy=True)
        if audio is None:
            return None
        
        artist = ""
        album = ""
        title = ""
        
        if isinstance(audio, (EasyID3, FLAC)):
            artist = ", ".join(audio.get('artist', []))
            album = ", ".join(audio.get('album', []))
            title = ", ".join(audio.get('title', []))
        elif isinstance(audio, MP4):
            artist = ", ".join(audio.get('\xa9ART', []))
            album = ", ".join(audio.get('\xa9alb', []))
            title = ", ".join(audio.get('\xa9nam', []))
        else:
            # Fallback pour autres formats
            artist = str(audio.get('artist', [''])[0]) if 'artist' in audio else ""
            album = str(audio.get('album', [''])[0]) if 'album' in audio else ""
            title = str(audio.get('title', [''])[0]) if 'title' in audio else ""
        
        return {
            'artist': artist.lower(),
            'album': album.lower(),
            'title': title.lower()
        }
    except Exception as e:
        return None

def is_exact_jul(text):
    """Vérifie si 'Jul' apparaît comme mot complet (pas dans Julien, Jules, etc.)"""
    if not text:
        return False
    
    # Cherche 'jul' comme mot complet (avec des limites de mots)
    # \b = limite de mot (espace, tiret, underscore, début/fin, etc.)
    pattern = r'\bjul\b'
    return bool(re.search(pattern, text.lower()))

def is_jul_file(filepath):
    """Vérifie si un fichier est lié à Jul (mot exact uniquement) - VERSION RAPIDE"""
    filename = os.path.basename(filepath).lower()
    
    # Vérifie uniquement le nom de fichier (pas de lecture métadonnées = ultra rapide)
    if is_exact_jul(filename):
        return True, f"Nom de fichier: {os.path.basename(filepath)}"
    
    return False, None

def scan_directory(directory):
    """Scanne un dossier récursivement pour trouver les fichiers de Jul"""
    jul_files = []
    total_files = 0
    
    print(f"\n🔍 Scan de: {directory}")
    print("=" * 60)
    
    # Compte d'abord tous les fichiers audio pour la progression
    print("⏳ Comptage des fichiers audio...")
    all_audio_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in AUDIO_EXTENSIONS:
                all_audio_files.append(os.path.join(root, file))
    
    total_audio = len(all_audio_files)
    print(f"📁 {total_audio} fichiers audio à scanner")
    print("🎭 Lancement de la jauge de culturation...\n")
    
    # Scan avec indicateur de progression
    for idx, filepath in enumerate(all_audio_files, 1):
        total_files += 1
        
        # Affiche la progression tous les 10 fichiers ou si c'est le dernier
        if idx % 10 == 0 or idx == total_audio:
            percentage = (idx / total_audio) * 100
            print(f"🎭 Jauge de culturation: {idx}/{total_audio} ({percentage:.1f}%) - {len(jul_files)} menaces détectées", end='\r')
        
        is_jul, reason = is_jul_file(filepath)
        
        if is_jul:
            jul_files.append({
                'path': filepath,
                'reason': reason,
                'size': os.path.getsize(filepath)
            })
            # Efface la ligne de progression et affiche le fichier trouvé
            print(" " * 100, end='\r')  # Efface la ligne
            print(f"⚠️  Menace culturelle détectée: {filepath}")
            print(f"  └─ {reason}")
    
    # Ligne vide après la progression
    print()
    print(f"\n📊 {total_files} fichiers audio scannés")
    print(f"⚠️  {len(jul_files)} menaces culturelles identifiées")
    
    return jul_files

def format_size(size_bytes):
    """Formate la taille en octets vers un format lisible"""
    for unit in ['o', 'Ko', 'Mo', 'Go']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} To"

def display_results(jul_files):
    """Affiche les résultats de manière claire"""
    if not jul_files:
        print("\n✨ Aucun fichier de Jul trouvé!")
        return
    
    print("\n" + "=" * 60)
    print("📋 RÉCAPITULATIF DES FICHIERS TROUVÉS")
    print("=" * 60)
    
    total_size = sum(f['size'] for f in jul_files)
    
    for i, file_info in enumerate(jul_files, 1):
        print(f"\n{i}. {file_info['path']}")
        print(f"   Raison: {file_info['reason']}")
        print(f"   Taille: {format_size(file_info['size'])}")
    
    print("\n" + "=" * 60)
    print(f"📦 Total: {len(jul_files)} fichiers")
    print(f"💾 Espace à libérer: {format_size(total_size)}")
    print("=" * 60)

def confirm_deletion():
    """Demande confirmation pour la suppression"""
    print("\n💊 TRAITEMENT CULTUREL DISPONIBLE")
    print("=" * 60)
    print("⚕️  Prêt(e) à supprimer ça et dire bonjour à la culture ?")
    print("🎭 Ton oreille musicale te remerciera...")
    print("=" * 60)
    
    while True:
        response = input("\n🗑️  Lancer le traitement médical? (oui/non): ").lower().strip()
        if response in ['oui', 'o', 'yes', 'y']:
            print("\n✨ Excellent choix ! Tes oreilles vont renaître ! 🎶")
            return True
        elif response in ['non', 'n', 'no']:
            print("\n😔 Dommage... Le traitement reste disponible quand tu veux.")
            return False
        else:
            print("⚠️  Réponse invalide. Tapez 'oui' ou 'non'")

def delete_files(jul_files):
    """Envoie les fichiers à la Corbeille avec compte-rendu"""
    print("\n🗑️  Envoi à la Corbeille en cours...")
    print("=" * 60)
    
    moved_count = 0
    failed_count = 0
    
    for file_info in jul_files:
        try:
            # Utilise la commande macOS pour envoyer à la Corbeille
            subprocess.run(['osascript', '-e', 
                          f'tell application "Finder" to delete POSIX file "{file_info["path"]}"'],
                          check=True, capture_output=True)
            moved_count += 1
            print(f"✓ Envoyé à la Corbeille: {os.path.basename(file_info['path'])}")
        except Exception as e:
            failed_count += 1
            print(f"✗ Erreur: {os.path.basename(file_info['path'])} - {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"✅ {moved_count} fichiers envoyés à la Corbeille")
    if failed_count > 0:
        print(f"⚠️  {failed_count} fichiers non déplacés (erreur)")
    print("♻️  Tu peux les récupérer depuis la Corbeille si besoin!")
    print("=" * 60)

def main():
    print("🎵 NETTOYEUR DE MUSIQUE JUL")
    print("=" * 60)
    
    # Demande les dossiers à scanner
    print("\nEntrez les chemins des dossiers à scanner (un par ligne)")
    print("Appuyez sur Entrée deux fois pour terminer la saisie")
    print("Exemple: /Users/ton_nom/Music/DJ")
    
    directories = []
    while True:
        path = input(f"\nDossier {len(directories) + 1}: ").strip()
        if not path:
            if directories:
                break
            else:
                print("⚠️  Vous devez entrer au moins un dossier")
                continue
        
        if os.path.isdir(path):
            directories.append(path)
            print(f"✓ Ajouté: {path}")
        else:
            print(f"⚠️  Dossier invalide: {path}")
    
    # Scan de tous les dossiers
    all_jul_files = []
    for directory in directories:
        jul_files = scan_directory(directory)
        all_jul_files.extend(jul_files)
    
    # Affichage des résultats globaux
    print("\n" + "=" * 60)
    print("📋 RÉCAPITULATIF GLOBAL")
    print("=" * 60)
    
    if not all_jul_files:
        print("\n✨ Aucun fichier de Jul trouvé!")
        print("\n👋 Au revoir!")
        return
    
    total_size = sum(f['size'] for f in all_jul_files)
    
    for i, file_info in enumerate(all_jul_files, 1):
        print(f"\n{i}. {file_info['path']}")
        print(f"   Raison: {file_info['reason']}")
        print(f"   Taille: {format_size(file_info['size'])}")
    
    print("\n" + "=" * 60)
    print(f"📦 Total: {len(all_jul_files)} fichiers")
    print(f"💾 Espace à libérer: {format_size(total_size)}")
    print("=" * 60)
    
    # Confirmation et suppression
    if confirm_deletion():
        delete_files(all_jul_files)
        print("\n✨ Traitement terminé! Les fichiers sont dans la Corbeille.")
    else:
        print("\n🚫 Traitement annulé. Aucun fichier n'a été déplacé.")
    
    print("\n👋 Au revoir!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🚫 Opération annulée par l'utilisateur")
        sys.exit(0)