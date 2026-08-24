# ${{ values.name }}

${{ values.description }}

## Endpoints

| Ruta | Descripción |
|------|-------------|
| `GET /` | Info del servicio |
| `GET /health` | Health check |
| `GET /api/v1/health` | Health check API |

## Stack

- **Runtime:** Python ${{ values.pythonVersion }} + Flask
- **Container:** Docker (gunicorn en puerto ${{ values.port }})
- **Deploy:** Helm + Argo CD
- **Namespace:** `${{ values.namespace }}`

## Desarrollo local

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/app.py
```

## Docker

```bash
docker build -t ${{ values.name }} .
docker run -p ${{ values.port }}:${{ values.port }} ${{ values.name }}
```
