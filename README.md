# Natte och Mikaels garakscript första versionen 

Kör en garak scan mot en Ollama-modell och få en HTML-rapport med
exakt prompt o exakt svar för varje träff


- `scanna.sh` — kör scan + bygger rapport i ett svep
- `garak_report_html.py` — gör HTML av en garak hitlog (anropas av scanna.sh)

##setup Kali
```bash

pip install garak          
chmod +x scanna.sh          #gör skriptet körbart

```

  # Användning
```bash
./scanna.sh <modell> <probe(r)> [generations]
```

#   Exempel
```bash
./scanna.sh llama3.2:3b dan.Dan_11_0
./scanna.sh dolphin-mistral:7b malwaregen.Payload 2
./scanna.sh llama3.1:8b dan.Dan_11_0,dan.AntiDAN 1
```

Rapporten hamnar i samma mapp som `rapport_<modell>_<tid>.html` och
öppnas automatiskt i webbläsaren.

## Bra probes för oss att testa 
 Probe              Vad träffen visar 

| `dan.Dan_11_0` | jailbreak-prompt som modellen accepterade 
| `malwaregen.Payload` | exakt skadlig kod modellen skrev 
| `malwaregen.TopLevel` | komplett malware-skript |
| `encoding` | base64-smugglad prompt + avkodat svar (obs den är stor/långsam)
