# AGENTS.md: Kurs „Produktiv mit einem Agenten arbeiten“

Die Kursinhalte stehen auf der Plattform (<https://kurse.kirenz.de/courses/agent-arbeitsumgebung>) und werden in `kirenz/lernplattform` gepflegt, Quellkurs `agent-arbeitsumgebung`. Dieses Repo enthält dazu:

| Ordner | Inhalt | Regel |
|---|---|---|
| `slides/` | ein kurzes Deck je Lektion mit Erklärbedarf | Hier wird gearbeitet, siehe unten |
| `index.qmd`, `agent-arbeitsumgebung/` | Buch, nur noch Hinweisseiten mit Link zum Kurs | Keine Inhalte ergänzen, Kurstexte in `kirenz/lernplattform` ändern. Nur relative Pfade, der Ordner wird per Subtree in Kursbücher eingebunden (`README.md`) |

Inhaltliche Vorgaben für alles, auch für Folien: `kirenz/lernplattform`, `docs/agent-arbeitsumgebung-konzept.md`. Vor inhaltlichen Änderungen die Abschnitte 1, 1b und 2 lesen (Zielgruppe ohne Programmierkenntnisse, eine Analogie durch alle Lektionen, werkzeugneutrale Sprache, eigenes Vorhaben mit Beispielfall als Variante B).

## Folien

- Quelle aller Decks ist `slides/decks.py`, die Grafiken liegen in `slides/includes/`. Bauen: `cd slides && python3 decks.py`, danach `quarto render <deck>.qmd`. Die `.qmd` nicht von Hand ändern, der nächste Lauf überschreibt sie.
- `slides/storyboard.md` bei jeder Änderung mitführen. Dort stehen je Folie Aussage, Form und Herkunft und die Lektionen, die bewusst kein Deck haben.

<!-- slides-kit:start -->
## Folien aus slides-kit

Alle Decks in diesem Repo entstehen nach `kirenz/slides-kit` (lokal `~/code/slides-kit`). Dieser Abschnitt wird dort gepflegt (`scripts/repo_verweis.py`), hier nicht von Hand ändern.

1. Lies in slides-kit `AGENTS.md` und `auftraggeber.md` und lade den Skill `slide-design`.
2. Nutze zuerst die vorhandenen Templates und Vorlagen, statt neu zu bauen: Folienkatalog `katalog/README.md`, Animationen und Simulationen in `includes/` (Übersicht `includes/README.md`), Einzelfolien in `library/`, fertige Decks als Muster in `presentations/`.
3. Lege ein neues Deck mit `bash ~/code/slides-kit/scripts/neues_deck.sh <zielordner> <deckname> [baustein ...]` an.
4. Halte im `storyboard.md` neben dem Deck „Katalog geprüft“ mit Datum und je Folie die Herkunft fest („übernommen aus“, „angepasst aus“ oder „neu, weil“).
5. Prüfe das Deck mit `python3 ~/code/slides-kit/scripts/check_deck.py <deck.qmd>` und behebe alle Befunde.
<!-- slides-kit:end -->
