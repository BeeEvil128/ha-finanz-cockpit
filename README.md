# Finanz-Cockpit für Home Assistant

Dein Haushaltsbuch in Home Assistant: Kontostände und Umsätze kommen von selbst über **Enable Banking**, Kassenbons fotografierst du einfach mit dem Handy. Eine Zahl zeigt dir, was diesen Monat noch frei ist.

![Übersicht](docs/uebersicht.png)

🇬🇧 *The interface is available in English and German. It follows the language of your Home Assistant user.*

## Was es kann

- **Frei diesen Monat:** Einnahmen minus feste Kosten, Rücklagen und Budgets
- **Kassenbon scannen:** Foto oder PDF, die KI liest jede Position und ordnet sie einem Budget zu
- **Nichts zählt doppelt:** Bon und Kartenzahlung mit gleichem Betrag werden automatisch verbunden
- **Lernt mit:** Einen Händler einmal zuordnen, danach geht es von allein
- **Findet regelmäßige Zahlungen:** Gehalt, Miete und Abos werden vorgeschlagen und mit einem Tipp übernommen
- **Rücklagen:** Jahresrechnungen werden auf die Monate verteilt
- **Sensoren** für eigene Dashboards und Automationen

| Umsätze | Beleg scannen | Planung |
|---|---|---|
| ![Umsätze](docs/umsaetze.png) | ![Scannen](docs/scannen.png) | ![Planung](docs/planung.png) |

## Installation

Benötigt Home Assistant 2026.10.4 oder neuer.

**1. Installieren** und Home Assistant neu starten

[![Im Marketplace öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=BeeEvil128&repository=ha-finanz-cockpit&category=integration)

**2. Einrichten:** Vorhandene Bankkonten und eine passende KI sind schon ausgewählt. Mit **OK** bestätigen, danach steht „Finanzen“ in der Seitenleiste.

[![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=finanz_cockpit)

### Was du dafür brauchst

| Wofür | Was | Ohne geht es auch |
|---|---|---|
| Kontostände und Umsätze | Die Integration [Enable Banking](https://github.com/SurfHost/ha-enablebanking) und ein eigenes, für Privatleute kostenloses Konto bei [enablebanking.com](https://enablebanking.com/) | Belege von Hand oder per Foto |
| Kassenbons lesen | Eine [KI-Aufgabe](https://www.home-assistant.io/integrations/ai_task/), die Bilder versteht, zum Beispiel von Anthropic, OpenAI, Google oder lokal mit Ollama | Belege von Hand eintragen |

Die Freigabe bei der Bank kann dir niemand abnehmen: Jeder meldet sich selbst bei seiner Bank an und erneuert den Zugang etwa alle 180 Tage.

## Datenschutz

- Alle Daten liegen nur in deinem Home Assistant und sind in seinen Backups enthalten.
- Bon-Fotos gehen an die KI, die **du** auswählst. Bei einem Cloud-Anbieter verlassen sie dabei dein Zuhause.
- Umsätze gehen nur an die KI, wenn du das einschaltest. IBANs und lange Nummern werden vorher entfernt, Namen von Händlern und Empfängern nicht.
- Die Seite sehen zunächst nur Administratoren. **Achtung:** Sensoren kann in Home Assistant jeder angemeldete Benutzer sehen.
- Entfernst du die Integration, werden alle Finanzdaten und Fotos gelöscht. Vorher bei Bedarf ein Backup anlegen.

## Gut zu wissen

- Neue Umsätze kommen jeden Morgen zwischen 6 und 7 Uhr. Banken erlauben meist nur 4 Abrufe am Tag, deshalb sind höchstens 3 in 24 Stunden möglich.
- Beim ersten Abruf werden bis zu 89 Tage geholt, sofern die Bank das zulässt. Vorgemerkte Umsätze erscheinen erst nach der Buchung.
- Gerechnet wird in der Währung deines Home Assistant. Konten in anderen Währungen werden angezeigt, aber nicht mitgezählt.
- Die KI kann sich verlesen. Nach jedem Scan siehst du alle Positionen und kannst sie ändern.

## Sensoren

| Sensor | Bedeutung |
|---|---|
| Frei diesen Monat | Was nach allem Geplanten übrig bleibt |
| Kontostand gesamt | Summe der ausgewählten Konten |
| Ausgegeben diesen Monat | Budgets und nicht Zugeordnetes |
| Fällig in 14 Tagen | Summe offener Rechnungen, Liste im Attribut `bills` |
| Nicht zugeordnete Zahlungen | Anzahl offener Umsätze |

Die Aktion `finanz_cockpit.sync` ruft neue Umsätze ab.

## Haftung

Ein Hobbyprojekt ohne Gewähr und keine Finanzberatung. Es liest nur und kann kein Geld überweisen. Es steht in keiner Verbindung zu Enable Banking oder einer Bank.

## Entwicklung

```bash
pip install pytest-homeassistant-custom-component home-assistant-frontend
pytest
```

Meldet pytest ein fehlendes Paket, installiere es in der Version aus `homeassistant/package_constraints.txt`.

Lizenz: [MIT](LICENSE)
