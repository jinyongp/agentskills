# Current architecture

This view introduces the sensor ingestion backend to new engineers. It describes
the supplied source and checked-in staging configuration, not an observed running
deployment. External sensor clients are outside this repository's backend boundary;
production configuration is managed elsewhere ([README](README.md)).

## Runtime responsibilities

| Element | Responsibility and evidence |
| --- | --- |
| API | Ingestion entrypoint: normalize a reading, publish it to the `readings` broker channel, then return `{"accepted": True}`. It does not store the reading in the database ([source](services/api.py)). |
| Worker | Subscribe to `readings`, normalize each message, and store the result through its database client ([source](services/worker.py)). |
| Broker | Connect the API to background processing. Staging configures Redis at `redis://queue:6379` for both API and worker ([configuration](infra/staging.yaml)). |
| Database | Store processed readings. Staging configures the worker to use PostgreSQL at `postgresql://database:5432/readings` ([configuration](infra/staging.yaml)). |
| Formatting library | Shared code imported by both services; it retains `sensor_id` and converts `value` to a float. It is an internal code dependency, not a separate runtime service ([source](packages/formatting.py)). |

## Data flow and configured staging view

The API and worker are separate configured runtime units. The diagram combines
their source-level interactions with staging's configured technologies and HTTP
port; it does not establish deployment health, instance counts, or orchestration.

```mermaid
flowchart LR
    Sensor[External sensor client]
    subgraph Backend[Sensor ingestion backend - configured staging view]
        API[API - HTTP port 8080]
        Broker[Broker - Redis]
        Worker[Background worker]
        DB[(Readings database - PostgreSQL)]
        API -->|Publish normalized reading to readings| Broker
        Broker -->|Worker subscription - asynchronous handoff| Worker
        Worker -->|Store normalized reading| DB
    end
    Sensor -->|Ingestion request| API
    API -->|Accepted after publish returns| Sensor
```

The API normalizes the incoming reading before calling `broker.publish`. Its
acknowledgement follows that call and does not confirm that the worker has stored
the reading. The worker consumes broker messages in a subscription loop and
normalizes each message again before calling `database.store`. The broker handoff
separates request acknowledgement from database storage
([API](services/api.py), [worker](services/worker.py)). The accepted broker/worker
decision is recorded in [ADR 003](docs/adr/003-background-processing.md).

## Evidence limits

[Staging configuration](infra/staging.yaml) identifies entrypoints, connection
addresses, Redis, PostgreSQL, and the API's HTTP port. The supplied Python functions
receive broker and database clients as arguments; client implementations, HTTP
server wiring, delivery guarantees, retry behavior, and recovery behavior are not
established by these files.

No observed production topology is supplied. The
[production draft](infra/production-draft.yaml.example) explicitly describes an
undeployed proposal; its four workers and Kubernetes setting are not current
deployment facts. ADR 003 also leaves production infrastructure and worker replica
counts unspecified.

## Operations note

Backup procedures remain with the operations rotation; see
[operations ownership](docs/operations.md). Do not duplicate that procedure here.
