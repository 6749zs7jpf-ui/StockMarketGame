# Börsen-Simulationsspiel

Ein einfaches Python-Spiel, das eine Börsen-Simulation darstellt. Mehrere Spieler können Aktien kaufen und verkaufen, während sich die Preise jede Runde ändern.

## Spielregeln

- Spieler starten mit 10.000 $ Kapital.
- Es gibt 4 Aktien: Apple, Google, Tesla, Amazon.
- Jede Runde ändern sich die Aktienpreise zufällig um -10% bis +10%.
- Spieler können Aktien kaufen oder verkaufen.
- Das Spiel läuft über 10 Runden.
- Ziel: Am Ende die höchste Gesamtwertung (Kapital + Wert des Portfolios) haben.

## Wie spielen

1. Starte das Spiel mit `python3 stock_market_game.py`.
2. Wähle, ob du einen gespeicherten Spielstand laden möchtest.
3. Gib die Anzahl der Spieler und ihre Namen ein.
4. In jeder Runde:
   - Schaue die aktuellen Preise an.
   - Wähle eine Aktion: kaufen, verkaufen oder überspringen.
   - Bei kaufen/verkaufen: Gib Aktienname und Anzahl ein.
5. Nach jeder Runde kannst du den Spielstand speichern.
6. Nach 10 Runden wird der Endstand angezeigt und der Gewinner verkündet.

## Speichern und Laden

- Spielstände werden in `game_save.json` gespeichert.
- Beim Start kannst du einen gespeicherten Stand laden.

## Anforderungen

- Python 3.x

## Ausführen

```bash
python3 stock_market_game.py
```