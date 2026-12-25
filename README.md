# boseme-stations

Senderliste für die Tasten 1–6 einer Bose SoundTouch, gesteuert mit BoseMe.

- `v1/stations.json`: Liste, die BoseMe zur Auswahl anzeigt.
- `v1/stations/<id>.json`: eine Datei pro Sender mit der Stream-Adresse. Die Box ruft sie beim Tastendruck ab.

## Einmalig einrichten

1. Auf GitHub ein **öffentliches** Repository `boseme-stations` anlegen.
2. **Add file → Upload files** wählen und `v1`, `tools` und `README.md` hineinziehen.
3. Unter **Settings → Pages** als Quelle **Deploy from a branch**, Branch `main`, Ordner `/ (root)` wählen.
4. Kontrolle nach ein paar Minuten: `https://pg6csc6z2w-byte.github.io/boseme-stations/v1/stations.json` zeigt die Liste.

## Sender ändern

- **Stream-Adresse ändern:** `streamUrl` in der Datei des Senders anpassen. Die Taste an der Box bleibt, wie sie ist.
- **Sender hinzufügen:** eine bestehende Senderdatei kopieren und anpassen, den Sender in `v1/stations.json` eintragen, danach in BoseMe einer Taste zuweisen.
- **Eine benutzte `id` nie ändern**, sonst findet die Taste ihre Datei nicht mehr.

Die Adresse muss mit `http://` beginnen und MP3 oder AAC liefern. HLS (`.m3u8`) ist hier nicht vorgesehen. Deshalb fehlen Radio Zeta, RTL 102.5, Radio Deejay, Radio Freccia und Radio Italia.

## Adressen prüfen (am Mac)

    python3 tools/stations.py
    python3 tools/stations.py --write
