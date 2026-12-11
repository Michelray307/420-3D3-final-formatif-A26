Les principes SOLID en programmation orientée objet (POO)
Introduction

Les principes SOLID sont cinq règles de conception en programmation orientée objet (POO).

Leur objectif est de rendre le code :

Plus facile à comprendre.
Plus facile à modifier.
Plus facile à maintenir.
Plus facile à réutiliser.
Moins dépendant des autres classes.

SOLID est un acronyme composé de cinq principes :

Lettre	Principe	Signification
S	Single Responsibility	Une seule responsabilité
O	Open/Closed	Ouvert à l'extension, fermé à la modification
L	Liskov Substitution	Substitution de Liskov
I	Interface Segregation	Ségrégation des interfaces
D	Dependency Inversion	Inversion des dépendances
1. S — Single Responsibility Principle (SRP)
Principe de responsabilité unique

Une classe doit avoir une seule responsabilité, donc une seule raison de changer.

Cela signifie qu'une classe ne devrait pas gérer plusieurs tâches différentes.

❌ Mauvais exemple
python
class Utilisateur:

    def __init__(self, nom, email):
        self.nom = nom
        self.email = email

    def enregistrer(self):
        print("Utilisateur enregistré")

    def envoyer_email(self):
        print("Email envoyé")

    def generer_rapport(self):
        print("Rapport généré")


Problème : cette classe possède trois responsabilités :

Gérer les informations de l'utilisateur.
Enregistrer l'utilisateur.
Envoyer des emails et générer des rapports.
✅ Bon exemple

On sépare les responsabilités dans plusieurs classes :

python
class Utilisateur:

    def __init__(self, nom, email):
        self.nom = nom
        self.email = email


class GestionUtilisateur:

    def enregistrer(self, utilisateur):
        print("Utilisateur enregistré")


class ServiceEmail:

    def envoyer(self, utilisateur):
        print("Email envoyé")


class GenerateurRapport:

    def generer(self, utilisateur):
        print("Rapport généré")


Chaque classe possède maintenant une responsabilité précise.

À retenir : une classe = une responsabilité principale.

2. O — Open/Closed Principle (OCP)
Principe ouvert/fermé

Une classe doit être ouverte à l'extension, mais fermée à la modification.

Cela signifie qu'on doit pouvoir ajouter de nouvelles fonctionnalités sans devoir modifier constamment le code existant.

❌ Mauvais exemple
python
class CalculateurPrix:

    def calculer(self, type_client, prix):

        if type_client == "normal":
            return prix

        elif type_client == "premium":
            return prix * 0.9

        elif type_client == "vip":
            return prix * 0.8


Problème : chaque fois qu'on ajoute un nouveau type de client, on doit modifier la classe.

✅ Bon exemple

On utilise l'héritage pour ajouter de nouveaux comportements :

python
class Client:

    def calculer_prix(self, prix):
        return prix


class ClientPremium(Client):

    def calculer_prix(self, prix):
        return prix * 0.9


class ClientVIP(Client):

    def calculer_prix(self, prix):
        return prix * 0.8


Utilisation :

python
client = ClientVIP()

prix_final = client.calculer_prix(100)

print(prix_final)  # 80


On peut ajouter une nouvelle classe ClientEtudiant sans modifier les classes existantes.

À retenir : ajouter des fonctionnalités sans modifier le code déjà fonctionnel.

3. L — Liskov Substitution Principle (LSP)
Principe de substitution de Liskov

Une classe enfant doit pouvoir remplacer sa classe parent sans provoquer de comportement incorrect.

Autrement dit, lorsqu'une classe hérite d'une autre, elle doit respecter le comportement attendu de la classe parent.

❌ Mauvais exemple
python
class Oiseau:

    def voler(self):
        print("Je vole")


class Pingouin(Oiseau):

    def voler(self):
        raise Exception("Je ne peux pas voler")


Problème : le pingouin hérite de Oiseau, mais il ne peut pas respecter le comportement de la méthode voler().

✅ Bon exemple

On sépare les oiseaux capables de voler des autres :

python
class Oiseau:

    def manger(self):
        print("Je mange")


class OiseauVolant(Oiseau):

    def voler(self):
        print("Je vole")


class Aigle(OiseauVolant):
    pass


class Pingouin(Oiseau):
    pass


Maintenant :

L'aigle peut voler.
Le pingouin ne prétend pas pouvoir voler.
Les deux restent des oiseaux.

À retenir : une classe enfant doit respecter les règles et comportements de sa classe parent.

4. I — Interface Segregation Principle (ISP)
Principe de ségrégation des interfaces

Une classe ne doit pas être obligée d'implémenter des méthodes dont elle n'a pas besoin.

Il vaut mieux avoir plusieurs petites interfaces spécialisées qu'une seule grosse interface.

En Python, on peut représenter ces interfaces avec des classes abstraites.

❌ Mauvais exemple
python
from abc import ABC, abstractmethod

class Machine(ABC):

    @abstractmethod
    def imprimer(self):
        pass

    @abstractmethod
    def scanner(self):
        pass

    @abstractmethod
    def faxer(self):
        pass


Problème : une imprimante simple doit implémenter scanner() et faxer() même si elle ne possède pas ces fonctionnalités.

✅ Bon exemple

On sépare les fonctionnalités :

python
from abc import ABC, abstractmethod

class Imprimable(ABC):

    @abstractmethod
    def imprimer(self):
        pass


class Scannable(ABC):

    @abstractmethod
    def scanner(self):
        pass


class Faxable(ABC):

    @abstractmethod
    def faxer(self):
        pass


Une imprimante simple :

python
class Imprimante(Imprimable):

    def imprimer(self):
        print("Impression en cours")


Une imprimante multifonction :

python
class ImprimanteMultifonction(
    Imprimable, Scannable, Faxable
):

    def imprimer(self):
        print("Impression")

    def scanner(self):
        print("Numérisation")

    def faxer(self):
        print("Envoi de fax")


Chaque classe implémente uniquement les fonctionnalités nécessaires.

À retenir : ne pas imposer des méthodes inutiles aux classes.

5. D — Dependency Inversion Principle (DIP)
Principe d'inversion des dépendances

Les classes de haut niveau ne doivent pas dépendre directement des classes de bas niveau. Les deux doivent dépendre d'abstractions.

Cela permet de réduire les dépendances entre les classes.

❌ Mauvais exemple
python
class Email:

    def envoyer(self):
        print("Email envoyé")


class Notification:

    def __init__(self):
        self.email = Email()

    def envoyer_notification(self):
        self.email.envoyer()


Problème : la classe Notification dépend directement de la classe Email.

Si on veut utiliser un SMS à la place d'un email, il faut modifier Notification.

✅ Bon exemple

On utilise une abstraction :

python
from abc import ABC, abstractmethod

class ServiceMessage(ABC):

    @abstractmethod
    def envoyer(self):
        pass


class Email(ServiceMessage):

    def envoyer(self):
        print("Email envoyé")


class SMS(ServiceMessage):

    def envoyer(self):
        print("SMS envoyé")


class Notification:

    def __init__(self, service):
        self.service = service

    def envoyer_notification(self):
        self.service.envoyer()


Utilisation :

python
email = Email()
notification = Notification(email)

notification.envoyer_notification()

sms = SMS()
notification = Notification(sms)

notification.envoyer_notification()


La classe Notification fonctionne maintenant avec plusieurs services sans devoir être modifiée.

À retenir : dépendre d'une abstraction plutôt que d'une classe concrète.

Tableau récapitulatif
Principe	Question à se poser
SRP	Ma classe fait-elle trop de choses ?
OCP	Puis-je ajouter une fonctionnalité sans modifier le code existant ?
LSP	Ma classe enfant peut-elle remplacer sa classe parent ?
ISP	Est-ce que j'impose des méthodes inutiles ?
DIP	Est-ce que mes classes dépendent trop directement les unes des autres ?
Conclusion : comment retenir SOLID ?

Voici une façon simple de mémoriser les cinq principes :

S : Une classe doit avoir une seule responsabilité.
O : On ajoute des fonctionnalités sans modifier le code existant.
L : Une classe enfant doit pouvoir remplacer sa classe parent.
I : On préfère plusieurs petites interfaces spécialisées.
D : On dépend des abstractions plutôt que des classes concrètes.
Pourquoi utiliser SOLID ?

Les principes SOLID permettent de créer des programmes :

Plus propres.
Plus organisés.
Plus faciles à tester.
Plus simples à faire évoluer.
Plus faciles à maintenir en équipe.

Important : SOLID représente des principes de conception, pas des règles obligatoires. Il faut les appliquer lorsque cela améliore réellement la qualité du programme, sans rendre le code inutilement complexe.