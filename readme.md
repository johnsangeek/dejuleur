# 🎭 Nettoyeur Musical Jul

Script Python pour scanner et supprimer automatiquement tous les fichiers musicaux de Jul sur macOS.

## 🎯 Fonctionnalités

- ✅ Scan récursif de dossiers (scanne tous les sous-dossiers)
- ✅ Détection du mot **"Jul"** exact uniquement (ignore Julien, Jules, etc.)
- ✅ Scan ultra-rapide (noms de fichiers uniquement, pas de métadonnées)
- ✅ Jauge de culturation en temps réel 🎭
- ✅ Affiche l'espace disque à libérer
- ✅ **Envoi à la Corbeille** (pas de suppression définitive !)
- ✅ Demande de confirmation avant suppression
- ✅ Support de tous les formats audio courants

## 📦 Formats Audio Supportés

- MP3
- M4A
- FLAC
- WAV
- AAC
- OGG
- WMA

## 🔧 Installation

### Prérequis
- macOS
- Python 3 (normalement déjà installé sur Mac)

### Installation de la bibliothèque

Ouvre le Terminal et tape :

```bash
pip3 install mutagen
```

## 🚀 Utilisation

### 1. Enregistre le script

Copie le code dans un fichier, par exemple `deJuleur.py`

### 2. Lance le script

```bash
python3 deJuleur.py
```

### 3. Suis les instructions

Le script te demandera :
1. Les dossiers à scanner (un par ligne)
   - Exemple : `/Users/ton_nom/Music/DJ`
   - Appuie sur Entrée deux fois pour terminer la saisie

2. La jauge de culturation s'affichera en temps réel :
   ```
   🎭 Jauge de culturation: 145/1000 (14.5%) - 8 menaces détectées
   ```

3. Le script affiche un récapitulatif :
   ```
   📦 Total: 12 fichiers
   💾 Espace à libérer: 54.32 Mo
   ```

4. Confirmation rigolote :
   ```
   💊 TRAITEMENT CULTUREL DISPONIBLE
   ⚕️ Prêt(e) à supprimer ça et dire bonjour à la culture ?
   🎭 Ton oreille musicale te remerciera...
   ```

5. Tape **oui** ou **non**

## 🛡️ Sécurité

### Les fichiers vont dans la Corbeille !

**Pas de panique !** Les fichiers ne sont **pas supprimés définitivement**. Ils sont envoyés dans la Corbeille macOS.

Pour récupérer des fichiers :
1. Ouvre la Corbeille
2. Sélectionne les fichiers
3. Clic droit → "Remettre"

### Ce qui est détecté

Le script cherche le mot **"Jul"** exact :

✅ **Détecté :**
- `Jul - Tchikita.mp3`
- `SCH feat Jul.mp3`
- `Jul_Bande_Organisée.wav`
- `Album de Jul.m4a`

❌ **Ignoré :**
- `Julien Doré.mp3`
- `Jules - Mon titre.wav`
- `Deejay Julio.mp3`

## 📝 Exemples d'utilisation

### Scanner un seul dossier

```
Dossier 1: /Users/johnsanti/Music/DJ
Dossier 2: [Appuie sur Entrée]
```

### Scanner plusieurs dossiers

```
Dossier 1: /Users/johnsanti/Music/DJ
Dossier 2: /Users/johnsanti/Music/REKORDBOX. FOR MAC
Dossier 3: /Users/johnsanti/Desktop/Nouveaux sons
Dossier 4: [Appuie sur Entrée]
```

### Scanner toute ta bibliothèque Music

```
Dossier 1: /Users/johnsanti/Music
Dossier 2: [Appuie sur Entrée]
```

## ⚡ Performance

- **Scan rapide** : Uniquement les noms de fichiers (pas de lecture de métadonnées)
- **Temps estimé** : ~1000 fichiers par seconde
- **Progression en temps réel** : Tu sais toujours où en est le scan

## ❓ FAQ

### Le script est trop lent ?
Le script scanne uniquement les noms de fichiers pour être ultra-rapide. Si c'est encore lent, tu as peut-être énormément de fichiers.

### Je veux aussi scanner les métadonnées ?
Le scan de métadonnées (artiste, album) a été désactivé pour la rapidité. Si tu en as besoin, dis-le et on peut l'ajouter en option.

### Ça touche d'autres fichiers que la musique ?
Non ! Le script ignore tous les fichiers qui ne sont pas audio (images, vidéos, documents, etc.)

### Je peux annuler pendant le scan ?
Oui, appuie sur `Ctrl + C` pour arrêter le script immédiatement.

### Les fichiers sont définitivement supprimés ?
Non ! Ils vont dans la Corbeille. Tu peux les récupérer à tout moment.

## 🎵 Pour les DJs

Ce script est parfait pour :
- Nettoyer ta bibliothèque Rekordbox
- Préparer tes sets sans Jul 😅
- Libérer de l'espace disque rapidement
- Scanner des milliers de tracks en quelques secondes

## 🐛 Problèmes connus

Si tu as une erreur `No module named 'mutagen'` :
```bash
pip3 install mutagen
```

Si le Terminal ne trouve pas `python3` :
```bash
python deJuleur.py
```

## 📜 Licence

Utilise ce script comme tu veux ! C'est pour aider les DJs à cultiver leurs oreilles 🎭💊

## 🙏 Support

Si tu as des questions ou des bugs, n'hésite pas !

---

**Note importante** : Ce script a été créé avec humour. Chacun ses goûts musicaux ! 🎵