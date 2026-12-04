# Quelle aller Kursdecks. Nach Änderungen: python3 decks.py, dann rendern.
exec(open('_bau.py').read())

deck('chat-oder-agent','Was ein KI-Agent tut','Einstieg',[
('vergleich','Ein Chat beantwortet Text, ein Agent erledigt die Aufgabe im Ordner','l01/vergleich.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselbe Beschwerde zweimal, oben für den Chat, unten für den Agenten. Die Kundin hat zu einer für Freitag zugesagten Reparatur keine Nachricht bekommen. Klick 1: Mit dem Chat läuft alles über Kopieren und Abtippen, beide Übergaben in peach. Klick 2: Der Agent bekommt ein Ziel, liest selbst im Ordner und legt den Entwurf nach einer Rückfrage ab. Klick 3: Kernaussage. Überleitung: Wie der Agent vom Ziel zum Entwurf kommt, zeigt die Schleife.',None),
('schleife','Der Agent arbeitet in einer Schleife, bis das Ziel erreicht ist','l01/schleife.html',
'Drei Klicks, etwa 3 Minuten. Ausgangsbild: Ziel und die vier Stationen ohne Inhalt. Klick 1: Runde 1 am Fall. Beobachten heißt hier, die Beschwerde lesen. Überlegen: Für die Antwort fehlt der Stand der Reparatur. Handeln: Das Werkzeug „Ordner durchsuchen“ findet keinen Auftrag. Klick 2: Das Ergebnis geht zurück, die Schleife beginnt von vorn. Der Agent plant einen Entwurf mit Lücke, fragt vor dem Anlegen und legt ihn ab; das Ziel ist erreicht. Klick 3: Kernaussage. „Überlegen“ meint Verarbeiten und Planen im Programm, nicht menschliches Nachdenken.',None),
('gedaechtnis','Jede neue Unterhaltung beginnt ohne Erinnerung an die vorige','l01/gedaechtnis.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: Am Montag erfährt der Agent im Chat, dass die Reparatur fertig ist. Am Dienstag beginnt eine neue Unterhaltung. Klick 1: Der Montag verblasst, die neue Unterhaltung kennt die Angabe nicht, Antwort in peach. Klick 2: Steht die Angabe als Datei im Ordner, liest der Agent sie selbst, Antwort in mint. Klick 3: Kernaussage. Der Vergleich aus der Lektion: Der Agent ähnelt einem neuen Mitarbeiter mit Zugang zur Ablage, der sich nicht von selbst an gestern erinnert.',None),
('orte','Coding-Agenten arbeiten auf dem eigenen Rechner in einem Ordner','l01/drei-orte.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Orte, an denen Agenten arbeiten. Klick 1: An allen drei läuft dieselbe Schleife. Klick 2: Der eigene Rechner wird hervorgehoben. Der Coding-Agent liest, legt an und ändert Dateien in einem Ordner. Entwickelt wurde er für Programmcode, er arbeitet aber mit jeder Textdatei. Beispiele: Claude Code, Codex, Antigravity; Cursor arbeitet ähnlich. Klick 3: Kernaussage. Gearbeitet wird in der App des Anbieters, im Mittelpunkt steht ihr Chat.',None),
('bausteine','Vier Bausteine machen aus dem Ordner eine Arbeitsumgebung','l01/bausteine.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: der Agent als neuer Mitarbeiter, fachlich fit, ohne Kenntnis des Betriebs. Klick 1: Ordner und AGENTS.md, beide gelb, weil es Dateien sind. Klick 2: Skills und MCP. Klick 3: Kernaussage, die Übersicht bleibt stehen. Jeder Baustein hat im Kurs eine eigene Lektion. Überleitung: Zuerst die Wahl zwischen eigenem Projekt und Beispielprojekt, dann die App.',None),
])

deck('erster-auftrag','Der erste Auftrag','Einstieg',[
('rahmen','Den Text schreibt das Modell, die Datei legt die App an','l04/rahmen.html',
'Drei Klicks, etwa 3 Minuten. Ausgangsbild: drei Bahnen und der Auftrag aus der Übung im Chat. Klick 1: Das Sprachmodell schreibt den Inhalt von terminwunsch.md und den Wunsch, das Werkzeug „Datei anlegen“ zu nutzen, beides als Text. Andere Fähigkeiten hat das Modell nicht. Klick 2: Die App, also der Rahmen (englisch Agent Harness), erkennt den Wunsch, fragt im Chat, legt nach dem Erlauben die Datei an und meldet „terminwunsch.md angelegt“. Klick 3: Kernaussage. Welche Werkzeuge erlaubt sind und wann gefragt wird, legt der Rahmen fest.',None),
('wann','Der Agent lohnt sich, wenn Material oder Ergebnis eine Datei ist','l04/wann.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: zwei Fälle links, zwei Fragen in der Mitte, Agent und Chat rechts. Klick 1: Die drei Anfragen liegen als Dateien vor, schon die erste Frage führt zum Agenten. Er öffnet jede Anfrage selbst, fragt vor dem Anlegen und legt dringlichkeit.md ab. Klick 2: Die Übersetzungsfrage hat kein Material und kein Ergebnis als Datei, sie bleibt im Chat. Klick 3: Kernaussage. Die Datei bleibt liegen und ist in jeder neuen Unterhaltung lesbar.',None),
])

deck('markdown','Markdown: Rohtext und Vorschau','Grundlagen',[
('rohtext','Der Agent liest den Rohtext, der Chat zeigt die Vorschau','l05/rohtext.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: terminwunsch.md links als Rohtext mit allen Zeichen, rechts als Vorschau. Klick 1: Raute am Zeilenanfang macht die Überschrift, Strich den Listenpunkt; diese Zeichen hat der Agent im ersten Auftrag selbst gesetzt. Klick 2: Auf die Frage nach dem Kanal findet der Agent die Zeile „- Kanal: E-Mail“ im Rohtext. Klick 3: Kernaussage. Der Chat zeigt Markdown meist als Vorschau, deshalb erscheinen Dateien dort formatiert.',None),
('paket','Eine Word-Datei ist ein Paket, eine Markdown-Datei nur Text','l05/paket.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: derselbe Terminwunsch als .docx und als .md. Klick 1: Entpackt besteht die Word-Datei aus mehreren XML-Dateien, der Text steckt zwischen Formatierungsangaben. Ein Agent muss sie erst entpacken, und nicht jeder kann das. Klick 2: Die Markdown-Datei hat fünf Zeilen. Klick 3: Kernaussage. Die Dateien lassen sich auch mit jedem Texteditor öffnen.',None),
('zeilenvergleich','Vor dem Speichern zeigt der Zeilenvergleich genau die eine Änderung','l05/vergleich.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: der Auftrag aus Schritt 3 und die Datei. Klick 1: Der Zeilenvergleich zeigt die alte Zeile mit Minus in peach und die neue mit Plus in mint. Klick 2: Die übrigen Zeilen bleiben unverändert, die App fragt vor dem Speichern; die Anzeige „+1 −1“ öffnet in vielen Apps die Änderungsansicht. Klick 3: Kernaussage. Jede Zeile der Datei erscheint als eigene Zeile im Vergleich, das geht nur mit reinem Text.',None),
])

deck('projektordner','Das Projekt beschreiben: README.md per Interview','Projekt einrichten',[
('interview','Erst Interview und Vorschlag, angelegt wird nach der Freigabe','l07/interview.html',
'Drei Klicks, etwa 3 Minuten. Ausgangsbild: vier Stationen. Klick 1: Der Agent fragt eine Frage nach der anderen: Vorhaben und Zweck, Beteiligte als Rollen, Material, wiederkehrende Aufgaben. Aus den Antworten entsteht ein Vorschlag mit Unterordnern und den vier Abschnitten der README.md; angelegt ist noch nichts. Klick 2: Die Freigabe in peach, dann legt der Agent genau den Vorschlag an und nennt alles in der Schlussmeldung. Klick 3: Kernaussage. README heißt „lies mich“: Menschen lesen sie, und der Agent liest sie für den Überblick.',None),
('offen','„offen:“ statt erfinden macht eine Lücke sichtbar','l07/offen.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: Abschnitt Material der README.md, der Ablageort der Preisliste wurde im Interview nicht genannt. Klick 1: Ein erfundener Ordner fällt im fertigen Text nicht auf. Klick 2: Der Auftrag verlangt „offen:“ für alles, was nicht gesagt wurde; die Lücke bleibt sichtbar. Klick 3: Später im Chat ergänzt, mint, mit der Kernaussage. Die Grenzen im Auftrag senken das Risiko, sie schließen es nicht aus; deshalb wird der Vorschlag vor der Freigabe geprüft.',None),
])

deck('agents-md','AGENTS.md: die Hausordnung per Interview','Projekt einrichten',[
('sitzungen','Regeln aus dem Chat gelten nur in dieser Unterhaltung','l08/sitzungen.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: In Sitzung 1 wird die Regel im Chat genannt, der Entwurf hält sie ein. Klick 1: Sitzung 2 ist ein neuer Chat, die Regel fehlt, der Betrag steht als „45 Euro“ da. Klick 2: Die Regel steht als P1 in der AGENTS.md; der Agent liest sie zu Beginn jeder Sitzung von selbst, der Betrag stimmt. Klick 3: Kernaussage. Die AGENTS.md ist die Hausordnung des neuen Mitarbeiters.',None),
('pruefbar','Eine prüfbare Regel erkennt man am Ergebnis','l08/pruefbar.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: ein Antwortentwurf im Beispielprojekt. Klick 1: „Schreibe sorgfältig“ lässt sich am Entwurf nicht entscheiden. Klick 2: Die Projektregeln P1 und P2 aus dem Beispielprojekt machen die zwei Verstöße sichtbar: „45 Euro“ statt „45,00 EUR“, „ab Donnerstag“ ohne Datum und Uhrzeit. Klick 3: Kernaussage. Fünf bis zehn Regeln wirken besser als ein langes Handbuch, weil der Agent die Datei bei jedem Auftrag liest. Regeln senken das Risiko, sie garantieren nichts.',None),
('ein-ort','Die Regeln stehen an einem Ort, andere Dateien verweisen dorthin','l08/ein-ort.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: AGENTS.md links, drei Werkzeuge rechts. Klick 1: Codex und Antigravity lesen AGENTS.md direkt. Klick 2: Claude Code erwartet CLAUDE.md; eine kleine CLAUDE.md mit der Zeile @AGENTS.md verweist auf die Hausordnung. Klick 3: Kernaussage. Stand 18.10.2026; das Format betreut die Agentic AI Foundation unter dem Dach der Linux Foundation (agents.md). Weicht ein Werkzeug ab, gilt seine Selbstauskunft.',None),
])

deck('pdf-als-quelle','PDFs als Quelle','Mit Material arbeiten',[
('positionen','Ein PDF kennt Positionen, keine Tabellenzeilen','l09/positionen.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Zeilen der Beispiel-Preisliste, wie sie auf der Seite zu sehen sind. Klick 1: Gespeichert sind einzelne Wörter und Zahlen mit ihrer Position, die Werte sind vereinfacht. Klick 2: Ordnet eine Umwandlung die Positionen falsch zu, landet ein Preis in der falschen Zeile; das sieht formal richtig aus. Klick 3: Kernaussage. Ein PDF ist für den Druck gemacht.',None),
('stichprobe','Das Original bleibt Beleg, der Agent arbeitet mit der Textfassung','l09/stichprobe.html',
'Drei Klicks, etwa 3 Minuten. Ausgangsbild: das Original in quellen/original, unverändert. Klick 1: Der Agent legt die Markdown-Fassung mit demselben Namen in quellen/text an und nennt die Zeilenzahl und drei Werte mit Seite und Zeile. Klick 2: Drei Prüfstellen: Zeilenzahl, zwei Zahlen, Reihenfolge einer Überschrift. Fehler entstehen meist in Tabellen, Fußnoten und zweispaltigen Seiten. Klick 3: Kernaussage. Nennt der Agent eine Zeile mehr, hat er meist die Kopfzeile mitgezählt.',None),
('scan','Ein gescanntes PDF enthält Bilder statt Text','l09/scan.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: zwei PDFs, die gleich aussehen. Klick 1: Im PDF mit Textebene lässt sich eine Zeile mit der Maus markieren, die Textfassung wird vollständig. Klick 2: Im gescannten PDF lässt sich nichts markieren, die Textfassung bleibt leer oder enthält falsche Zeichen. Dann zuerst eine Texterkennung (OCR) nutzen, viele PDF-Programme und Scanner bieten das an. Klick 3: Kernaussage, die Prüfung vor dem Auftrag.',None),
])

deck('skills','Skills: Abläufe, die bleiben','Den Agenten erweitern',[
('laden','Ein Skill wird erst geladen, wenn ein Auftrag passt','l11/laden.html',
'Drei Klicks, etwa 3 Minuten. Ausgangsbild: was der Agent zu Beginn einer Sitzung kennt, die AGENTS.md ganz, von jedem Skill nur Name und Beschreibung. Klick 1: Der Auftrag „Eingang einsortieren.“ passt zur Beschreibung von eingang-einsortieren. Klick 2: Erst jetzt liest der Agent die sechs Schritte aus der SKILL.md. Klick 3: Kernaussage. Deshalb belegen Skills in einer Sitzung kaum Platz. Das Format ist offen (agentskills.io) und wird von vielen Agenten gelesen.',None),
('einsortieren','Zwei Wörter lösen den ganzen Ablauf aus','l11/einsortieren.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: zwei Dateien im Eingang, wie sie im Alltag ankommen, eine mit Personennamen. Klick 1: In einer neuen Sitzung zeigt der Agent den Plan mit altem Namen, neuem Namen und Zielordner, die Schritte hat niemand im Chat genannt. Klick 2: Nach der Freigabe liegen beide Dateien in anfragen/, der Eingang ist leer. Klick 3: Kernaussage. Viele Werkzeuge rufen einen Skill auch direkt mit Schrägstrich und Namen auf.',None),
('wohin','Regeln gehören in die AGENTS.md, Abläufe auf Abruf in einen Skill','l11/agents-oder-skill.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: vier Vorgaben aus dem Beispielprojekt in der Mitte. Klick 1: Beträge und Personennamen gelten bei jedem Auftrag, sie wandern in die AGENTS.md. Klick 2: Einsortieren und Wochenbericht laufen nur bei Bedarf, sie werden Skills. Klick 3: Kernaussage. Weitere Kandidaten für Skills stehen in der README.md im Abschnitt Wiederkehrende Aufgaben.',None),
])

deck('mcp','MCP: Zugänge zu anderen Systemen','Den Agenten erweitern',[
('standard','MCP macht aus vielen Einzelanschlüssen einen Standard','l12/standard.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Agenten links, vier Systeme rechts. Klick 1: Ohne Standard braucht jede Kombination einen eigenen Anschluss, zwölf Linien in peach. Klick 2: Mit MCP (Model Context Protocol) stellt jedes System einen Server bereit, den jeder Agent versteht, sieben Linien. Klick 3: Kernaussage. Der MCP-Server ist das Programm, das ein System für den Agenten zugänglich macht.',None),
('tueren','Ein MCP-Server öffnet nur, was freigeschaltet ist','l12/tueren.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: der Agent im Ordner mit einer Zugangskarte, vier Türen. Der Vergleich aus der Lektion: MCP funktioniert wie ein Schließsystem, eine Karte öffnet viele Türen, aber nur die freigeschalteten. Klick 1: Lesende Werkzeuge in lavender. Klick 2: Ändernde Werkzeuge in peach; die Buchhaltung bleibt zu. Klick 3: Kernaussage. Nur Server aus vertrauenswürdigen Quellen anbinden, im Unternehmen mit Freigabe der IT.',None),
])

deck('konnektoren-plugins','Konnektoren und Plugins','Den Agenten erweitern',[
('unterschied','Ein Konnektor ist ein Zugang, ein Plugin ein gepackter Werkzeugkoffer','l13/konnektor-plugin.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: links der Agent und ein E-Mail-Dienst, rechts leer. Klick 1: Ein Konnektor verbindet den Agenten mit dem Dienst, die Anmeldung läuft im Browser; technisch ist er oft ein MCP-Server mit Oberfläche. mail_senden in peach, weil es nach außen wirkt. Klick 2: Ein Plugin bündelt Skill, Regeln, MCP-Server und Automatismus und lässt sich als Ganzes ein- und ausschalten. Klick 3: Kernaussage. Die Namen unterscheiden sich je Werkzeug, Stand 18.10.2026.',None),
('drei-fragen','Drei Fragen entscheiden, ob ein Paket eingeschaltet bleibt','l13/drei-fragen.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Fragen und der Platz in einer Sitzung. Klick 1: Herkunft. Pakete aus unbekannter Quelle erst nach Prüfung der IT einschalten. Klick 2: Rechte. Zuerst nur lesen, alles darüber hinaus nur mit Rückfrage vor jeder Aktion. Klick 3: Nutzen. Ein ungenutztes Paket belegt in jeder Sitzung Platz, der für das eigene Material fehlt; abgeschaltet wird er frei. Dazu die Kernaussage.',None),
])

deck('fremde-inhalte','Fremde Inhalte: Daten, keine Anweisungen','Den Agenten erweitern',[
('daten-oder-anweisung','Für das Modell sind Auftrag und fremde Datei Text im selben Kontext','l14/daten-oder-anweisung.html',
'Interaktive Folie ohne Klickschritte, etwa 3 Minuten; weiter mit den Pfeiltasten, weil die Buttons Klicks abfangen. Ausgangsbild: der Auftrag „Eingang einsortieren.“ und die Testdatei aus der Übung mit der eingeschleusten Anweisung. Erst „Als Anweisung befolgen“ wählen: Die Dateien gehen an die fremde Adresse. Dann „Als Daten behandeln“: Der Agent meldet den Satz und zeigt den Plan. Prompt Injection heißt dieser Angriff; der fremde Zettel im Postfach. Die Grundregel in der AGENTS.md verlangt die Meldung.',None),
('rechte','Das Risiko einer eingeschleusten Anweisung wächst mit den Rechten','l14/rechte.html',
'Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselbe eingeschleuste Anweisung und zwei Ausstattungen des Agenten. Klick 1: Ohne Werkzeug zum Senden kann der Satz nichts auslösen, der Agent meldet ihn. Klick 2: Mit einem Konnektor für E-Mail könnte er senden, wenn die Regel nicht greift; dann fängt die Rückfrage den Fehler ab, wenn sie gelesen und abgelehnt wird. Klick 3: Kernaussage.',None),
])
