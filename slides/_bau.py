# Erzeugt die Köpfe der Kursdecks; Inhalt steht in den Folien unten. Aufruf: python3 _bau.py
kopf=open('_kopf.txt').read()
KURS='Produktiv mit einem Agenten arbeiten'
def deck(name,title,teil,folien):
    s=f'---\ntitle: "{title}"\nsubtitle: "{KURS} · {teil}"\n'+kopf+f'    footer: "{KURS} | {title}"\n---\n'
    for i,(fid,titel,inc,notes,extra) in enumerate(folien):
        s+=f'\n## {titel} {{#{fid} .assist-slide}}\n\n{{{{< include includes/{inc} >}}}}\n'
        if extra: s+=f'\n{extra}\n'
        if 'Überleitung:' not in notes:
            nxt = folien[i+1][1] if i+1 < len(folien) else None
            notes += (f' Überleitung: Als Nächstes die Frage, warum gilt: {nxt}.' if nxt
                      else ' Überleitung: Zurück in die Lektion, dort folgt die Übung am eigenen Ordner.')
        s+=f'\n::: {{.notes}}\n{notes}\n:::\n'
    open(name+'.qmd','w').write(s)
