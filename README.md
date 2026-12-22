# TP RabbitMQ — Interface Management

## Objectif
Créer un exchange direct durable, une queue classic durable, les lier avec une routing key vide, publier un texte et lire ce message.

## 1. Démarrer RabbitMQ
Installer et lancer Docker Desktop. Depuis ce dossier :

```powershell
docker compose pull
docker compose up -d
docker compose ps
docker compose logs -f rabbitmq
```

Ou, sans Compose, suivre l'énoncé (ne pas utiliser les deux méthodes ensemble) :

```powershell
docker pull rabbitmq:3.12.9-management
docker run -d --hostname rabbit --name rabbit-server -p 127.0.0.1:15672:15672 -p 127.0.0.1:5672:5672 rabbitmq:3.12.9-management
docker ps
```

Le tag demandé est 3.12.9-management. L'accès est limité à la machine locale pour ce TP. Compose ajoute un volume afin de conserver les données.

## 2. Accès Web
Ouvrir http://localhost:15672/ et utiliser guest / guest, uniquement pour le TP local.
L'onglet Overview montre les compteurs et l'état du nœud.
Le port 5672 est réservé au protocole AMQP.

## 3. Créer l'exchange
Exchanges > Add a new exchange :
- Name : 2iteExchange
- Type : direct
- Durability : Durable
- Auto delete : No
- Internal : No

Cliquer Add exchange puis ouvrir sa fiche.

## 4. Créer la queue
Queues and Streams > Add a new queue :
- Type : Classic
- Name : 2iteQueue
- Durability : Durable
- Auto delete : No

Cliquer Add queue.

## 5. Binding
Exchanges > 2iteExchange > Bindings > Add binding from this exchange.
- Destination : To queue
- To : 2iteQueue
- Routing key : vide

Cliquer Bind. Un exchange direct route les messages dont la clé correspond exactement à la clé du binding.

## 6. Publier un message
Dans 2iteExchange > Publish message :
- Routing key : vide
- Payload : Hi I'm Oussama from RabbitMQ WebUI

Cliquer Publish message. La publication doit être routée si le binding existe.
Pour tester, envoyer une seule fois.

## 7. Vérifier et lire
Queues and Streams > 2iteQueue : observer Ready (attendu : 1 si un seul message est publié et aucun consommateur n'est actif).
Dans Get messages :
- Ack mode : Nack message requeue true
- Encoding : Auto string/base64
- Messages : 1

Cliquer Get Message(s). Le payload apparaît et le message reste en file.
Choisir Ack message pour le retirer définitivement.

## 8. Automatisation facultative
Le fichier definitions.json contient les trois objets du TP. On peut l'importer via l'interface Management (Overview > Import definitions) à la place des étapes de création manuelles.
Le script Python 3 est une autre méthode facultative :

```powershell
python test_rabbitmq.py
```

Il crée les objets, publie et récupère un message via l'API Management. Le mode requeue conserve le message. Exécuter le script dans un environnement de test avec une queue vide.

## 9. Captures à réaliser
1. docker compose ps (conteneur en cours d'exécution).
2. Overview.
3. Exchanges (2iteExchange).
4. Queues (2iteQueue).
5. Binding (2iteExchange → 2iteQueue).
6. Ready > 0.
7. Get messages avec le payload.

<img width="497" height="300" alt="image" src="https://github.com/user-attachments/assets/7a32a0a9-df10-414b-9950-0a91a7b669e1" />
<img width="634" height="391" alt="image" src="https://github.com/user-attachments/assets/9c03dc93-fe1f-411b-8e1d-8177a1754a41" />
<img width="647" height="367" alt="image" src="https://github.com/user-attachments/assets/c5ab905b-987a-40a5-add8-e58b5d87366a" />
<img width="642" height="390" alt="image" src="https://github.com/user-attachments/assets/328eb797-84b8-44a2-960a-7c933a9f7f71" />
<img width="634" height="384" alt="image" src="https://github.com/user-attachments/assets/d58bf942-a9f0-4673-b08c-05b8221deeeb" />





