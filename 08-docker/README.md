# 08 — Docker

- Image: packaged application and dependencies.
- Container: running instance of an image.
- Volume: persistent storage.
- Network: service-to-service communication.
- Dockerfile: instructions to build an image.
- Compose: define and run multiple services.

Commands:

```bash
docker version
docker compose build
docker compose up -d
docker compose ps
docker compose logs -f api
docker compose down
# Keep database data:
docker compose down
# Remove database volume only when you intentionally want to delete data:
docker compose down -v
```

Do not put secrets into the Dockerfile or image. Use environment variables or a
secret manager. The Compose example is in the complete Task Manager project.
