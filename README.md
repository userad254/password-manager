# SecurePass - Password Manager 🔐

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green.svg)
![JSON](https://img.shields.io/badge/Storage-JSON-orange.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

> **Gestionnaire de mots de passe** sécurisé local avec générateur de mots de passe robustes et recherche instantanée.

## 🎯 Objectif du projet

Ce projet démontre des compétences essentielles en développement d'outils utilitaires :
- **Persistence des données** : Utilisation du format JSON pour stocker et structurer les identifiants.
- **Sécurité** : Génération de mots de passe complexes (mélange aléatoire de caractères).
- **UX/UI Desktop** : Interface claire avec Tkinter, gestion des boîtes de dialogue et du presse-papier.
- **Recherche** : Implémentation d'une fonction de recherche rapide dans une base de données locale.

## 📸 Screenshots

![Interface SecurePass](assets/screenshots/password_manager.jpg)

## ✨ Fonctionnalités

- 💾 **Stockage JSON** : Sauvegarde sécurisée et structurée des identifiants par site web.
- 🔑 **Générateur Pro** : Création de mots de passe robustes en un clic (automatiquement copié).
- 🔍 **Recherche Rapide** : Retrouvez vos identifiants instantanément en tapant le nom du site.
- 📋 **Auto-Copy** : Copie automatique dans le presse-papier pour une utilisation immédiate.
- 🛡️ **Validation** : Vérification des champs vides et confirmation de sauvegarde.

## 🛠️ Technologies

- **Python 3.8+**
- **Tkinter** (Interface graphique)
- **JSON** (Persistence locale)
- **Pyperclip** (Gestion du presse-papier)

## 🚀 Installation

### Prérequis
- Python 3 installé.
- Bibliothèque `pyperclip`.

### Lancement
```bash
# Cloner le dépôt
git clone https://github.com/votre-username/password-manager.git
cd password-manager

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
python src/main.py
```

## 📖 Utilisation

1. **Ajouter** : Entrez le site, l'email et le mot de passe (ou générez-en un), puis cliquez sur "Add".
2. **Rechercher** : Entrez le nom du site et cliquez sur "Search" pour récupérer vos accès.
3. **Générer** : Cliquez sur "Generate Password" pour obtenir une combinaison forte instantanément.

## 🧠 Compétences démontrées

- **Manipulation de fichiers JSON** : Lecture, écriture et mise à jour dynamique (CRUD).
- **Gestion des exceptions** : Handling des fichiers manquants ou corrompus.
- **Architecture POO** : Refactorisation complète vers une classe `PasswordManager`.
- **Intégration de bibliothèques tierces** : Utilisation de `pyperclip` pour améliorer l'expérience utilisateur.

## 🏗️ Architecture du projet

```text
Day_29_password_manager/
├── src/
│   └── main.py          # Logique principale (POO)
├── assets/
│   └── icons/
│       └── logo.png     # Logo de l'application
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## 📄 License

MIT License - Voir LICENSE

## 📧 Contact

**Adamou**  
📧 adam00soumana@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/adamou-soumana-a6537a346/)  
🌐 [Portfolio](https://adamou-portfolio.onrender.com/)
