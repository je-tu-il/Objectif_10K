# Plan d'Action App Mobile (Projet "Bloomy") 🚀

Tu as choisi le bon projet ! Une application de questions pour les couples a un **très fort potentiel viral** (sur TikTok notamment). C'est parfait pour générer des revenus récurrents.

Voici le plan pour répondre à tes trois problèmes et lancer l'application.

## User Review Required

> [!IMPORTANT]
> **Choix du Nouveau Nom**
> Il faut absolument se détacher de "Bloomy" pour éviter les problèmes de marque. Voici quelques idées :
> *   **DuoSparks** (Étincelles à deux)
> *   **CoupleQuest**
> *   **NousDeux**
> *   **DeepTalks**
> *   **LoveQuestions**
> 👉 **Choisis un nom ou donne-m'en un nouveau pour que je puisse lancer le renommage dans le code.**

> [!WARNING]
> **Choix de la Monétisation**
> Quelle stratégie préfères-tu mettre en place ? (Voir les options ci-dessous). Je te recommande fortement l'**Option 1** (RevenueCat).

## Proposed Changes : Renommage et Rebranding

L'application est construite sous **React Native / Expo** (j'ai vu le fichier `app.json`). C'est une excellente nouvelle, ça facilite tout.

### Fichiers à modifier pour le Rebranding
Dès que tu auras choisi un nom (ex: *DuoSparks*), je ferai les changements suivants :
1.  **[MODIFY] `app.json`** : Remplacer `name`, `slug`, `scheme` ("bloomyapp"), et `package` (actuellement `com.jetuil.bloomyapp`).
2.  **[MODIFY] `package.json`** : Remplacer le `name` du projet.
3.  **[MODIFY] Code source (`src/` ou `app/`)** : Faire un chercher/remplacer de tous les textes visibles par l'utilisateur qui mentionnent "bloomy".

## Stratégies de Monétisation

Voici les 3 façons de monétiser ce type d'application :

1.  **(Recommandé) Le modèle Freemium (Abonnement via RevenueCat)**
    *   **Comment ?** On intègre le SDK `react-native-purchases` (RevenueCat) qui simplifie à l'extrême les paiements Apple/Google.
    *   **Concept** : L'appli offre 1 question par jour gratuite. Pour débloquer toutes les catégories (Sexy, Futur, Passé, etc.), l'utilisateur paye un abonnement (ex: 4.99€/mois ou 29€/an).
2.  **Le modèle Publicitaire (Ads)**
    *   **Comment ?** On intègre Google AdMob.
    *   **Concept** : Regarder une publicité vidéo de 30 secondes pour débloquer le pack de questions de la journée.
3.  **L'achat In-App Unique**
    *   **Concept** : Payer 9.99€ une seule fois pour débloquer l'application à vie. Facile à coder, mais ne génère pas de revenus récurrents.

## Comment convertir en `.apk` et `.ipa` simplement ?

Puisque ton application utilise **Expo**, c'est extrêmement simple grâce à **EAS (Expo Application Services)**. Tu n'as même pas besoin d'un Mac pour compiler l'application iOS !

### Pour Android (.apk / .aab)
1.  On installe le CLI : `npm install -g eas-cli`
2.  On se connecte : `eas login`
3.  Pour créer un `.apk` testable sur ton téléphone :
    ```bash
    eas build -p android --profile preview
    ```
    *EAS va compiler l'app sur ses propres serveurs et te donner un QR code pour télécharger l'APK !*

### Pour iOS (.ipa)
1.  Il te faudra obligatoirement un **Compte Développeur Apple** (99$/an).
2.  La commande sera simplement :
    ```bash
    eas build -p ios
    ```
    *EAS gérera les certificats et te fournira le `.ipa` ou l'enverra directement sur TestFlight (l'app de test d'Apple).*

---

## Prochaines Étapes
1.  Donne-moi le **nouveau nom** que tu veux utiliser.
2.  Dis-moi quel **modèle de monétisation** tu choisis.
3.  Clique sur "Proceed" si tu valides ce plan technique, et je me chargerai de modifier les fichiers `app.json` et `package.json` pour acter le changement de nom !
