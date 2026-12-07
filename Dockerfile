FROM python:3.12-alpine

LABEL org.opencontainers.image.title="routeripguide/gateway-lookup"
LABEL org.opencontainers.image.description="Lightweight CLI container for RFC 1918 default router gateway lookup and IPv4 CIDR subnet calculation."
LABEL org.opencontainers.image.url="https://routeripguide.com/"
LABEL org.opencontainers.image.source="https://github.com/routeripguide/docker-gateway-lookup"
LABEL org.opencontainers.image.documentation="https://routeripguide.com/ip"

WORKDIR /app
COPY lookup.py /app/lookup.py

ENTRYPOINT ["python", "/app/lookup.py"]
CMD ["--list"]
