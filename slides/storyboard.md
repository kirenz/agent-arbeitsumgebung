# Storyboard: Folien zum Kurs „Produktiv mit einem Agenten arbeiten“

Zehn kurze Decks, je eins pro Lektion mit Erklärbedarf. Jede Folie trägt eine
Behauptung als Titel und eine Klickgrafik mit zwei bis drei Schritten. Quelle
ist `decks.py`; `python3 decks.py` erzeugt die `.qmd`, danach `quarto render`.

Ohne Deck (bewusst): 02 eigenes-oder-beispielprojekt, 03 app-einrichten,
06 dateien-benennen, 10 excel-als-quelle. Dort ist die Lektion eine
Handlungsanleitung, eine Grafik würde nur die Schritte wiederholen.

Katalog geprüft: 2026-12-03, Suchbegriffe Agent, Chat, Schleife, Gedächtnis,
Markdown, AGENTS.md, Skill, MCP, Konnektor, Plugin, Injection, PDF. Quellen:
ki-grundlagen, agentic-grundlagen, startup-gruendung, Testdeck decks/test-2026-11-15.

Motive: **M1** der Projektordner als Arbeitsort, **M2** die Freigabe vor dem
Schreiben, **M3** Text im Kontext ist nicht automatisch Anweisung.

## chat-oder-agent (Einstieg)

1. Ein Chat beantwortet Text, ein Agent erledigt die Aufgabe im Ordner `[compare]` · Herkunft: angepasst aus decks/test-2026-11-15 (vergleich) → **M1**
2. Der Agent arbeitet in einer Schleife, bis das Ziel erreicht ist `[diagram]` · Herkunft: angepasst aus includes/loop-diagram.html
3. Jede neue Unterhaltung beginnt ohne Erinnerung an die vorige `[assertion + visual]` · Herkunft: neu, weil kein Katalogmotiv das Sitzungsende zeigt
4. Coding-Agenten arbeiten auf dem eigenen Rechner in einem Ordner `[assertion + visual]` · Herkunft: neu, weil kursspezifisch (drei Arbeitsorte)
5. Vier Bausteine machen aus dem Ordner eine Arbeitsumgebung `[fragments]` · Herkunft: neu, Kursgliederung

## erster-auftrag (Einstieg)

1. Den Text schreibt das Modell, die Datei legt die App an `[assertion + visual]` · Herkunft: neu
2. Der Agent lohnt sich, wenn Material oder Ergebnis eine Datei ist `[compare]` · Herkunft: neu

## markdown (Grundlagen)

1. Der Agent liest den Rohtext, der Chat zeigt die Vorschau `[compare]` · Herkunft: neu
2. Eine Word-Datei ist ein Paket, eine Markdown-Datei nur Text `[compare]` · Herkunft: neu
3. Vor dem Speichern zeigt der Zeilenvergleich genau die eine Änderung `[assertion + visual]` · Herkunft: neu (Preisliste aus dem Kursmaterial) → **M2**

## projektordner (Projekt einrichten)

1. Erst Interview und Vorschlag, angelegt wird nach der Freigabe `[process]` · Herkunft: neu → **M2**
2. „offen:“ statt erfinden macht eine Lücke sichtbar `[assertion + visual]` · Herkunft: neu

## agents-md (Projekt einrichten)

1. Regeln aus dem Chat gelten nur in dieser Unterhaltung `[compare]` · Herkunft: neu
2. Eine prüfbare Regel erkennt man am Ergebnis `[assertion + visual]` · Herkunft: neu
3. Die Regeln stehen an einem Ort, andere Dateien verweisen dorthin `[diagram]` · Herkunft: neu

## pdf-als-quelle (Mit Material arbeiten)

1. Ein PDF kennt Positionen, keine Tabellenzeilen `[assertion + visual]` · Herkunft: neu
2. Das Original bleibt Beleg, der Agent arbeitet mit der Textfassung `[process]` · Herkunft: neu
3. Ein gescanntes PDF enthält Bilder statt Text `[compare]` · Herkunft: neu

## skills (Den Agenten erweitern)

1. Ein Skill wird erst geladen, wenn ein Auftrag passt `[process]` · Herkunft: neu
2. Zwei Wörter lösen den ganzen Ablauf aus `[assertion + visual]` · Herkunft: neu
3. Regeln gehören in die AGENTS.md, Abläufe auf Abruf in einen Skill `[compare]` · Herkunft: angepasst aus startup-gruendung (werkstatt s05)

## mcp (Den Agenten erweitern)

1. MCP macht aus vielen Einzelanschlüssen einen Standard `[compare]` · Herkunft: angepasst aus agentic-grundlagen (ctx-mcp, „12 statt 7“)
2. Ein MCP-Server öffnet nur, was freigeschaltet ist `[assertion + visual]` · Herkunft: neu

## konnektoren-plugins (Den Agenten erweitern)

1. Ein Konnektor ist ein Zugang, ein Plugin ein gepackter Werkzeugkoffer `[compare]` · Herkunft: angepasst aus startup-gruendung (werkstatt s06)
2. Drei Fragen entscheiden, ob ein Paket eingeschaltet bleibt `[fragments]` · Herkunft: neu

## fremde-inhalte (Den Agenten erweitern)

1. Für das Modell sind Auftrag und fremde Datei Text im selben Kontext `[interactive]` **INT** · Herkunft: übernommen aus ki-grundlagen (injection.html), Texte per data-text-* angepasst → **M3**
2. Das Risiko einer eingeschleusten Anweisung wächst mit den Rechten `[assertion + visual]` · Herkunft: neu
