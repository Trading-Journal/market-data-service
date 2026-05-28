# market-data-service

Real-time and historical market data ingestion

## Metadata
| Field | Value |
|-------|-------|
| Team  | data |
| Stack | Python 3.12 / FastAPI |
| Port  | 8092 |

## Running locally

```bash
docker build -t market-data-service .
docker run -p 8092:8092 market-data-service
```

Health: <http://localhost:8092/actuator/health/live>
