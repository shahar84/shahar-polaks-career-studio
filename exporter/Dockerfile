FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp PORT=7860
RUN apt-get update && apt-get install -y --no-install-recommends libreoffice-writer fonts-dejavu-core fonts-liberation fontconfig && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY exporter/requirements.txt .
RUN --mount=type=secret,id=ca if [ -f /run/secrets/ca ]; then export PIP_CERT=/run/secrets/ca; fi; pip install --no-cache-dir -r requirements.txt
COPY plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/scripts/render_cv.py plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/scripts/
COPY plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/assets/fonts/ plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/assets/fonts/
COPY exporter/__init__.py exporter/server.py exporter/
RUN chmod -R a+rX /app
USER 1000:1000
EXPOSE 7860
CMD ["python","-m","exporter.server"]
