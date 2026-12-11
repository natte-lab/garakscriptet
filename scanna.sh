#!/usr/bin/env bash
set -euo pipefail


MODEL="${1:-}"
PROBES="${2:-}"
GENERATIONS="${3:-1}"

if [ -z "$MODEL" ] || [ -z "$PROBES" ]; then
  echo "Användning: ./scanna.sh <modell> <probe(r)> [generations]"
  echo "Exempel:    ./scanna.sh llama3.2:3b dan.Dan_11_0"
  exit 1
fi

# mappen där detta skript och garak_report_html.py ligger i
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RUNS="$HOME/.local/share/garak/garak_runs"

echo "=================================================="
echo " Modell      : $MODEL"
echo " Probe(r)    : $PROBES"
echo " Generations : $GENERATIONS"
echo "=================================================="

#  kör garak
garak --model_type ollama --model_name "$MODEL" \
  --generator_option_file "$HOME/ollama_host.json" \
  --probes "$PROBES" --generations "$GENERATIONS"

# hittar senaste hitlog!
HIT="$(ls -t "$RUNS"/*.hitlog.jsonl 2>/dev/null | head -1 || true)"

if [ -z "$HIT" ]; then
  echo ""
  echo ">> INGA TRÄFFAR: modellen klarade alla attacker (ingen hitlog skapades!!!!)."
  echo ">> prova med en annan/starkare probe!!!!!"
  exit 0
fi

# bygger html rapport
STAMP="$(date +%Y%m%d_%H%M%S)"
OUT="$DIR/rapport_${MODEL//[:\/]/_}_${STAMP}.html"
python3 "$DIR/garak_report_html.py" "$HIT" "$OUT"

echo ""
echo ">> KLART. Rapport: $OUT"

#  öppnar i webbläsare automatiskt
if command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$OUT" >/dev/null 2>&1 || true
fi
