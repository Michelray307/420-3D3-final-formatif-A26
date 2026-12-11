# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

# Interface ComposantAudio(Composite) — pour Chanson, Album et Playlist

from abc import ABC, abstractmethod
class ComposantAudio(ABC):
    @abstractmethod
    def duree_totale(self) -> float:
        pass

    @abstractmethod
    def nombre_pistes(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass




# ============================================================
# Chanson la Feuille (différent des autre composant)
# ============================================================

class Chanson(ComposantAudio):
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre   = titre
        self._artiste = artiste
        self._duree   = duree   # en secondes

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    @property
    def duree(self) -> float:
        return self._duree

    def duree_totale(self) -> float:
        return self._duree
    
    def nombre_pistes(self) -> int:
        return 1

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")
# Interface Composite — pour Album et Playlist (contient des enfants)
class Composite(ComposantAudio):
    def __init__(self):
        self._enfants = []

    def ajouter(self, composant: ComposantAudio) -> None:
        self._enfants.append(composant)

    def duree_totale(self) -> float:
        total = 0.0
        for enfant in self._enfants:
            total += enfant.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        count = 0
        for enfant in self._enfants:
            count += enfant.nombre_pistes()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}Composite ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


# ============================================================
# Album
# ============================================================

class Album(Composite):
    def __init__(self, titre: str, artiste: str):
        self._titre    = titre
        self._artiste  = artiste
        super().__init__()   # contient uniquement des Chanson

    @property
    def titre(self) -> str:
        return self._titre
    @property
    def artiste(self) -> str:
        return self._artiste


    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for c in self._enfants:
            c.afficher(indent + 1)


# ============================================================
# Playlist
# ============================================================
class Playlist(Composite):
    def __init__(self, nom: str):
        self._nom      = nom
        super().__init__()   # contient des Chanson, Album ou Playlist

    @property
    def nom(self) -> str:
        return self._nom

   
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)



# Patron Fabrique (Factory) — pour créer des Chanson, Album et Playlist

def creer_camposant(type_compostant:str,donnes:dict):
    if type_compostant == "chanson":
        return Chanson(donnes["titre"], donnes["artiste"], donnes["duree"])
    elif type_compostant == "album":
        album = Album(donnes["titre"], donnes["artiste"])
        for chanson in donnes.get("chansons", []):
            album.ajouter(creer_camposant("chanson", chanson))
        return album
    elif type_compostant == "playlist":
        playlist = Playlist(donnes["nom"])
        for element in donnes.get("elements", []):
            playlist.ajouter(creer_camposant(element["type"], element))
        return playlist
    else:
        raise ValueError(f"Type de composant inconnu : {type_compostant}")


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Chansons
    s1 = creer_camposant("chanson", {"titre": "Bohemian Rhapsody", "artiste": "Queen", "duree": 354.0})
    s2 = creer_camposant("chanson", {"titre": "We Will Rock You", "artiste": "Queen", "duree": 122.0})
    s3 = creer_camposant("chanson", {"titre": "Thriller", "artiste": "Jackson", "duree": 358.0})
    s4 = creer_camposant("chanson", {"titre": "Billie Jean", "artiste": "Jackson", "duree": 294.0})
    s5 = creer_camposant("chanson", {"titre": "Hotel California", "artiste": "Eagles", "duree": 391.0})

    # Album
    album_queen = creer_camposant("album", {"titre": "Greatest Hits", "artiste": "Queen", "chansons": [{"titre": "Bohemian Rhapsody", "artiste": "Queen", "duree": 354.0}, {"titre": "We Will Rock You", "artiste": "Queen", "duree": 122.0}]})
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = creer_camposant("album", {"titre": "Thriller", "artiste": "Michael Jackson", "chansons": [{"titre": "Thriller", "artiste": "Michael Jackson", "duree": 358.0}, {"titre": "Billie Jean", "artiste": "Michael Jackson", "duree": 294.0}]})
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    # Playlist simple
    ma_playlist = creer_camposant("playlist", {"nom": "Soirée Classic Rock", "elements": [{"type": "album", "titre": "Greatest Hits", "artiste": "Queen", "chansons": [{"titre": "Bohemian Rhapsody", "artiste": "Queen", "duree": 354.0}, {"titre": "We Will Rock You", "artiste": "Queen", "duree": 122.0}]}]})
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (1 niveau — fonctionne mais c'est fragile)
    mega_playlist = creer_camposant("playlist", {"nom": "Méga soirée", "elements": []})
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    # Affichage
    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")