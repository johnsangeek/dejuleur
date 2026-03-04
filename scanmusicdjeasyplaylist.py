#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scanner Musical DJ - Verifie les morceaux manquants et genere une playlist M3U
"""

import os
import re
from pathlib import Path
from difflib import SequenceMatcher

# ===== CONFIGURATION =====
# Modifie ce chemin vers ton dossier de musique
MUSIC_FOLDER = os.path.expanduser("~/Music")  # Par défaut: dossier Music
# MUSIC_FOLDER = "/Volumes/Mon Disque/Musique"  # Exemple avec disque externe

# Extensions audio a rechercher
AUDIO_EXTENSIONS = {'.mp3', '.m4a', '.flac', '.wav', '.aac', '.ogg', '.wma'}

# Seuil de similarite (0.6 = 60% de ressemblance)
SIMILARITY_THRESHOLD = 0.6

# ===== PLAYLIST DE REFERENCE =====
PLAYLIST_REFERENCE = """
ANNÉE 70:
Kool And The Gang – Ladies Night
Claude Francois Le printemps qui chante
Serge LAMA – Les Petites Femmes De Pigalle
Eddy Mitchell & Pascal Obispo – Pas De Boogie Woogie
lipps inc Funkytown
HOT STUFF DONNA SUMMER 1979
the jackson five-abc
Renaud – Dans Mon HLM
Claude Francois C'est la même chanson
Barry White – Let The Music Play
Patrick Juvet – Où sont les Femmes
Renaud Laisse béton
The Rubettes Sugar Baby Love
Daniel BALAVOINE LE CHANTEUR
Souchon Alain – J'ai dix ans
Célimène david marchal
Hugues Aufray – Santiano
Alain Chamfort – Manureva
Au Bonheur des Dames – Oh les filles
Michel Delpech – Pour Un Flirt
MARTIN CIRCUS – Je m eclate au Senegal
Dave – Du coté de chez Swann
MICHEL DELPECH QUAND J'ETAIS CHANTEUR
Martin Circus – Marylene
MICHEL SARDOU J'ACCUSE
Dave Vanina
Pierre Groscolas – Lady lay
Michel Sardou – Bals populaires
Laurent Voulzy – Rockollection (1977)

ANNÉE 80 ANGLAIS:
The Specials-Gangsters
Sandra Heaven can wait
Sandra – In the heat of the night
Jump – Van Halen
Village People – YMCA
Huey Lewis And The News – Power Of Love
Village People – In the navy
Nena – 99 Luftballons
New Order – Blue Monday
Fox The Fox – Precious Little Diamond
BONEY M – DADDY COOL
Patrick Hernandez Born To Be Alive
Baltimora-Tarzan Boy
Wham! – Wake Me Up Before You Gogo
Falco – Der Kommissar
Yazoo – Don-t Go
FR DAVID words
OFF electrica salsa
Buggles Video Killed The Radio Star
Kim Wilde – You Came
Bananarama – Cruel Summer
Musical Youth – Pass The Dutchie
The Belle Stars – Sign Of The Times
Hall & Oates – Maneater
Miami Sound Machine-Dr Beat
INXS – Devil Inside
Depeche Mode – Just Can't Get Enough
James Ingram With Michael McDonald – Ya Mo Be There
PROPAGANDA P MACHINERY
Hot Stuff
Pointer Sisters – I'M So Excited
Tears For Fears – Sowing
Cock Robin – Just Around The Corner
Tears For Fears – Everybody Wants To Rule The World
Moon martin
Kim Wilde – You Came (Alternative Videoclip Version)
Miami Sound Machine – Dr Beat 1984
The Cure – The Walk
Simple Minds – Don't You (Forget About Me)
Captain Sensible – Wot
Belle Stars – Sign Of The Times
Madness – One Step Beyond
Salsa – Gloria Estefan – Conga
U2 – New Year's Day
Sandra – Maria Magdalena
Kim Wilde – Kids in America 1981
Supertramp Cannonball
Bangles – Walk Like an Egyptian
Communards – Never Can Say Goodbye
The Clash – Should I stay or should I go Live 1981
Jermaine Jackson & Pia Zadora – When the rain begins to fall
Soft Cell – Tainted Love
Alphaville – Sounds Like A Melody
Rick Astley – Never Gonna Give You Up
Madonna Into the groove
Fake-Another brick
Modern Talking – You're my heart
Genesis – Mama
Relax – Frankie goes to Hollywood
Marvin Gaye – Sexual Healing
Imagination – Music and lights
Culture Club – Do You Really
Imagination – Just an Illusion
Indeep – Last Night A DJ Saved My Life
Earth Wind & Fire Let's Groove
Queen – Another One Bites The Dust
Brothers Johnson – Stomp
Irene Cara-What a feeling
Men At Work – Who Can It Be Now 1981
George Benson – Give Me The Night
Blondie – Call Me
Lipps Inc – Funky Town
OMD – Enola gay

ANÉE 80 FR:
les rita mitsouko – c'est Comme ca
herbert leonard – pour le plaisir
Partenaire particulier – Partenaire particulier
Paris Latino
Pauline ester oui j'l'adore
Début de Soirée – Nuit de folie
Images – Maitresse
Guesh patti – etienne
Elli Medeiros: Toi Mon Toit
Philippe Cataldo – Les Divas du Dancing
Leopold nord et vous – c'est l'amour
Gilbert Montagné – Sous Les Sunlights Des Tropiques
Jeanne Mas – Toute premiere fois
Peter et Sloane, Besoin de rien envie de toi
Gold – Plus près des étoiles
Bruel marre de cette nana la
Regrets – Je ne veux pas rentrer chez moi seule
Mylene Farmer – Maman a tort
Gilbert Montagné – On va s'aimer
Jean-Jacques Goldman – Quand La Musique Est Bonne
FEMME QUE J' AIME JEAN LUC LAHAYE
Michel sardou afrique adieu
Rose laurens africa
ELEGANCE – VACANCES J'OUBLIE TOUT
Confidence pour confidence
Thierry Pastor – Le coup de folie
Chagrin d'Amour – Chacun fait c'qui lui plait
Lio – Amoureux Solitaire
Cookie dingler femme liberee
Thierry Hazard – Le Jerk
Les Negresses Vertes – Voilà l'été
Laroche Valmont – T'as le look coco
Les Avions – Nuit sauvage
Muriel Dacq – Tropique Au Compteur
Niagara – Je dois m'en aller
La compagnie Créole – ca fait rire les oiseaux
Indochine – Canary Bay
Niagara – L'amour à la plage
Patrick Juvet – Où Sont Les Femmes
Images Les démons de minuit
Etienne Daho – Tombé pour la France
JEAN-PIERRE MADER Macumba
Julie Pietri – Eve Leve Toi
Gold – Capitaine Abandonné
France Gall – Débranche
Patrick coutin j'aime regarder les filles
Daniel Balavoine Je Ne Suis Pas Un Heros
J J Goldman – Encore Un Matin
Telephone – Un autre monde
Francis Cabrel – Encore Et Encore
Indochine 3ème Sexe
J J Goldman – Je Marche Seul
Daniel Balavoine – Mon fils ma bataille
T'es ok, t`es bath, t`es in!
Alain Bashung – Gaby Oh ! Gaby
Eric Charden – L'été sera chaud
Lio – banana split
Jackie Quartz-A la vie, à l'amour
Philippe Russo Magie Noire
Bill baxter -embrasse moi idiot
Herbert Leonard – Quand tu m'aimes
Gouts De Luxe – Les Yeux De Laura
Noe willer: femme publique
IVANOV – LES NUITS SANS SOLEIL
Coluche, Grand orchestre du splendid – La salsa du demon
thai nana kazero

ANNÉE 2000:
LMFAO – Party Rock Anthem
Rihanna – S&M
AMY WINEHOUSE Rehab
Shakira – Whenever, Wherever
Beyoncé Jay-Z – Crazy In Love
Nelly Furtado – Maneater
DANZEL Pump it Up
Bob Sinclar – Rock This Party
Remady P & R – No superstar
UPRISING MUSE
MIKA – Relax, Take It Easy
Stromae – Alors On Danse
The Black Eyed Peas – The Time (Dirty Bit)
Edward Maya – Stereo Love
Yolanda Be Cool and Dcup – We No Speak Americano
Black Eyed Peas – I Gotta Feeling
David Guetta Feat Akon Sexy Bitch
Inna – Amazing
Jennifer Lopez – On The Floor
KeSha – TiK ToK
Shakira – Loca
Britney Spears – Womanizer
Modjo – Lady
Katy Perry – Teenage Dream
The Pussycat Dolls – Don't Cha
Madcon – Beggin'
Coldplay – Viva La Vida
Linkin Park – Numb
Jamelia – Superstar
Red Hot Chili Peppers – By the Way
PONY PONY RUN RUN – HEY YOU
Katy Perry – Hot N Cold
CRAZY FROG – Axel-F
Ozone Dragostea Din Tei
The Black Eyed Peas – Pump It
t.A.T.u. – All The Things She Said
Destinys Child – Bootylicious
Starsailor – Four To The Floor
Justice – D.A.N.C.E
Daft Punk – Harder Better Faster
Eric Prydz – Call on me 2004
Praise Cats – Shined on me
Kylie Minogue – Can't Get You Out Of
Tom Snare – Philosophy
Fedde Le Grand – Put your hands up for detroit
Steven'N King – Bounce
Daft Punk – Harder Better Faster Stronger Live
Pillboxx – Time to dance
Laurent Wolf – Wash my world
Guru Josh Project – Infinity
Eric Prydz – Pjanoo
Digitalism – Zdarlight
Juliet – Avalon
Alex Gaudino Feat Cristal Waters – Destination calabria
"""

# Liste complète (continuée avec les autres sections...)
PLAYLIST_REFERENCE += """
DANCE:
2 Brothers On The 4TH Floor – Turn da music up 1991
2 Unlimited – Get Ready For This
2 Unlimited – No limit 1993
2 Unlimited – Tribal Dance
2 Unlimited – Twilight Zone
20 Fingers Feat Roula – Lick It
666 – Alarma!
Alice Deejay – Better Off Alone
Antares – Ride On A Meteorite
ANTICO – WE NEED FREEDOM
Aqua – Barbie Girl
Bass Bumpers – Move to the rhythm 1993
Bass Bumpers – The Music's Got Me
Bellini Samba De Janeiro
Black Box Ride on time 1990
Boris – Soirée Disco
Captain Hollywood Project – More and more 1993
Cartouche – Feel the groove
Cassius – Cassius 99 1999
CO RO & TALEESA because the night 1994
Corona – The Rhythm Of The Night
Crystal Waters – Gypsy Woman
Culture Beat – Got To Get It
Culture Beat – Mr. Vain 1993
Da Hool – Meet her at the Love parade
Dance 2 Trance-Power Of American Natives
Darude Sandstorm
DJ Dero – Do The Rave Stomp
DJ Lelewel – Magic Atto II 1990
DOUBLE DEE & DANY found love
DOUBLE YOU please don't go
Dr Alban – It's My Life
Dr.alban sing hallelujah 1993
Everything But The Girl – Missing
EXP ft JULIA
Faithless – Insomnia
Fatboy Slim – Right here, right now
Felix – Don't You Want Me
Floorfilla – Anthem 2
FORTUNA – O FORTUNA
Gala – Freed From Desire
Haddaway what is love
Histeric Ego – Want love 1996
ICE MC It's a Rainy Day 1994
ICE MC take away the colour
Jaydee – Plastic Dreams
Jennifer Lopez – Waiting for tonight 1999
John Scatman – Scatman
KLF what time is love
L.A Style – James Brown is dead 1992
L.A. Style – I'm Raving
La Bouche Be My Lover
Latino party-the party
Le dormeur doit se reveiller Pleasure game
LE PARK – NAKED
M People – Moving on up 1993
Magic Affair Omen III
Masterboy – Feel the heat of the night 1994
Maxx -Get-A-Way
Mo-Do – Eins Zwei Polizei
Moby – Go 1992
MR Oizo – Flat beat
Nightcrawlers – Push The Feeling On
Not Real Presence Chiki chika
Paradisio – Bailando
Phoenix if i ever feel better
PIN-OCCHIO Pinocchio
PLAYAHITTY The Summer is Magic 1994
Plaza – O-Oh 1990
Quench Dreams
Reel 2 Real – I like to move it
Robin S – Show Me Love
Roger Sanchez – Another Chance
Rozalla – Everybody's free
ROZLYNE CLARKE eddy steady go
Sash! – Encore Une Fois
Scooter – Move Your Ass
Silja – how could i find love
Snap – Rhythm Is A Dancer
Snap – The power 1990
Stardust – Music sounds better with you
Technotronic – Get up
Technotronic – Pump Up The Jam
The KLF – What Time Is Love original version
Time to Time – Omnibus
TRANCE – AMPHETAMINE – DRAX LTD. II
TWENTY 4 SEVEN – I Can't Stand It 1989
U.S.U.R.A – Open Your Mind
U96 – Das Boot
Ultra Nate _ Free
Whigfield – Saturday Night
ZENTRAL – QUE IDEA

RAP:
Coolio – Gangsters Paradise
Fugees – Ready Or Not
Francisco – Funk You
Snoop Dogg & David Guetta : Sweat
Rihanna – Only Girl
Lucenzo feat Big Ali – Vem daniar kuduro
Rihanna : Rude Boy
Timbaland Feat Keri Hilson – The Way I Are
Akon – Right Now
Busta Rhymes – World Go Round
Nelly furtado – promiscious
50 Cent – Candy Shop
50 Cent – In Da Club
Timbaland feat Nelly Furtado & Justin Ti
Wyclef Jean feat Mary J Blige – 911
Eminem – Without Me
Dr Dre feat Snoop Dogg- Still D R E
Jennifer Lopez – I'm Real ft. Ja Rule
Eve – Let Me Blow Ya Mind ft. Gwen Stefani
Beyoncé – Baby Boy ft. Sean Paul

ROCK ANNÉE 60:
Rock around the clock Bill Haley
Great balls of fire Jerry lee Lewis
I get around Beach Boys
Be bop a lula Gene Vincent
Tutti frutti Little Richard
Johnny B Good Chuck Berry
Barbara ann Beach Boys
Let's twist again Chubby Checker
Penny lane Beatles
Swing the mood Jive Bunny
Les Forbans
Les Vagabonds
Everybody needs somebody Blues Brothers
You never can tell Chuck Berry
Happy days
Da doo ron ron Frank alamo
Dactylo rock Les Chaussettes noires
Twist a St Tropez Les Chats sauvages
Ma biche Franck Alamo
Petit Gonzales Danyel Gérard
Harley Davidson Brigitte Bardot
Les élucubrations Antoine

LE CLASSIQUE FRANÇAIS:
Démons de minuit Images
Nuit de folie Début de soirée
Femme libérée Cookie Dingler
Les sunlights des tropiques Gilbert Montagné
T'as le look coco Laroche Valmont
Confidence pour confidence Jean Shulteiss
Coup de folie Thierry Pastor
On va s'aimer Gilbert Montagné
Macumba Jean Pierre Mader
Corps à corps Images
Banana split Lio
Chacun fait ce qu'il lui plait Chagrin d'amour
Je marche seul JJ Goldmann
Quand la musique est bonne JJ Goldmann
Encore un matin JJ Goldmann
Besoin de rien envie de toi Peter et Sloane
Tropique Muriel Dack
Partenaire particulier Partenaire particulier
Toi mon toit Elli Medeiros
L'aventurier Indochine

LE POP BOOMER:
Black Betty Ram Jam
I love rock n'roll Joan Jett & The Blackhearts
Killing in the name Rage Against the Machine
Le brio Big Soul
Ca c'est vraiment toi Téléphone
J'ai vu Niagara
Un autre monde Téléphone
The bitter end Placebo
Rock DJ Robbie Williams
Are you gonna go my way Lenny Kravitz
Holiday Madonna
Cosmic girl Jamiroquai
L'aventurier Indochine
Need you tonight INXS
Should I stay or should I go The Clash
Sunday Bloody Sunday U2
3 nuits par semaine Indochine
C'est comme ça Les Rita Mitsouko
Relax Frankie Goes to Hollywood

LES ANNÉES DISCO:
Tes ok Ottawan
Alexandrie Alexandra Claude François
Daddy cool Boney M
YMCA Village People
Gimme gimme Abba
Knock on wood Amii Stewart
Vanina Dave
Sunny Boney M
Let's all chant Mickael Zager Band
Night Fever Bee Gees
Saturday night Bee Gees
Freak Chic
Born to be alive Patrick Hernandez
Can you feel it The Jacksons
Let's groove Earth wind & fire
Dancing queen Abba
Ring my bell Anita Ward
Je vais à Rio Claude François
Où sont les femmes Patrick Juvet
Magnolias forever Claude François
Blame it on the boogie Jackson Five
Cette année là Claude François
You should be dancing Bee Gees
One way ticket Eruption
Celebration Kool and the Gang
Don't leave me this way Thelma Houston
Hot Stuff Donna Summer
Magnolia for ever Claude François

LA PLAYLIST AMBIANCE:
Fruit de la passion Francky Vincent
Célimène David Martial
Ca fait rire les oiseaux Compagnie créole
La manchine à danser Compagnie créole
Alice ca glisse Francky Vincent
Maldon Zouk machine
Le bal masqué Compagnie créole
C'est bon pour le moral Compagnie créole
La bonne aventure Compagnie créole
Il tape sur des bambous Philippe Lavil
Darla Dirladada Go Culture
La Chenille
Saga Africa Yannick Noah
We are the champions Queen
I will survive Hemes house band
Oh les filles Au bonheur des dames
Salsa du démon Orchestre du splendid
Viens boire un p'tit coup à la maison Licence IV
Il est vraiment phénoménal Phénoménal Club
Sye Bwa Kassav
Macarena Los del Mar
Suzette Dany Brillant
Le Jerk Thierry Hazard
La bamba
La danse des canards JJ Lionel
La queuleuleu Bézu
Samba de janeiro Bellini
Dis l'heure de zouk Laisse parler les gens
Magic System Bouger bouger
Miami Sound Machine Conga
Zebda Tomber la chemise
Rocco Marina
"""


def normalize_string(s):
    """Normalise une chaine pour la comparaison"""
    s = s.lower()
    s = re.sub(r'[^\w\s]', '', s)  # Supprime ponctuation
    s = re.sub(r'\s+', ' ', s)  # Normalise espaces
    return s.strip()


def similarity(a, b):
    """Calcule la similarite entre deux chaines"""
    return SequenceMatcher(None, normalize_string(a), normalize_string(b)).ratio()


def parse_playlist(playlist_text):
    """Parse la playlist et extrait les titres"""
    songs = []
    for line in playlist_text.split('\n'):
        line = line.strip()
        if not line or ':' in line and len(line) < 30:  # Ignore les titres de sections
            continue
        if line and not line.startswith('#'):
            songs.append(line)
    return songs


def scan_music_folder(folder_path):
    """Scanne le dossier de musique et retourne tous les fichiers audio"""
    audio_files = []
    
    if not os.path.exists(folder_path):
        print(f"Attention: Le dossier {folder_path} n'existe pas!")
        return audio_files
    
    print(f"Scan du dossier: {folder_path}")
    
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if Path(file).suffix.lower() in AUDIO_EXTENSIONS:
                full_path = os.path.join(root, file)
                # Enleve l'extension pour la comparaison
                filename_no_ext = Path(file).stem
                audio_files.append({
                    'path': full_path,
                    'filename': filename_no_ext,
                    'fullname': file
                })
    
    return audio_files


def find_song_match(song_reference, audio_files):
    """Cherche une correspondance pour un morceau de reference"""
    best_match = None
    best_score = 0
    
    for audio_file in audio_files:
        score = similarity(song_reference, audio_file['filename'])
        if score > best_score:
            best_score = score
            best_match = audio_file
    
    if best_score >= SIMILARITY_THRESHOLD:
        return best_match, best_score
    
    return None, best_score


def create_m3u_playlist(found_songs, output_file="playlist_dj.m3u"):
    """Cree une playlist M3U avec les morceaux trouves"""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("#EXTM3U\n")
        for song in found_songs:
            f.write(f"#EXTINF:-1,{song['reference']}\n")
            f.write(f"{song['path']}\n")
    
    print(f"\nPlaylist M3U creee: {output_file}")


def main():
    print("=" * 70)
    print("SCANNER MUSICAL DJ - OPEN FORMAT")
    print("=" * 70)
    
    # Parse la playlist de reference
    reference_songs = parse_playlist(PLAYLIST_REFERENCE)
    print(f"\nPlaylist de reference: {len(reference_songs)} morceaux")
    
    # Scan du dossier de musique
    audio_files = scan_music_folder(MUSIC_FOLDER)
    print(f"Fichiers audio trouves: {len(audio_files)}")
    
    if not audio_files:
        print("\nAucun fichier audio trouve!")
        print(f"Verifie le chemin: {MUSIC_FOLDER}")
        print("Modifie MUSIC_FOLDER dans le script si necessaire.")
        return
    
    # Comparaison
    print(f"\nRecherche des correspondances (seuil: {SIMILARITY_THRESHOLD*100}%)...")
    print("-" * 70)
    
    found_songs = []
    missing_songs = []
    
    for i, ref_song in enumerate(reference_songs, 1):
        match, score = find_song_match(ref_song, audio_files)
        
        if match:
            print(f"OK [{i:3d}/{len(reference_songs)}] TROUVE ({score*100:.0f}%) - {ref_song}")
            print(f"    -> {match['fullname']}")
            found_songs.append({
                'reference': ref_song,
                'path': match['path'],
                'score': score
            })
        else:
            print(f"XX [{i:3d}/{len(reference_songs)}] MANQUANT ({score*100:.0f}%) - {ref_song}")
            missing_songs.append(ref_song)
    
    # Statistiques
    print("\n" + "=" * 70)
    print("RESULTATS")
    print("=" * 70)
    print(f"Morceaux trouves: {len(found_songs)} ({len(found_songs)/len(reference_songs)*100:.1f}%)")
    print(f"Morceaux manquants: {len(missing_songs)} ({len(missing_songs)/len(reference_songs)*100:.1f}%)")
    
    # Creation de la playlist M3U
    if found_songs:
        create_m3u_playlist(found_songs)
    
    # Sauvegarde de la liste des morceaux manquants
    if missing_songs:
        missing_file = "morceaux_manquants.txt"
        with open(missing_file, 'w', encoding='utf-8') as f:
            f.write("MORCEAUX MANQUANTS DANS TA COLLECTION\n")
            f.write("=" * 70 + "\n\n")
            for song in missing_songs:
                f.write(f"- {song}\n")
        
        print(f"Liste des manquants sauvegardee: {missing_file}")
    
    print("\n" + "=" * 70)
    print("Scan termine!")
    print("=" * 70)


if __name__ == "__main__":
    main()