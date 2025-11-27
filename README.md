# TP1 - gRPC

Ce TP implémente un service gRPC avec un serveur Java Spring Boot et un client Python.

## Structure du projet
```
TP1_GRPC/
├── proto/
│   └── hello.proto          # Définition du service gRPC
├── server/
│   ├── pom.xml             # Configuration Maven
│   ├── src/main/java/com/groupeisi/grpcdemo/
│   │   ├── GrpcDemoApplication.java
│   │   └── HelloServiceImpl.java
│   └── src/main/proto/
│       └── hello.proto     # Copie du fichier proto
├── client/
│   └── client_python.py    # Client Python
└── README.md
```

## Pré-requis
- Java 11+
- Maven 3.6+
- Python 3.7+
- pip

## Installation et démarrage

### 1. Serveur Java

```bash
# Aller dans le dossier serveur
cd server

# Méthode recommandée: compilation complète
mvn clean compile

# Si problème avec protobuf, essayez:
# Option 1: Forcer le téléchargement
mvn dependency:resolve

# Option 2: Compilation par étapes
mvn clean
mvn compile
mvn spring-boot:run
```

Le serveur démarre sur le port 9090.



### 2. Client Python

#### Option A: installer pip (recommandé)
```bash
# Télécharger get-pip.py depuis https://bootstrap.pypa.io/get-pip.py
# Puis exécuter :
python get-pip.py
pip install grpcio grpcio-tools
```


```



#### Génération des stubs Python (si pip fonctionne)
```bash
cd client
python -m grpc_tools.protoc -I../proto --python_out=. --grpc_python_out=. ../proto/hello.proto
python client_python.py
```

## Test attendu

Quand vous lancez le client Python EN FAISANT python client_python.py , vous devriez voir:

```
Server streaming responses:
Hello PAPABNDEV #1
Hello PAPABNDEV #2
Hello PAPABNDEV #3
Hello PAPABNDEV #4
Hello PAPABNDEV #5
```

Chaque message arrive avec un délai de 5 secondes.

## Fonctionnement

1. Le serveur Java expose deux méthodes gRPC :
   - `SayHello` : réponse simple
   - `SayHelloStream` : réponse en streaming (5 messages)

2. Le client Python se connecte au serveur et teste la méthode streaming.

3. Le serveur renvoie 5 messages successifs avec un délai de 5 secondes entre chaque message.