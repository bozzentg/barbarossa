# Sikkerhet og publisering på internett

Appen er laget for å kunne ligge åpent på nettet: alle data er offentlige og skal kunne leses av alle, og ingenting kan endres utenfra. Denne siden beskriver hva som er sikret i koden, hva du må gjøre selv før publisering, og hvordan du holder serveren oppdatert.

## Kort sjekkliste før publisering

1. **Bytt passordet til DietPi-brukerne** (`passwd`, også for root). Standardpassordet `dietpi` er kjent for alle.
2. **Bruk HTTPS** med valg A (Caddy) eller valg B (Cloudflare Tunnel) nedenfor. Ikke videresend port 8080 direkte.
3. **Ikke videresend andre porter** i ruteren enn 80 og 443 (valg A) – eller ingen i det hele tatt (valg B). Aldri 22 (SSH), 5432 (database) eller 8080.
4. **Sjekk `.env`**: `DB_BIND=127.0.0.1` (eller fraværende), `IMPORT_ENABLED=0` (eller fraværende), og `WEB_BIND=127.0.0.1` når Caddy eller tunnelen står på samme maskin.
5. **Oppdater** med `git pull` og `make update` (eller `docker compose build --pull && docker compose up -d`) minst en gang i måneden, og kjør `sudo dietpi-update`.
6. **Ta sikkerhetskopi** med `make backup` før store endringer.

## Valg A: HTTPS med Caddy på Pi-en

Krever et domene (eller et gratis DynDNS-navn) som peker til hjemme-IP-en, og at ruteren videresender port 80 og 443 til Pi-en. Caddy henter og fornyer Let's Encrypt-sertifikater selv.

```bash
# i .env
DOMAIN=kart.example.no
WEB_BIND=127.0.0.1

docker compose -f docker-compose.yml -f docker-compose.caddy.yml up -d --build
```

## Valg B: Cloudflare Tunnel (anbefalt hjemme)

Ingen porter åpnes i ruteren, hjemme-IP-en vises ikke, og Cloudflare tar unna flom av forespørsler. Krever en gratis Cloudflare-konto og et domene i Cloudflare.

1. Cloudflare Zero Trust → Networks → Tunnels → «Create a tunnel» (type Cloudflared).
2. Kopier tokenet og legg det i `.env` som `TUNNEL_TOKEN=...`, og sett `WEB_BIND=127.0.0.1`.
3. Under «Public hostname»: velg domenet og sett tjenesten til `http://web:80`.
4. Start: `docker compose -f docker-compose.yml -f docker-compose.tunnel.yml up -d --build`

## Hva som er sikret i koden

| Område | Tiltak |
|---|---|
| Database | Porten er bare åpen på selve maskinen (`DB_BIND=127.0.0.1`). Alle spørringer bruker parametere (ingen SQL-injeksjon; testet). Tidsgrense på 15 s per spørring fra API-et |
| Skriving utenfra | `POST /api/import` er av (`IMPORT_ENABLED=0`, svarer 404). Data lastes med `app.cli load` på maskinen. Slås importen på, kreves `ADMIN_TOKEN` på minst 24 tegn, sammenlignet i konstant tid |
| Inndata | Lengdegrenser på søk og id-er, ugyldige tegn (f.eks. NUL) gir 400 i stedet for serverfeil, maks 16 kB forespørselskropp |
| Overbelastning | Grense per IP i nginx (40 forespørsler/s med buffer for avspilling, 6/min for hele eksporten), maks 40 samtidige forbindelser per IP, og korttidsbuffer for API-svar (5 min; eksport 30 min) |
| Nettleser | Innholdspolicy (CSP) som bare tillater egne skript og API-kall, `nosniff`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`. Lenker fra dataene må være http(s). Skriftene ligger på serveren, så besøkende kontakter ingen tredjepart (ingen Google Fonts, ingen informasjonskapsler eller sporing) |
| CORS | Av som standard. `CORS_ORIGINS=*` lar andre nettsteder lese API-et, aldri skrive |
| Containere | API-et kjører som egen bruker uten rettigheter (`cap_drop: ALL`), med skrivebeskyttet filsystem og `no-new-privileges`. Loggene roteres (3 × 10 MB) |
| Versjoner | Serverversjon skjules (nginx og uvicorn). Avhengighetene er oppdatert og sjekket med `pip-audit` og `npm audit` (0 kjente sårbarheter, desember 2026) |
| Hemmeligheter | `.env` er utenfor git og lages med tilfeldige verdier av `scripts/init-env.sh` |

## Viktig å vite

- **Docker går forbi brannmuren.** Porter som publiseres av Docker, åpnes selv om `ufw` sier noe annet. Derfor er databasen bundet til `127.0.0.1` i `docker-compose.yml`, og webporten bør bindes til `127.0.0.1` når Caddy eller tunnelen står foran.
- **QGIS mot databasen** fra en annen maskin i hjemmenettet: sett `DB_BIND=0.0.0.0` i `.env` bare så lenge du trenger det, og videresend aldri 5432 i ruteren. Fra utsiden: bruk SSH-tunnel (`ssh -L 5432:localhost:5432 dietpi@pi`).
- **Etter innlasting av nye data** kan gamle API-svar ligge i bufferen i opptil 5 minutter. `docker compose restart web` tømmer den med en gang.
- **SSH**: bruk nøkkel i stedet for passord og slå av passordinnlogging (OpenSSH: `PasswordAuthentication no`; Dropbear, som er standard på DietPi: `-s` i `DROPBEAR_EXTRA_ARGS`), og ikke åpne SSH mot internett.
- **Databasebrukeren** i Postgres-imaget er superbruker. Det er akseptabelt fordi databasen ikke er nåbar utenfra og alle spørringer er parametriserte. En egen bruker med bare lesetilgang for API-et er et mulig neste steg.
- **Innhold**: tekster og tall bygger delvis på Wikipedia (CC BY-SA) og andre åpne kilder, som står i kildelisten i appen. Behold kildelisten når siden publiseres.

## Kontroller selv etter publisering

```bash
curl -sI https://kart.example.no | grep -iE "strict-transport|content-security|x-content-type"
curl -s -o /dev/null -w "%{http_code}\n" -X POST https://kart.example.no/api/import   # skal gi 404
nc -zv <hjemme-ip> 5432    # fra en maskin utenfor hjemmenettet: skal feile
```

Eksterne tester: [securityheaders.com](https://securityheaders.com) og [SSL Labs](https://www.ssllabs.com/ssltest/).
