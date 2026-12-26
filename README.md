# Maîtriser la création d'images Docker avec Dockerfile

Application Flask exposant / et /health, construction d'images, tags, conteneurs, cache et optimisation.

## 1. Prérequis

Docker Desktop/Engine en cours d'exécution et Internet pour télécharger l'image Python et les dépendances. Ouvrir le terminal dans le dossier extrait contenant Dockerfile.

```bash
docker --version
docker info
```

## 2. Construire et lancer la version 1.0

```bash
docker build -t ma-application:1.0 .
docker images
docker run -d -p 127.0.0.1:8080:5000 --name mon-conteneur ma-application:1.0
docker ps
```

Ouvrir http://localhost:8080 et http://localhost:8080/health. Résultats attendus : Hello, Docker! Version 1.0 et OK.

```bash
curl http://localhost:8080/
curl http://localhost:8080/health
docker logs mon-conteneur
```

Dans PowerShell, utiliser curl.exe si curl est un alias.

## 3. Créer un tag

```bash
docker tag ma-application:1.0 ma-application:stable
docker images
docker rmi ma-application:stable
```

Le tag stable est un autre nom pour la même image.

## 4. Variables d'environnement et mapping

`EXPOSE 5000` documente le port interne. Le flag -p publie le port sur l'hôte. APP_VERSION et PORT sont définis dans le Dockerfile et peuvent être surchargés au lancement :

```bash
docker run --rm -p 127.0.0.1:8081:5000 -e APP_VERSION=demo ma-application:1.0
```

Ouvrir http://localhost:8081 puis Ctrl+C.

## 5. Logs et cycle de vie

```bash
docker logs --tail 20 mon-conteneur
docker stop mon-conteneur
docker start mon-conteneur
docker stop mon-conteneur
docker rm mon-conteneur
```

## 6. Version optimisée 1.1 et cache

Le message est séparé dans messages.py. Remplacer le fichier par la version optimisée fournie.

Bash :

```bash
cp versions/messages-v2.py messages.py
```

PowerShell :

```powershell
Copy-Item versions/messages-v2.py messages.py -Force
```

Construire et lancer :

```bash
docker build --build-arg APP_VERSION=1.1 -t ma-application:1.1 .
docker run -d -p 127.0.0.1:8080:5000 --name mon-conteneur-v2 ma-application:1.1
docker ps
docker history ma-application:1.1
```

La réponse doit être Hello, Docker Optimisé! Version 1.1. Les étapes précédant la copie du code peuvent être réutilisées si l'image de base et requirements.txt sont identiques. Pour ignorer le cache :

```bash
docker build --no-cache --build-arg APP_VERSION=1.1 -t ma-application:1.2 .
```

Le Dockerfile utilise python:3.11-slim, copie d'abord les dépendances, installe pip sans cache, ne copie que le code utile et démarre avec un utilisateur non root. .dockerignore exclut les tests, environnements virtuels, fichiers secrets et autres fichiers inutiles. Werkzeug est également verrouillé pour conserver la compatibilité avec Flask 2.3.0 du sujet de TP.

## 7. CMD et ENTRYPOINT

Le Dockerfile principal utilise CMD. Pour illustrer les deux instructions, un Dockerfile.entrypoint est inclus :

```bash
docker build -f Dockerfile.entrypoint -t ma-application:entrypoint .
docker run --rm ma-application:entrypoint --version
```

ENTRYPOINT fixe python ; CMD fournit application.py comme argument par défaut.

## 8. Tester sans Docker

Avec Flask installé :

```bash
python -m pip install -r requirements.txt
python application.py
```

En cas d'impossibilité d'installer les dépendances, démarrer le serveur de secours utilisant les mêmes fonctions Python (ce n'est pas Flask ni Docker) :

```bash
python app-local.py
```

Ouvrir http://127.0.0.1:5000 et /health. Pour vérifier les fonctions sans dépendances :

```bash
python -m unittest discover -s tests -v
```

Pour vérifier la version 1.1, copier la variante comme à l'étape 6 puis relancer. Restaurer la variante messages-v1.py si désiré.

## 9. Nettoyage

```bash
docker stop mon-conteneur-v2
docker rm mon-conteneur-v2
docker rmi ma-application:1.0 ma-application:1.1
```

L'image de base reste disponible. Ne supprimer que les conteneurs et images du TP.

## Validation

Le ZIP contient le projet complet avec Dockerfile et README. Les tests Python et les réponses du serveur HTTP de secours ont été vérifiés localement. Docker et Flask étaient absents de l'environnement de préparation : le build de l'image, le cache Docker, les logs du conteneur et l'exécution Flask doivent être vérifiés sur la machine équipée.
