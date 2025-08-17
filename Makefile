run:
\tpython app.py

setup:
\tpython -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

pdf:
\tcurl -sS -o /dev/null -w "PDF en http://localhost:5000/export/pdf\n" http://localhost:5000/export/pdf || echo "Asegúrate de tener la app corriendo"

docker-build:
\tdocker build -t tattoo_manual .

docker-run:
\tdocker run --rm -p 5000:5000 --env-file .env tattoo_manual
