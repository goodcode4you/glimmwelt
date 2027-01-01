# Glimmwelt

Ein kleines Monster-Sammel-Abenteuer im Browser. Eigene Welt, eigene Glimmlinge.

Spielen: die GitHub-Pages-Adresse dieses Repositorys im Handy-Browser öffnen und über das Browsermenü „Zum Startbildschirm hinzufügen“ wählen. Dann startet das Spiel im Vollbild wie eine App.

Ohne Internet: im Spiel unter Konto auf „Ohne Internet spielen“ › „Jetzt laden“ tippen. Danach liegen alle Bilder und die Musik auf dem Gerät (`sw.js`, Liste in `offline.json`).

Der Spielstand wird pro Gerät im Browser gespeichert und mit Anmeldung im Konto abgeglichen.

`python3 build.py` erzeugt `index.html` und `offline.json` aus `src/index.html` (der Version, die auch in Claude läuft).
