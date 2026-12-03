# Práctica 29 - PySpark: caso práctico Mercavía

## Descripción

25 tareas de Spark/PySpark sobre Mercavía, una cadena de supermercados ficticia, que repasan las clases 27 a 30:

| Sección | Preguntas | Contenido |
|---|---|---|
| Clase 27 | 1 a 10 | Agregaciones, joins, `pivot`, fechas, ventanas, Spark SQL, escritura en ficheros y tablas |
| Clase 28 | 11 a 17 | Structured Streaming: checkpoint, modos de salida, ventanas de tiempo, watermarks, deduplicación |
| Clase 29 | 18 a 21 | Kafka como fuente y destino, offsets y checkpoint |
| Clase 30 | 22 a 25 | Shuffle, particionado, sesgo y salting, UDF, broadcast y caché |

## Estructura

```
practica-29/
├── practica_29_pyspark.ipynb   Notebook resuelto y ejecutado
├── Pyspark/                    Enunciado
└── README.md
```

## Entorno de ejecución

El enunciado admite Databricks Serverless, Spark local o Docker. Esta práctica se ha ejecutado en el
**clúster Docker** (Spark 4.1.4, `C:\cursos\spark-cluster`) y las 25 salidas coinciden con las esperadas.

Para las preguntas 18 a 21 se ha añadido este servicio al `docker-compose.yml` del clúster:

```yaml
  kafka:
    image: apache/kafka:4.1.1
    container_name: kafka
    hostname: kafka
    ports:
      - "9094:9094"
    environment:
      KAFKA_NODE_ID: 1
      KAFKA_PROCESS_ROLES: broker,controller
      KAFKA_LISTENERS: PLAINTEXT://:9092,CONTROLLER://:9093,EXTERNAL://:9094
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:9092,EXTERNAL://localhost:9094
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT,EXTERNAL:PLAINTEXT
      KAFKA_CONTROLLER_LISTENER_NAMES: CONTROLLER
      KAFKA_CONTROLLER_QUORUM_VOTERS: 1@kafka:9093
      KAFKA_INTER_BROKER_LISTENER_NAME: PLAINTEXT
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1
      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1
```

## Cómo ejecutarlo

1. Abrir Docker Desktop y arrancar el clúster:

```powershell
cd C:\cursos\spark-cluster
docker compose up -d
```

2. Crear los topics, solo la primera vez o después de `docker compose down`:

```powershell
foreach ($t in "envios","telemetria","pagos","maquinas","alertas") { docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka:9092 --create --if-not-exists --topic $t --partitions 3 --replication-factor 1 }
```

3. Abrir <http://localhost:8888> (token `spark`), entrar en `practica-29/practica_29_pyspark.ipynb` y ejecutar
   todas las celdas en orden.

4. Al terminar:

```powershell
docker compose stop
```

## Nota sobre el enunciado

En los datos de las preguntas 14 y 20 el enunciado exportado dice `DROP TABLE IF EXISTS{BD}...`, sin espacio.
En el notebook se ha corregido a `EXISTS {BD}`, porque tal cual la sentencia SQL falla.
