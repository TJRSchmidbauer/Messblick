<!-- Messblick – Handreichung für Lehrkräfte. Gestaltete PDF-Fassung: python3 docs/design/build-design-pdf.py -->
# Messblick – Handreichung für Lehrkräfte

**Physik-Messwerterfassung per Kamera für den Unterricht am bayerischen Gymnasium**

Stand: 13.12.2026 · Fassung 1.0 für die Fachschaft · Zu Messblick, Version 2.0 (Branch `main`)

> **Wie diese Handreichung zu lesen ist.** Sie beschreibt, was Messblick kann und wie sich das im Unterricht nutzen lässt. Die Bedienung stützt sich auf den Quelltext, die README und die eingebaute Anleitung der App. Die Unterrichtsvorschläge sind fachdidaktische Vorschläge, noch nicht in der Klasse erprobt, und Messblick selbst wurde bisher nur mit der Demo, synthetischen Bildern und zwei Handyvideos geprüft. Was angenommen wurde oder noch fehlt, steht gesammelt in Kapitel 13. Wer es eilig hat, liest Kapitel 2 („Schnellstart“) und Anhang B („Checkliste vor der Stunde“). Technik und Datenschutz für die Schul-IT stehen in Anhang D.

## Inhalt

1. [Überblick: Was Messblick ist und was nicht](#1-überblick-was-messblick-ist-und-was-nicht)
2. [Schnellstart in zwei Minuten](#2-schnellstart-in-zwei-minuten)
3. [Die vier Schritte im Überblick](#3-die-vier-schritte-im-überblick)
4. [Aufnahme vorbereiten: Aufbau und Kamera](#4-aufnahme-vorbereiten-aufbau-und-kamera)
5. [Bedienung Schritt für Schritt](#5-bedienung-schritt-für-schritt)
6. [Versuchsvorlagen](#6-versuchsvorlagen)
7. [Einsatz im Unterricht](#7-einsatz-im-unterricht)
8. [Export und Protokoll](#8-export-und-protokoll)
9. [Ansichten und Zugänglichkeit: Beamer, Handy, Kontrast](#9-ansichten-und-zugänglichkeit-beamer-handy-kontrast)
10. [Drei Arbeitsabläufe aus der Praxis](#10-drei-arbeitsabläufe-aus-der-praxis)
11. [Fehlerbehebung](#11-fehlerbehebung)
12. [Datenschutz und Offlinebetrieb](#12-datenschutz-und-offlinebetrieb)
13. [Annahmen, Lücken und offene Fragen](#13-annahmen-lücken-und-offene-fragen)
- [Anhang A: Alle Versuchsvorlagen auf einen Blick](#anhang-a-alle-versuchsvorlagen-auf-einen-blick)
- [Anhang B: Checkliste vor der Stunde](#anhang-b-checkliste-vor-der-stunde)
- [Anhang C: Kurzreferenz Messraten, Tasten und Fitmodelle](#anhang-c-kurzreferenz-messraten-tasten-und-fitmodelle)
- [Anhang D: Hinweise für Fachschaft und Schul-IT](#anhang-d-hinweise-für-fachschaft-und-schul-it)

---

## 1 Überblick: Was Messblick ist und was nicht

Messblick liest Messgeräte mit der Kamera ab. Man filmt ein Zeigerinstrument (zum Beispiel das PHYWE-Demogerät) oder eine Digitalanzeige (zum Beispiel ein Multimeter) live oder als Videodatei, und die App macht daraus eine Messreihe mit Graph, Tabelle, Fit und Protokoll. Damit entsteht aus einem Lehrer- oder Schülerversuch ohne Schnittstelle, ohne Sensorbox und ohne Zusatzkosten ein auswertbarer Datensatz.

Messblick läuft im Browser, braucht kein Konto, schickt nichts an einen Server und funktioniert nach einmaligem Laden auch ohne Internet. Video, Bilder und Messwerte bleiben auf dem Gerät.

![Schritt 1: Quelle wählen](../public/anleitung-bilder/01-quelle.jpg)

### Was Messblick für den Unterricht leistet

| Aufgabe im Unterricht | Was Messblick dafür bietet |
| --- | --- |
| Messwerte ohne Messwerterfassung gewinnen | Ablesen von Zeigerinstrumenten und 7-Segment-, LCD- und Punktmatrix-Anzeigen per Kamera, bis zu vier Größen gleichzeitig |
| Verläufe sichtbar machen | Große Live-Zahl je Gerät, Graph über der Zeit oder über einem zweiten Messgerät, zwei y-Achsen |
| Auswerten wie im Praktikum | Fit mit Messunsicherheit (Gerade bis gedämpfter Sinus), R², χ² je Freiheitsgrad, Residuen, Literaturvergleich |
| Standardversuche abkürzen | 19 Versuchsvorlagen, die Geräte, Achsen und Fitmodell einstellen und die gesuchte Größe samt Unsicherheit berechnen |
| Bewegungen und Töne messen | Markerverfolgung (Ort in Metern), Lichtschranke aus der Kamera, Mikrofon als Frequenz- und Pegelmesser |
| Selbstständiges Arbeiten | Vorhersage vor der Messung, Aufgabe für die Klasse als Datei, druckfertiges Protokoll |
| Ergebnisse der Klasse vergleichen | Klassenansicht: Gruppen zeigen einen QR-Code, die Lehrkraft scannt ihn, ohne Server |
| Ausgabe für jedes Medium | CSV, XLSX, PNG und Protokoll; Beamer-Modus, Handy-Layout, Hell, Dunkel und Hoher Kontrast |

### Grenzen (bitte im Unterricht ansprechen)

- **Die Kamera ist kein Messgerät.** Messblick liest ab, was das Gerät anzeigt. Die Genauigkeit ist die des Instruments plus die des Ablesens. Die Live-Zahl immer einmal gegen das Gerät prüfen.
- **Ruhiges Bild nötig.** Die Kalibrierung gilt für einen festen Bildausschnitt. Verrutscht die Kamera, stimmen die Werte nicht mehr; ein Bildanker gleicht Verschiebung aus, aber kein Drehen und kein Zoomen.
- **Zeitauflösung.** Sie ist ein Bildabstand (bei 30 Bildern pro Sekunde etwa 33 ms; die Lichtschranke interpoliert deutlich besser). Sehr schnelle Vorgänge sind nichts für Messblick.
- **Mikrofonpegel relativ.** Der Pegel in dB ist auf Vollaussteuerung bezogen, kein geeichter Schalldruckpegel.
- **Die Kamerahelligkeit ist nicht kalibriert.** Belichtungsautomatik und Gamma verfälschen. Für Lux-Werte ist ein Abgleich mit einem Luxmeter nötig.

> **Stand: noch nicht im Unterricht erprobt.** Die Ablesung wurde mit synthetischen Bildern, der Demo und zwei Handyvideos geprüft (zwei Zeigerinstrumente, ein Digitalmultimeter), nicht live an PHYWE-Geräten und nicht im Unterricht. Planen Sie vor dem ersten Einsatz einen Probelauf mit den Geräten Ihrer Schule (Anhang B).

---

## 2 Schnellstart in zwei Minuten

Ohne Kamera und ohne Gerät: Die Demo bringt ein Zeigerinstrument, eine Digitalanzeige und eine Pendelkugel mit.

1. **Öffnen.** <https://tjrschmidbauer.github.io/Messblick/> im Browser. Kein Konto, keine Installation.
2. **Demo wählen.** In Schritt 1 *Quelle* auf **Demo** klicken.
3. **Zeigerinstrument anlegen.** In Schritt 2 *Geräte* **Zeigerinstrument ablesen** wählen, den Drehpunkt anklicken, dann zwei Skalenstriche (0 und 10) und deren Werte eintippen.
4. **Digitalanzeige anlegen.** **Digitalanzeige ablesen** wählen und ein Rechteck eng um die Ziffern ziehen.
5. **Messen.** In Schritt 3 *Messen* **5 pro Sekunde** und **Video auswerten** wählen.
6. **Auswerten.** In Schritt 4 *Auswertung* erscheint der Graph. Unter „Fit und Größen“ das Modell **Sinus mit Offset** wählen.

Direktlinks, die man an die Klasse geben oder als QR-Code aufhängen kann (hinter die Adresse der App setzen):

| Ziel | Endung |
| --- | --- |
| Die App selbst | `/` |
| Anleitung für Schüler (auch offline) | `anleitung.html` |
| Übersicht aller Versuche | `versuche/` |
| Ein Versuch mit Aufbau und Ablauf | `versuche/<Kennung>/` (Kennungen in Anhang A) |
| Versuch direkt in der App öffnen | `#vorlage=<Kennung>` |

> **Tipp.** Der Knopf „Diesen Versuch in Messblick öffnen“ auf jeder Versuchsseite führt mit `#vorlage=<Kennung>` in die App und stellt die Vorlage schon ein. Das spart den Schülern den Weg durch Schritt 1.

---

## 3 Die vier Schritte im Überblick

Messblick führt in vier Schritten, oben als Register: **1 Quelle → 2 Geräte → 3 Messen → 4 Auswertung**. Der aktive Reiter ist dunkel, erledigte Schritte tragen ein Häkchen.

| Schritt | Frage | Was man tut | Ergebnis |
| --- | --- | --- | --- |
| 1 Quelle | Wie möchtest du messen? | Frei messen, Standardversuch oder Aufgabe der Lehrkraft; Kamera, Videodatei, Demo oder Mikrofon | Bild oder Ton liegt an |
| 2 Geräte | Was willst du messen? | Zeigerinstrument und Digitalanzeige kalibrieren; unter „Weitere Werkzeuge“ Marker, Lichtschranke, Bildanker | Große Live-Zahl je Gerät |
| 3 Messen | Wie oft pro Sekunde? | Messrate wählen, Aufnahme starten oder Video auswerten, optional Vorhersage zeichnen | Messreihe |
| 4 Auswertung | Was zeigen die Daten? | Achsen, Fit, Parameterreihe, Beschriftung, Export | Graph, Tabelle, Protokoll |

### Orientierung in der App

- **Statusleiste** unter den Reitern: Quelle, Anzahl der Größen, Messpunkte und gewählter Versuch auf einen Blick.
- **Graue Knöpfe** haben einen Satz daneben, der sagt, was noch fehlt.
- **Fragezeichen** neben den Überschriften öffnen den passenden Abschnitt der Anleitung.
- **Jedes Gerät hat eine feste Farbe und ein Symbol** (Gerät 1 rot mit Kreis, Gerät 2 blaugrün mit Dreieck, Gerät 3 olivgrün mit Quadrat, Gerät 4 violett mit Raute). Beides folgt dem Gerät durch Bild, Live-Zahl, Graph, Tabelle und Export und trägt die Bedeutung auch ohne Farbsehen.

### Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Gerät, Größe | Alles, was die App misst: ein abgelesenes Instrument, ein Marker (x und y), eine Lichtschranke, ein Ton oder eine abgeleitete Größe |
| Messreihe | Die Messpunkte einer Aufnahme über der Zeit; „Reihe sichern“ legt sie zum Vergleichen beiseite |
| Parameterreihe | Mehrere Aufnahmen mit je einem anderen Parameter (zum Beispiel Masse); je Aufnahme ein Wert in der Tabelle |
| Marker, Zone, Anker | Marker: Körper, dessen Ort verfolgt wird. Zone: Bildbereich der Lichtschranke. Anker: ruhender Punkt, der Kamerawackeln ausgleicht |

---

## 4 Aufnahme vorbereiten: Aufbau und Kamera

Die Qualität der Messwerte hängt vor allem vom Bild ab. Fünf Minuten Sorgfalt beim Aufbau sparen die halbe Stunde Fehlersuche.

### 4.1 Die fünf Regeln für ein gutes Bild

1. **Ruhiges Bild.** Kamera aufs Stativ oder fest aufstützen. Verrutscht die Kamera, stimmt die Kalibrierung nicht mehr.
2. **Frontal filmen.** Das Gerät gerade von vorn aufnehmen, ohne Spiegelung vom Fenster oder von der Deckenlampe. Schräg aufgenommen wird die runde Skala zur Ellipse.
3. **Groß genug.** Skala oder Ziffern sollen mindestens ein Drittel der Bildhöhe füllen. Die App warnt bei Unschärfe, Spiegelung, zu wenig Kontrast und zu kleiner Darstellung.
4. **Gleichmäßiges Licht.** Bei Lichtschranke und Markerverfolgung stört wechselndes Licht im Raum.
5. **Videodatei als Rückfallebene.** Wer ein Video aufnimmt, kann es danach schneller als in Echtzeit auswerten und beliebig oft wiederholen. Das hilft, wenn die Live-Kamera nicht läuft (Kapitel 11).

### 4.2 Live oder Video?

| | Live-Kamera | Videodatei |
| --- | --- | --- |
| Vorteil | Sofortige Messkurve, Klasse sieht zu | Wiederholbar, kein HTTPS-Problem, Auswertung auch ohne Versuchsaufbau |
| Nachteil | Browser braucht die Erlaubnis und eine sichere Adresse | Ein Arbeitsschritt mehr; die Auswertung dauert bei 30 Bildern pro Sekunde etwa so lange wie das Video |
| Geeignet für | Lehrerversuch am Laptop mit Beamer | Gruppenversuche, Hausaufgabe, Fälle mit schwachem WLAN |

> **Hinweis zu Maßen.** Die Angaben („mindestens ein Drittel der Bildhöhe“, Stativ) stammen aus der eingebauten Anleitung. Sie sind Faustregeln, keine geprüften Grenzwerte; die Prüfliste für echte Geräte (Anhang B) ist dafür gedacht, sie an den eigenen Geräten zu bestätigen.

---

## 5 Bedienung Schritt für Schritt

### 5.1 Schritt 1: Quelle wählen

Zuerst die Frage „Wie möchtest du messen?“:

- **Frei messen:** eigener Aufbau, alles wird selbst eingestellt.
- **Standardversuch:** eine Vorlage stellt Geräte, Achsen und Auswertung ein (Kapitel 6).
- **Aufgabe der Lehrkraft:** lädt eine Aufgabendatei (Kapitel 7.4).

Danach die Quelle: **Kamera** nimmt live auf (der Browser fragt nach Erlaubnis; auf einer Webseite nur über HTTPS). **Videodatei** öffnet ein gefilmtes Video; mit dem Regler „Zeit im Video“ findet man eine Stelle. **Demo** braucht nichts. Darunter stehen **Mikrofon** und **Demo-Ton**.

### 5.2 Schritt 2: Zeigerinstrument

![Kalibriertes Zeigerinstrument mit drei Markierungen](../public/anleitung-bilder/02-zeigerinstrument.jpg)

1. Drehpunkt des Zeigers anklicken.
2. Einen Skalenstrich mit bekanntem Wert anklicken und den Wert eintippen, zum Beispiel 0.
3. Einen zweiten Skalenstrich möglichst weit vom ersten anklicken und den Wert eintippen, zum Beispiel 10.

Die große Zahl oben zeigt sofort, ob die Ablesung stimmt. Stimmt sie nicht, die Punkte mit der Maus ziehen, mit den Pfeiltasten verschieben (Umschalt = 5 Bildpunkte) oder den letzten Schritt mit Strg+Z zurücknehmen. Ob die Skala mehr oder weniger als 180° überstreicht, erkennt die App am Zeiger selbst; liegt sie falsch, hilft „Skala größer als 180°“.

**Kalibrierung prüfen.** Nach dem Kalibrieren zeichnet die App einen dicken Bogen und beschriftet die Skalenenden mit den eingetippten Werten. Der Bogen muss auf der aufgedruckten Skala liegen und von „0 V“ bis „30 V“ reichen. Liegt er daneben oder zu kurz, nachziehen oder neu kalibrieren. Steht der Zeiger laut Ablesung außerhalb der Skala (48 V bei 0 bis 30 V), warnt die App.

**Drehpunkt verdeckt.** Bei vielen Demogeräten liegt der Drehpunkt hinter der Frontplatte, sichtbar ist nur der obere Teil des Zeigers. Dann in der Gerätekarte „Drehpunkt verdeckt (drei Skalenstriche)“ ankreuzen und nacheinander Anfang, Ende und einen Strich in der Mitte der Skala anklicken, jeweils genau am Skalenbogen.

> **Stolperstein.** Nicht auf das untere Ende des sichtbaren Zeigers klicken, wenn der Drehpunkt verdeckt ist: Dann stimmen die Werte nicht.

**Weitere Hilfen** für echte Zeigerinstrumente:

- Die beiden Skalenstriche möglichst weit auseinander wählen, am besten Anfang und Ende.
- Heller Zeiger auf dunklem Grund: das Häkchen „Zeiger dunkel auf hellem Grund“ entfernen.
- Roter, dünner Zeiger: Die App erkennt ihn beim Kalibrieren und liest nach Farbe („Zeiger rot“ in der Gerätekarte). Schwarze Buchstaben wie „A“ oder „V“ stören dann nicht.
- Quer gefilmt: unter dem Bild „Bild nach links/rechts drehen“; die Drehung wirkt auf alle Auswertungen.
- „Drehpunkt aus Video bestimmen“: Bei bewegtem Zeiger (mindestens 3°) schneidet die App die Zeigerlinie aus 40 Bildern. Das ist genauer als drei Skalenstriche.

### 5.3 Schritt 2: Digitalanzeige

![Digitalanzeige mit Rechteck um die Ziffern](../public/anleitung-bilder/03-digital.jpg)

Ein Rechteck eng um die Ziffern ziehen. Danach **Ziffern** (Anzahl der Stellen) und bei Bedarf **Dezimalstellen** einstellen, wenn die Anzeige keinen Punkt zeigt. Steht die Anzeige schief, lässt sich das Video um 90° drehen; für kleinere Schrägen sitzt über dem Rechteck ein runder Anfasser, der das Rechteck um bis zu ±45° dreht (nahe 0° rastet er ein).

![Gerätekarte einer Digitalanzeige](../public/anleitung-bilder/04-geraetekarte.jpg)

**Schrift.** „automatisch“ liest 7-Segment-Ziffern und fällt bei Unsicherheit auf den Zeichenvergleich zurück. „LCD / Punktmatrix“ erzwingt den Zeichenvergleich für LCD mit schwachem Kontrast, Schrägschrift und Punktmatrix-Anzeigen.

**Ziffern anlernen.** Liest die App eine Anzeige nur unsicher, einmal eintippen, was das Gerät gerade zeigt. Die App merkt sich diese Ziffern (nur lokal) und liest danach sicherer.

**Tipps für LCD-Multimeter:**

- Rechteck eng um die Ziffern, Kamera ruhig halten.
- Dezimalstellen fest eintragen, sonst hält die App Staub für einen Punkt.
- Beim Umschalten der Anzeige stehen schwache Nachbilder der alten Ziffern. Einzelne Ausreißer mit „Glätten“ entfernen, längere Spitzen in der Wertetabelle von Hand korrigieren.

> **Wichtig: Bereichswechsel am Multimeter.** Wechselt man den Messbereich, müssen Einheit und Dezimalstellen in der Gerätekarte angepasst werden. Springt ein Wert um genau eine Zehnerpotenz, warnt die App live und markiert die Stelle in der Auswertung; ein Klick rechnet die Werte ab dort um, ein weiterer nimmt es zurück. Sprünge um andere Faktoren erkennt sie nicht.

### 5.4 Messunsicherheit angeben

![Messunsicherheit Güteklasse mit Klasse und Messbereich](../public/anleitung-bilder/05-unsicherheit.jpg)

1. **Art wählen:** Güteklasse, Ziffernschritte, fester Wert oder Zählrate (√N).
2. **Güteklasse** eintragen, zum Beispiel 1,5.
3. **Messbereich** (Endwert) eintragen, zum Beispiel 10. Daraus folgt σ = 1,5 % von 10 V = 0,15 V.

Mit Unsicherheit zeigt der Graph Fehlerbalken, und der Fit wird gewichtet. Ohne Angabe schätzt die App die Parameterfehler aus der Streuung der Punkte und sagt das.

> **Tipp.** Die Güteklasse steht auf dem Skalenblatt des Zeigerinstruments (zum Beispiel 2,5). Bei Digitalanzeigen nimmt man „Ziffernschritte“ oder die Herstellerangabe des Multimeters. So üben die Schüler nebenbei den Umgang mit Messunsicherheiten.

### 5.5 Bewegung verfolgen, Lichtschranke und Bildanker

Alle drei Werkzeuge stehen eingeklappt unter „Weitere Werkzeuge“ in Schritt 2 und klappen von selbst auf, sobald man eines benutzt. Zum Üben liefert die Demo eine Pendelkugel.

**Bewegung verfolgen (Marker).**

![Marker um die Pendelkugel und Maßstab](../public/anleitung-bilder/06-marker.jpg)

1. Rechteck eng um den Marker ziehen (dunkle Kugel, farbiger Klebepunkt). Bei einer Videodatei vorher den Regler auf den Anfang der Bewegung stellen.
2. Maßstab setzen: zwei Punkte anklicken und den echten Abstand in Metern eintippen. Ohne Maßstab kommt das Ergebnis in Bildpunkten.

Die App findet den Marker in jedem Bild wieder und liefert Ort x und y in Metern (Startpunkt als Nullpunkt, y nach oben). Der Marker zählt als **zwei** Größen. Geschwindigkeit und Beschleunigung ergeben sich in der Auswertung über „Neue Größe“ als Ableitung nach der Zeit. Verlässt der Marker das Bild, fehlen die Werte, bis er wieder auftaucht.

**Lichtschranke aus der Kamera.**

![Schmale Zone in der Mitte der Pendelbahn](../public/anleitung-bilder/06b-lichtschranke.jpg)

Eine schmale Zone dorthin ziehen, wo der Körper durchläuft, zum Beispiel in die Mitte der Pendelbahn. Die App misst die Helligkeit der Zone, erkennt jeden Durchgang auf unter einen Bildabstand genau und liefert die Zeit zwischen den Durchgängen, die Periodendauer (jeder zweite Durchgang) und mit der Breite des Körpers die Geschwindigkeit, jeweils mit Unsicherheit. Für kurze Durchgänge in Schritt 3 eine hohe Messrate wählen (bei Videos 30 oder 60 pro Sekunde).

Die Zone misst auch allgemein die Helligkeit. Trägt man bei „Einheit“ und „Faktor“ zum Beispiel lx und den Luxwert eines Luxmeters bei voller Helligkeit ein, erscheint die Größe in dieser Einheit (vor der Aufnahme einstellen, Belichtungsautomatik möglichst sperren).

**Bildanker gegen verrutschende Kamera.** Wackelt das Handy oder rutscht das Stativ, verschieben sich Zeiger, Ziffern und Marker im Bild. Man wählt einen ruhenden, kontrastreichen Punkt (Aufkleber, Gerätekante) und zieht ein Rechteck darum, am besten direkt nach dem Kalibrieren. Die App schiebt jedes Bild um die Ankerverschiebung zurück. Wird der Anker verdeckt, bleibt die letzte Korrektur bestehen und die App meldet „Anker verloren“.

> **Hinweis.** Auf der wackelnden Demo-Kamera sinkt der größte Ablesefehler der Zeigerspannung von etwa 0,3 V auf etwa 0,006 V. Mit echter Kamera ist der Anker nicht getestet.

### 5.6 Mikrofon: Frequenz und Pegel

![Oszilloskop und Spektrum des Demo-Tons](../public/anleitung-bilder/18-mikrofon.jpg)

Statt der Kamera kann das Mikrofon die Messgröße liefern, etwa bei Stimmgabel, Flöte, Resonanzrohr, Saite oder Schwebung. In Schritt 1 **Mikrofon** wählen (der Browser fragt nach der Erlaubnis); zum Üben gibt es den **Demo-Ton**.

- **Oszilloskop:** die Schwingung über der Zeit.
- **Spektrum:** Stärke über der Frequenz, logarithmisch von 20 Hz bis 5 kHz. Die helle senkrechte Linie markiert die erkannte Grundfrequenz.
- **Frequenz** in Hz: Grundton des lautesten Tons, auf etwa 0,2 Hz genau, mit Tonname (zum Beispiel A4 = 440 Hz) und Abweichung in Cent.
- **Pegel** in dB relativ zur Vollaussteuerung.

Echo-Unterdrückung, Rauschfilter und automatische Lautstärke sind bewusst ausgeschaltet, sonst würden sie die Messung verfälschen. Zeigt die App „kein Ton erkannt“, ist der Ton im Rauschen untergegangen: Mikrofon näher an die Quelle halten. Zwei Töne gleichzeitig erscheinen als schwankender Pegel, nicht als zwei Frequenzen.

> **Hinweis.** Mit einem echten Mikrofon wurde die Funktion nicht getestet, nur mit dem Demo-Ton und synthetischen Signalen. Eingangsempfindlichkeit und Rauschen hängen vom Gerät ab.

### 5.7 Schritt 3: Messen

![Schritt 3: Messrate, Aufnahme und Vorhersage](../public/anleitung-bilder/08-messen.jpg)

- **Messrate:** wie oft pro Sekunde ein Wert gelesen wird (Richtwerte in Anhang C).
- **Aufnahme starten** (live) oder **Video auswerten** (Videodatei, Demo). Die Leertaste startet und stoppt die Aufnahme.
- **Vorhersage:** Vor der Messung zeichnen die Schüler mit Maus oder Finger die erwartete Kurve. In der Auswertung liegt sie gepunktet über der Messung, dazu gibt es eine Rückmeldung mit Denkanstoß statt einer Note.
- **Reihe sichern** legt die aktuelle Messung beiseite, damit eine zweite aufgenommen und im Graphen verglichen werden kann.
- **Messwerte ansagen:** Ein Screenreader liest jeden neuen Wert vor (höchstens alle drei Sekunden).

Die Sitzung wird im Browser automatisch gespeichert.

### 5.8 Schritt 4: Auswertung

![Graph mit Messung, Vorhersage und Fit, darunter die Ergebnisbox](../public/anleitung-bilder/09-auswertung.jpg)

Auf großen Bildschirmen steht links der Graph, rechts stehen Fit, Parameterreihe (eingeklappt), Beschriftung und die Exportknöpfe, die beim Scrollen sichtbar bleiben. Die Klassenansicht liegt darunter. Auf dem Handy folgt alles untereinander.

1. **Achsen wählen.** x ist die Zeit oder ein anderes Messgerät; eine zweite y-Achse ist möglich. Dazu: logarithmische Achsen, Glätten (Median über 3 Werte), Zoom per Mausrad oder Pinch.
2. **Fitmodell wählen.** Gerade, Proportional, Zerfall mit Offset, Sättigung, Potenz, Sinus mit Offset, gedämpfter Sinus.
3. **Fitbereich wählen.** Im Graphen über den gewünschten Bereich ziehen, um nur einen Teil der Kurve zu fitten.
4. **Ergebnis lesen.** Parameter ± Unsicherheit (auf zwei gültige Stellen der Unsicherheit gerundet), R², χ² je Freiheitsgrad, Fitkurve und Residuen-Graph. Meldet die App „Nicht belastbar“, ist der Fit nicht sauber konvergiert: anderes Modell oder anderer Bereich.
5. **Werte korrigieren.** In der Wertetabelle lassen sich einzelne Werte von Hand ändern.

**Neue Größe.**

![Dialog Neue Größe mit Formel Gerät_1*Gerät_2](../public/anleitung-bilder/10-neue-groesse.jpg)

Art: Formel, Ableitung oder Integral nach der Zeit. Formeln nutzen die Gerätenamen mit Unterstrich statt Leerzeichen, zum Beispiel `Gerät_1*Gerät_2` (elektrische Leistung aus U und I). Erlaubt sind + − * / ^ ( ) sowie sqrt, ln, exp, sin, cos, abs und pi. Die Unsicherheit wird fortgepflanzt. Der Formelparser rechnet selbst und führt keinen Code aus.

**Parameterreihe: eine Größe variieren.** Für Versuche mit mehreren Durchgängen (andere Masse, andere Spannung, andere Länge): pro Durchgang den Parameter eintippen und den Messwert aus der Live-Ablesung (Mittel über rund zwei Sekunden, mit Unsicherheit) oder einen Fitparameter übernehmen. Die App schlägt Auftragungen vor, in denen der Zusammenhang zur Geraden wird (y², 1/y, √y, ln y über x, x², 1/x …, nach R² geordnet), zeichnet sie mit Fit und exportiert die Reihe als CSV oder XLSX.

---

## 6 Versuchsvorlagen

Eine Vorlage stellt Geräte, Achsen und Fitmodell für einen Standardversuch ein, zeigt den Ablauf und berechnet die gesuchte Größe samt Unsicherheit. Eingaben wie R, L, C (mit optionaler Unsicherheit in Prozent) fließen in die Fehlerfortpflanzung ein. Zu jedem Versuch gibt es eine eigene Seite unter `versuche/` mit Aufbau, Ablauf, Auswertung und Ergebnis. Die Tabelle aller 19 Vorlagen steht in Anhang A.

![Versuchsvorlage wählen und anwenden](../public/anleitung-bilder/11-vorlage-waehlen.jpg)

![Vorlage Ohmsches Gesetz mit Ergebnis](../public/anleitung-bilder/12-vorlage-ergebnis.jpg)

### 6.1 Die drei Auswertungsarten

| Art | Ablauf | Beispiele |
| --- | --- | --- |
| Zeitverlauf | Eine Aufnahme, Fit über der Zeit | Kondensator laden und entladen, Spule, Schwingkreis, Zerfall, Abkühlung, Stimmgabel, Wärmekapazität |
| Kanal über Kanal | Zwei Geräte gleichzeitig, eines über dem anderen | Ohmsches Gesetz (U über I), Hookesches Gesetz, Spulenfeld mit Hall-Sonde |
| Parameterreihe | Mehrere Durchgänge, je ein Wert | Federpendel, Fadenpendel, Fotoeffekt, Planck-Konstante mit LEDs, Resonanzrohr, Saite, Schallpegel über dem Abstand |

### 6.2 Literaturvergleich

Jedes Ergebnis mit Literatur-, Nenn- oder Theoriewert (zum Beispiel Thomson-Formel oder Nennwert eines Bauteils) wird beurteilt: „verträglich“ bis 2σ, sonst „nicht verträglich“ mit Hinweis auf mögliche systematische Fehler. Das Ergebnis steht auch im XLSX-Blatt „Ergebnis“. Bei Vorlagen mit mehreren Eingaben zeigt ein aufklappbares **Unsicherheitsbudget**, welche Eingabe (zum Beispiel R oder τ) wie viel der Gesamtunsicherheit ausmacht und wo sich eine genauere Messung lohnt.

> **Hinweis.** Die Themenbereiche der Vorlagen sind zur Orientierung genannt. Die Zuordnung zu Jahrgangsstufe und LehrplanPLUS bitte vor dem Einsatz prüfen; Messblick richtet sich nach der Produktbeschreibung vor allem an Physik 12 und 13, auch erhöhtes Anforderungsniveau.

---

## 7 Einsatz im Unterricht

### 7.1 Lehrerversuch mit Beamer

Die Klasse schaut zu, die Lehrkraft misst am Laptop. Vorteile: Der Versuch wird nicht „nebenbei“ vom Messgerät abgelesen, sondern die Messkurve entsteht vor den Augen der Klasse, und die Live-Zahl lässt sich gegen das Gerät halten. Mit **B** (Beamer-Modus) werden Live-Zahlen und Schrift groß und nur Messen und Graph bleiben stehen.

### 7.2 Schülerexperimente in Gruppen

Jede Gruppe filmt mit dem Handy oder Tablet, möglichst auf einem Stativ oder einem Stapel Bücher. Das Handy-Layout hält das Kamerabild oben und die Schritte in Daumenreichweite unten. Bewährt (als Vorschlag, noch nicht erprobt): Die Gruppe nimmt ein Video auf und wertet es danach an einem zweiten Gerät aus, damit das Stativ nicht angestoßen wird.

### 7.3 Bausteine für Stunden

| Baustein | Dauer (Vorschlag) | Inhalt |
| --- | --- | --- |
| Vorhersage | 3 bis 5 Minuten | Schüler zeichnen vor der Messung die erwartete Kurve (Schritt 3) und vergleichen danach |
| Kalibrierung als Schülerrolle | 5 Minuten | Ein Schüler klickt Drehpunkt und Skalenstriche, die Klasse prüft den Bogen |
| Messung mit Demo als Trockenlauf | 5 Minuten | Vor dem Versuch ablaufen lassen, damit die Bedienung sitzt |
| Fit und Fehlerdiskussion | 10 Minuten | Modell wählen, χ² und Residuen lesen: Streuen die Abweichungen zufällig? |
| Literaturvergleich | 5 Minuten | „Verträglich“ oder „nicht verträglich“: Woran könnte es liegen? (systematische Fehler, Instrumentenklasse) |
| Klassenansicht | 5 bis 10 Minuten | Gruppen zeigen QR-Codes, die Lehrkraft vergleicht |

> **Hinweis.** Diese Dauern sind Planungswerte aus der Bedienung abgeleitet, nicht aus Unterrichtserfahrung.

### 7.4 Aufgabe für die Klasse vorbereiten

Lehrkräfte können aus ihrem Aufbau eine Aufgabendatei speichern: Aufgabenstellung, Hinweise, die gewählte Versuchsvorlage mit Eingaben, die kalibrierten Geräte und optional ein ausgeblendetes Ergebnis. Schüler laden sie in Schritt 1, die Aufgabenkarte steht dann in jedem Schritt oben.

![Bereich Aufgabe in Schritt 1](../public/anleitung-bilder/19-aufgabe-vorbereiten.jpg)

![Aufgabenkarte am oberen Rand der App](../public/anleitung-bilder/20-aufgabe-schueler.jpg)

Ablauf für die Lehrkraft: Quelle und Geräte kalibrieren, Vorlage wählen, Eingaben ausfüllen, Aufgabe beschreiben, speichern, Datei verteilen (Schulserver, Mail, USB). „Ergebnis der Vorlage zunächst ausblenden“ lässt die Schüler selbst rechnen und das Ergebnis danach aufdecken. Die Datei enthält nur Text und wird beim Laden geprüft und gekürzt.

> **Stolperstein.** Die Kalibrierung gilt nur bei gleichem Kamerabild. Stehen die Geräte bei den Schülern anders, kalibrieren sie neu.

### 7.5 Ergebnisse der Klasse sammeln

Jede Gruppe öffnet in Schritt 4 unter „Klassenansicht“ ihren Gruppennamen und zeigt mit „QR-Code zeigen“ einen QR-Code auf dem Bildschirm. Geteilt wird das Ergebnis der Vorlage, sonst das Fitergebnis, sonst die Mittelwerte der Messgrößen. Die Lehrkraft tippt in ihrer App auf „Codes scannen“ und hält die Kamera nacheinander auf die Bildschirme. Die App zeigt alle Gruppen nebeneinander mit Mittelwert, Standardabweichung, Fehler des Mittelwerts und gewichtetem Mittelwert und nennt ab vier Gruppen Ausreißer.

Der Code enthält das Ergebnis selbst (Versuch, Gruppenname, Wert mit Unsicherheit), keine Messdaten. Nichts wird übertragen. Statt zu scannen kann man den Code kopieren und per Chat schicken. Die Option „Link“ im QR öffnet die App mit der normalen Handykamera, braucht dafür aber Internet.

> **Hinweis.** Die Klassenansicht wurde mit vorgetäuschter Kamera getestet (jsQR-Pfad), nicht mit echten Handykameras und nicht mit dem eingebauten BarcodeDetector.

### 7.6 Fachdidaktische Anknüpfung

Die folgenden Anknüpfungen sind Vorschläge der Handreichung, nicht Teil von Messblick selbst:

- **Messunsicherheit sichtbar machen.** Fehlerbalken, gewichteter Fit und das Unsicherheitsbudget machen die Frage „Wie genau ist das Ergebnis, und woran liegt es?“ zum Teil des Versuchs statt zur nachträglichen Rechnung.
- **Linearisieren.** Die Parameterreihe schlägt Auftragungen vor (T² über m, f über 1/L). Die Schüler sehen, warum man auftragen muss, was zur Geraden wird.
- **Modellkritik.** Der Residuen-Graph zeigt systematische Abweichungen: Passt das Modell, oder wurde nur ein Fit „gefunden“?
- **Vorhersage vor der Messung.** Die Rückmeldung nach der Vorhersage bietet einen Denkanstoß statt einer Note; sie eignet sich als Einstieg in ein Unterrichtsgespräch.

---

## 8 Export und Protokoll

![Beschriftung und Exportknöpfe](../public/anleitung-bilder/13-export.jpg)

| Format | Inhalt | Hinweis |
| --- | --- | --- |
| CSV | Messwerte | „Deutsches Excel“ nutzt Semikolon und Dezimalkomma, sonst international mit Komma und Punkt |
| XLSX | Eine Tabelle je Reihe, dazu Fit und Ergebnis | Eigenes Blatt für jede gesicherte Reihe |
| Graph (PNG) | Graph mit Titel, Namen, Datum und Ergebniszeilen | Helle Farben fürs Heft |
| Protokoll | Druckfertige A4-Seite | Siehe unten |

Über das Feld **Beschriftung** setzt man Versuchstitel und Namen für Graph und Protokoll.

### Protokoll

![Protokoll in der Druckansicht](../public/anleitung-bilder/14-protokoll.jpg)

Das Protokoll hat sieben Abschnitte: Fragestellung, Aufbau (mit Kamerabild), Durchführung, Messwerte, Auswertung (Graph, Fit, Ergebnis), Fehlerbetrachtung und Fazit. Die Textfelder bleiben bewusst leer, damit die Schüler selbst formulieren. Man beschriftet sie im geöffneten Protokoll und druckt dann oder speichert als PDF („Protokoll drucken“). Die Datei ist eigenständig, ohne Skripte und ohne externe Inhalte.

> **Tipp.** Das Protokoll ersetzt keine Bewertung: Die Textfelder bleiben absichtlich leer. Als Bewertungsgrundlage taugen Fragestellung, Fehlerbetrachtung und Fazit, die der Schüler selbst schreibt.

---

## 9 Ansichten und Zugänglichkeit: Beamer, Handy, Kontrast

### 9.1 Beamer-Modus

![Beamer-Modus mit großen Live-Zahlen](../public/anleitung-bilder/16-beamer.jpg)

Mit **B** oder dem Knopf „Beamer-Modus“: große Live-Zahlen, größere Schrift, nur Messen und Graph. Zum Beenden nochmals B. Lesbarkeit aus der letzten Reihe ist für diese Ansicht das Entwurfsziel, aber mit einem echten Beamer noch nicht geprüft.

### 9.2 Handy und Tablet

![Handy-Ansicht mit Kamerabild oben und Bedienfeldern darunter](../public/anleitung-bilder/15-handy.jpg)

Das Kamerabild bleibt oben, die Schritte liegen in Daumenreichweite unten. Der Graph und die Auswertung laufen einspaltig.

### 9.3 Darstellung

Oben rechts wählt man **Hell**, **Dunkel** oder **Hoher Kontrast**. Alle drei teilen dieselben Farbwerte, im dunklen Modus und im hohen Kontrast sind die Gerätefarben aufgehellt, damit sie lesbar bleiben.

### 9.4 Barrierefreiheit

![Graph mit Knöpfen zum Hören und Vorlesen und der Beschreibung in Worten](../public/anleitung-bilder/17-barrierefrei.jpg)

- **Beschreibung in Worten:** Anzahl der Messpunkte, Bereich, Höchst- und Tiefstwert mit Ort, Anfang und Ende, Form des Verlaufs und Fit-Ergebnis.
- **Graph hören:** Die Tonhöhe folgt dem Wert, der Verlauf läuft in sechs Sekunden ab.
- **Graph vorlesen:** liest die Beschreibung mit einer deutschen lokalen Stimme vor, falls vorhanden. Der Text soll das Gerät nicht verlassen.
- **Mit der Tastatur durch den Graphen:** Den Graphen mit Tab anwählen, dann mit den Pfeiltasten von Messpunkt zu Messpunkt; Umschalt springt zehn Punkte, Pos1 und Ende gehen zu Anfang und Ende. Jeder Punkt wird für Screenreader angesagt.
- Wichtige Zustände stehen immer auch als Text da, nicht nur als Farbe.

> **Hinweis.** Die Barrierefreiheit wurde über Tests der Bedienwege geprüft, nicht mit echten Screenreadern (NVDA, VoiceOver, TalkBack).

### 9.5 Kalibrierung speichern

Die Kalibrierung lässt sich als Datei speichern und wieder laden („Kalibrierung speichern“ in Schritt 2), zum Beispiel für denselben Aufbau in der nächsten Stunde.

---

## 10 Drei Arbeitsabläufe aus der Praxis

Die Abläufe sind Vorschläge zur Orientierung und noch nicht in der Klasse erprobt.

### 10.1 Lehrerversuch: Kondensator entladen

1. Vor der Stunde: Versuch aufbauen, Kamera aufs Stativ, Zeigerinstrument oder Multimeter frontal ins Bild. Mit der Demo einmal den Weg durchgehen.
2. Schritt 1: **Standardversuch**, Vorlage „Kondensator entladen“. Der Ablauf steht in der Karte.
3. Schritt 2: Gerät kalibrieren, Güteklasse und Messbereich eintragen. Live-Zahl gegen das Gerät halten.
4. Schritt 3: Messrate 5 bis 10 pro Sekunde. **Vorhersage** zeichnen lassen, dann Aufnahme starten und den Kondensator über R entladen.
5. Schritt 4: Das Modell „Zerfall mit Offset“ ist eingestellt. Widerstand R eintragen, dann zeigt die Vorlage τ und die Kapazität C = τ/R mit Unsicherheit. Vergleich mit dem Nennwert, Budget aufklappen: Was begrenzt die Genauigkeit?

### 10.2 Gruppenversuch: Fadenpendel mit Lichtschranke

1. Jede Gruppe stellt ein Pendel mit anderer Länge l auf, Handy auf Stativ, ruhiger Hintergrund, gleichmäßiges Licht.
2. In Schritt 2: unter „Weitere Werkzeuge“ eine schmale **Lichtschranke**-Zone in die Mitte der Pendelbahn ziehen.
3. In Schritt 3: hohe Messrate (30 pro Sekunde), mehrere Perioden aufnehmen.
4. Die Periodendauer in die **Parameterreihe** übernehmen, Länge eintippen, Durchgang für Durchgang wiederholen.
5. Die Auftragung T² über l liefert g mit Unsicherheit. Jede Gruppe zeigt ihren QR-Code, die Lehrkraft sammelt in der **Klassenansicht**.

### 10.3 Hausaufgabe oder Vertretungsstunde: Video auswerten

1. Lehrkraft oder Schüler filmen den Versuch (Zeigerinstrument oder Anzeige, ruhig, frontal).
2. In Schritt 1 **Videodatei** wählen, Zeit im Video einstellen, kalibrieren.
3. In Schritt 3 mit 30 pro Sekunde **Video auswerten**.
4. Protokoll drucken oder als PDF speichern und abgeben.

---

## 11 Fehlerbehebung

| Problem | Was hilft |
| --- | --- |
| Die Zahl oben stimmt nicht oder steht auf „unsicher“. | Skalenwerte und Punkte prüfen und nachziehen. Bei Digitalanzeigen die Schrift auf „LCD / Punktmatrix“ stellen oder Ziffern anlernen. Auf Unschärfe, Spiegelung und Kontrast achten (die App warnt). |
| Der Zeiger eines echten Messgeräts wird nicht verfolgt oder die Werte laufen falsch herum. | Ist der Drehpunkt nicht zu sehen, „Drehpunkt verdeckt“ ankreuzen und drei Skalenstriche anklicken. Im Hinweis prüfen, ob die Skala als kleiner oder größer als 180° erkannt wurde; sonst „Skala größer als 180°“ umschalten. Skalenstriche weit auseinander, frontal filmen, bei hellem Zeiger das Häkchen „Zeiger dunkel“ entfernen. |
| Der Wert springt um den Faktor 10. | Messbereich am Multimeter gewechselt: Einheit und Dezimalstellen in der Gerätekarte anpassen, in der Auswertung die markierte Stelle umrechnen. |
| Die Kamera startet nicht. | Der Browser braucht die Erlaubnis für die Kamera, und die Seite muss über HTTPS oder localhost laufen. Ausweg: das Video aufnehmen und als Videodatei öffnen. |
| Der Fit ist „nicht belastbar“. | Anderes Modell wählen, den Fitbereich einengen oder prüfen, ob genug Punkte vorhanden sind. Das Modell muss zur Kurve passen. |
| Der Marker geht verloren. | Mehr Kontrast, ruhige Kamera, weniger Bewegungsunschärfe (kürzere Belichtung, mehr Licht). Marker so wählen, dass er sich kaum dreht. |
| Die Lichtschranke findet keine Durchgänge. | Zone schmaler und genau auf die Bahn setzen, höhere Messrate wählen, für Kontrast zwischen Körper und Hintergrund sorgen. |
| Ein Video wertet sehr langsam aus. | Ab 10 Bildern pro Sekunde wird das Video abgespielt und je Bild abgetastet; bei 30 Bildern pro Sekunde dauert die Auswertung etwa so lange wie das Video. Niedrigere Messrate wählen, wenn der Verlauf es zulässt. |
| Nichts speichert mehr. | Der Browserspeicher ist voll oder gesperrt (zum Beispiel privates Fenster). Daten rechtzeitig als CSV oder XLSX exportieren. |
| Eine neue Version erscheint nicht. | Die App prüft bei jedem Start auf eine neue Version, sie erscheint nach einmal Neuladen. Wer noch eine ältere Version hat, braucht einmalig zwei Neuladevorgänge. Unten auf der Seite steht die Versionskennung. |

---

## 12 Datenschutz und Offlinebetrieb

- **Lokal.** Video, Bilder und Messwerte verlassen das Gerät nicht. Es gibt kein Konto und keinen Server. Die Klassenansicht überträgt nur den kurzen Ergebnis-Code, und das per QR-Bild ohne Server.
- **Keine Fremdressourcen.** Schriften und Skripte werden mitgeliefert, nichts wird von fremden Servern geladen. Einzige Ausnahme sind die Links „Impressum“ und „Datenschutz“ in der Fußzeile auf die eigene Seite schmidbauer.io; sie laden nichts nach, sondern öffnen erst beim Anklicken in einem neuen Tab.
- **Offline.** Nach dem ersten Besuch (einmal mit Netz) läuft die App ohne Netz, auch nach einem Neustart des Browsers, und lässt sich über das Browsermenü als App installieren. Gedacht für Physiksäle mit schwachem WLAN. Die Kamera braucht weiterhin HTTPS oder localhost; Videodatei und Demo gehen immer. Das Mikrofon braucht dieselbe sichere Adresse.
- **Speicherung.** Die Sitzung wird automatisch im Browser gespeichert. Auf geteilten Schulgeräten nach der Stunde die Daten löschen (Browserdaten der Seite) oder ein privates Fenster nutzen; im privaten Fenster speichert die App allerdings nicht (Kapitel 11).
- **Lizenz.** CC BY-NC 4.0, © 2026 Tobias Schmidbauer. Nutzen, kopieren und verändern ist auch im Unterricht erlaubt, aber nicht kommerziell und mit Namensnennung. In jeder Kopie oder Abwandlung muss „Tobias Schmidbauer“ mit der Lizenzangabe auf der Startseite stehen. Quellenangaben und Hinweise zu Bausteinen anderer Urheber stehen in `NOTICE.md`.

---

## 13 Annahmen, Lücken und offene Fragen

### Annahmen

- **Zielgruppe.** Lehrkräfte und Fachschaft Physik am bayerischen Gymnasium; die Handreichung unterstellt Messblick in Jahrgangsstufe 12 und 13, wie in der Produktbeschreibung genannt. Eine feinere Zuordnung zu Lehrplanabschnitten ist nicht geprüft.
- **Unterrichtsvorschläge.** Alle Stundenbausteine, Dauern und Arbeitsabläufe in Kapitel 7 und 10 sind fachdidaktische Vorschläge aus der Bedienlogik der App und noch nicht in der Klasse erprobt.
- **Stand der App.** Version 2.0 auf `main`; die Version davor liegt im Branch `v1.0`. Spätere Änderungen an der Oberfläche können Bilder und Beschriftungen überholen.
- **Bilder.** Alle Abbildungen stammen aus der eingebauten Anleitung und zeigen die Demo, kein echtes Experiment.
- **Browser.** Es wird ein aktueller Browser vorausgesetzt (Chrome, Edge, Firefox, Safari). Welche Browser genau getestet sind, steht nicht fest.

### Lücken

- **Echte Geräte.** Kamera, Mikrofon, Beamer und Screenreader wurden nur mit Demoquellen automatisch getestet. Die Ablesung wurde an zwei Handyvideos mit zwei Zeigerinstrumenten (Klasse 2,5) und einem Digitalmultimeter geprüft: Beim Zeiger lag die App höchstens 0,003 A neben der Gegenprobe (Klassentoleranz ±0,015 A), beim Multimeter waren 7 von 186 Werten Fehlablesungen (LCD-Nachbilder, verrutschtes Rechteck). Eine Prüfliste für den Unterricht steht in `docs/pruefliste-echte-geraete.md`.
- **Markerverfolgung.** Die Kamera muss ruhig stehen, der Marker darf sich nicht stark drehen oder verdecken. Linsenverzerrung und Bewegung auf die Kamera zu sind nicht korrigiert; der Maßstab gilt nur in der Ebene der beiden Punkte.
- **Lichtschranke.** Wechselndes Licht im Raum kann Durchgänge vortäuschen.
- **Zeigerinstrumente.** Schräge Aufnahmen und starke Spiegelungen bleiben eine Fehlerquelle. An einem echten Demo-Multimeter (30-V-Skala, Handyvideo) lag der Median-Fehler bei etwa 0,4 V mit drei Skalenstrichen und bei etwa 5 V mit einem Klick auf das sichtbare Zeigerende statt des verdeckten Drehpunkts (Befund in `docs/analyse/demo-multimeter.md`).
- **Andere Anzeigeschriften.** Buchstaben und Sonderzeichen liest der Zeichenvergleich nicht.

### Offene Fragen für die nächste Fassung

- Welche Geräte und Browser der Schule laufen in der Praxis (Prüfliste ausfüllen)?
- Welche der 19 Vorlagen sind in welcher Jahrgangsstufe sinnvoll, und passt die Zuordnung zum LehrplanPLUS?
- Reichen die Messraten und Faustregeln aus Anhang C für die Geräte der Schule?
- Welche Fehlablesungen treten an den Geräten der Schule auf, und welche Hinweise gehören in die nächste Fassung?
- Möchte die Fachschaft eigene Aufgabendateien als Sammlung pflegen?

---

## Anhang A: Alle Versuchsvorlagen auf einen Blick

Die Kennung steht in der Adresse der Versuchsseite (`versuche/<Kennung>/`) und im Link `#vorlage=<Kennung>`. „Art“ siehe Kapitel 6.1: Z = Zeitverlauf, K = Kanal über Kanal, P = Parameterreihe. Das Zeichen ♪ steht für Mikrofonversuche.

| Kennung | Versuch | Art | Themenbereich | Gesuchte Größe |
| --- | --- | --- | --- | --- |
| `kond-entladen` | Kondensator entladen | Z | Elektrisches Feld, Kondensator, Zeitkonstante | Zeitkonstante τ; Kapazität C = τ/R |
| `kond-laden` | Kondensator laden | Z | Elektrisches Feld, Kondensator, Zeitkonstante | Zeitkonstante τ; Kapazität C = τ/R |
| `spule` | Spule: Ausschaltvorgang | Z | Magnetisches Feld, Selbstinduktion, Induktivität | Zeitkonstante τ; Induktivität L = τ·R |
| `schwingkreis` | Elektromagnetischer Schwingkreis | Z | Schwingungen, Schwingkreis, Thomson-Formel | Periodendauer T = 2π/ω; Frequenz f = ω/2π; Abklingkonstante δ |
| `fotoeffekt` | Fotoeffekt: Planck-Konstante | P | Quantenphysik, Fotoeffekt, Einstein-Gleichung | Planck-Konstante h = e·a; Austrittsarbeit W = −e·b |
| `led-planck` | Planck-Konstante mit LEDs | P | Quantenphysik, Energie von Photonen | Planck-Konstante h = a·e/c |
| `federpendel` | Federpendel: Federkonstante | P | Mechanische Schwingungen, harmonische Schwingung | Federkonstante D = 4π²/a |
| `fadenpendel` | Fadenpendel: Fallbeschleunigung | P | Mechanische Schwingungen, Fadenpendel | Fallbeschleunigung g = 4π²/a |
| `resonanzrohr-offen` | Resonanzrohr (beidseitig offen): Schallgeschwindigkeit ♪ | P | Mechanische Wellen, Schall, stehende Wellen | Schallgeschwindigkeit c = 2·a |
| `resonanzrohr-geschlossen` | Resonanzrohr (einseitig geschlossen): Schallgeschwindigkeit ♪ | P | Mechanische Wellen, Schall, stehende Wellen | Schallgeschwindigkeit c = 4·a |
| `saite` | Schwingende Saite: Wellengeschwindigkeit ♪ | P | Mechanische Wellen, stehende Wellen auf einer Saite | Wellengeschwindigkeit c = 2·a |
| `stimmgabel` | Stimmgabel: Frequenz ♪ | Z | Schwingungen, Frequenz, Töne | Frequenz f; Drift |
| `schallpegel-abstand` | Schallpegel und Abstand ♪ | P | Schall, Abstandsgesetz, Schallpegel | Exponent n in I ∝ 1/rⁿ |
| `ohm` | Ohmsches Gesetz | K | Elektrizitätslehre, Stromstärke, Spannung, Widerstand | Widerstand R = U/I |
| `hooke` | Hookesches Gesetz: Federkonstante | K | Mechanik, Kraft, Federkraft, Hookesches Gesetz | Federkonstante D = F/s |
| `waermekapazitaet` | Spezifische Wärmekapazität (Tauchsieder) | Z | Wärmelehre, innere Energie, spezifische Wärmekapazität | Spezifische Wärmekapazität c = P/(m·a) |
| `spulenfeld` | Magnetfeld einer langen Spule (Hall-Sonde): Feldkonstante | K | Magnetisches Feld, Spule, magnetische Flussdichte, Hall-Sonde | Magnetische Feldkonstante μ₀ = a·l/N |
| `zerfall` | Radioaktiver Zerfall: Halbwertszeit | Z | Kernphysik, Zerfallsgesetz, Halbwertszeit | Halbwertszeit T½ = τ·ln 2; Nulleffekt C |
| `abkuehlung` | Abkühlkurve | Z | Wärmelehre, Temperatur, Abkühlung | Abkühlzeitkonstante τ; Umgebungstemperatur C |

---

## Anhang B: Checkliste vor der Stunde

Vor dem ersten Einsatz (einmalig)

- [ ] Seite über HTTPS öffnen, Cache leeren, einmal vollständig laden und prüfen, dass „Offline nutzbar“ in der Fußzeile erscheint.
- [ ] Handy-Rückkamera wird gewählt und zeigt ein Live-Bild (Android Chrome, iOS Safari).
- [ ] Zeigerinstrument kalibrieren und mit einer Handmessung vergleichen: Abweichung unter einem Skalenteil?
- [ ] Digitalmultimeter ablesen; bei schwachem LCD „Ziffern anlernen“ testen.
- [ ] Beamer-Modus aus der letzten Reihe prüfen.
- [ ] Export: CSV in Excel oder LibreOffice öffnen (Dezimalkomma, Umlaute), Protokoll drucken oder als PDF speichern.
- [ ] Flugmodus: App startet und misst mit der Demo.

Vor jeder Stunde

- [ ] Demo einmal durchlaufen lassen (zwei Minuten).
- [ ] Kamera auf Stativ oder fest aufgestützt, Gerät frontal, ohne Spiegelung.
- [ ] Skala oder Ziffern füllen mindestens ein Drittel der Bildhöhe.
- [ ] Kalibrierung gespeichert oder neu gesetzt; Bogen liegt auf der Skala.
- [ ] Güteklasse und Messbereich eingetragen.
- [ ] Messrate zum Versuch gewählt (Anhang C).
- [ ] Bei Mikrofon: Erlaubnis erteilt, Raum möglichst ruhig, Ton erkannt.
- [ ] Bei Lichtschranke oder Marker: gleichmäßiges Licht, Kamera ruhig, Kontrast stimmt.
- [ ] Aufgabendatei an die Klasse verteilt, falls genutzt.

Nach der Stunde

- [ ] Messreihen als CSV oder XLSX gesichert.
- [ ] Auf geteilten Geräten Browserdaten der Seite löschen.

---

## Anhang C: Kurzreferenz Messraten, Tasten und Fitmodelle

### Messraten

| Vorgang | Messrate |
| --- | --- |
| Videodatei mit bewegtem Zeiger oder Pendel | 30 pro Sekunde (Standard bei Videodateien) |
| Langsame Zeigerbewegung, Abkühlung | 1 bis 2 pro Sekunde |
| Entladekurven, Pendel mit mehreren Sekunden Periode | 5 bis 10 pro Sekunde |
| Marker verfolgen, schnelle Vorgänge | 25 bis 30 pro Sekunde |
| Lichtschranke bei kurzen Durchgängen | 30 bis 60 pro Sekunde (Video) |
| Schwingkreis | mindestens 10 Punkte je Periode |

### Tastenkürzel

| Taste | Wirkung |
| --- | --- |
| 1 bis 4 | Schritt wechseln |
| Leertaste | Aufnahme starten und beenden (Schritt 3) |
| Esc | Kalibrierung, Auswahl oder Auswertung abbrechen |
| Pfeiltasten | Gewählten Kalibrierpunkt um 1 Bildpunkt verschieben (Umschalt = 5) |
| Strg+Z | Letzte Kalibrieränderung zurücknehmen |
| B | Beamer-Modus an und aus |
| ? | Tastenkürzel anzeigen |

### Fitmodelle

| Modell | Wofür |
| --- | --- |
| Gerade | Lineare Zusammenhänge, Steigung und Achsenabschnitt |
| Proportional | Ursprungsgerade (Ohm, Hooke, Spulenfeld) |
| Zerfall mit Offset | Entladung, Abkühlung, Zerfall |
| Sättigung | Laden eines Kondensators |
| Potenz | Potenzgesetze |
| Sinus mit Offset | Pendel, Stimmgabel, Demo-Ton |
| Gedämpfter Sinus | Schwingkreis |

### Fehlerarten für die Unsicherheit

| Art | Wann |
| --- | --- |
| Güteklasse mit Messbereich | Zeigerinstrument: σ = Klasse · Endwert / 100 |
| Ziffernschritte | Digitalanzeige: Unsicherheit aus der letzten Stelle |
| Fester Wert | Herstellerangabe oder eigene Schätzung |
| Zählrate (√N) | Zählungen mit Poisson-Statistik (radioaktiver Zerfall) |

---

## Anhang D: Hinweise für Fachschaft und Schul-IT

### Betrieb

- **Statische Seite.** Messblick ist eine statische Webseite (Vite und TypeScript), die auf GitHub Pages veröffentlicht wird: `https://tjrschmidbauer.github.io/Messblick/`. Es gibt keinen Server, keine Datenbank und kein Konto.
- **Eigener Server.** Die Seite lässt sich als Ordner (`npm run build`, Ergebnis in `dist/`) auf einem Schulserver bereitstellen. Wichtig: HTTPS, sonst geben die Browser Kamera und Mikrofon nicht frei. Bei eigener Adresse beim Bauen die Umgebungsvariable `SITE_URL` setzen.
- **Netz.** Nach dem ersten Laden ist kein Netz nötig. Freigaben in der Firewall: nur die eigene Seite (und optional schmidbauer.io für Impressum und Datenschutz).
- **Updates.** Der Service Worker holt die Startseite online zuerst vom Netz und sucht bei jedem Start nach einer neuen Version; auf Schulgeräten mit zurückgesetztem Browserprofil lädt die App danach wieder einmal vollständig.

### Datenschutz

- Keine Konten, keine Übertragung von Video, Bildern, Ton oder Messwerten.
- Gespeichert wird lokal im Browser: die Sitzung, die Kalibrierung, angelernte Ziffern.
- Keine Cookies von Dritten, keine fremden Schriften oder Skripte. Das hat der E2E-Test `tests/e2e-demo.mjs` geprüft (keine externe Anfrage).
- Die Datenschutzerklärung der Betreiberseite schmidbauer.io gilt nur für deren Seite, nicht für die App.

> **Hinweis.** Die datenschutzrechtliche Bewertung für die eigene Schule (zum Beispiel Einwilligung bei Filmen von Personen, Aufbewahrung von Schülerprotokollen) ist Sache der Schule. Diese Handreichung ist keine Rechtsberatung. Auf den Aufnahmen sollten nur Geräte zu sehen sein, keine Personen.

### Technik und Anforderungen

- **Browser.** Aktueller Browser mit Kamera- und Mikrofon-Zugriff (getUserMedia). Die Videoauswertung nutzt, wo vorhanden, requestVideoFrameCallback; ältere Browser springen Bild für Bild und werten langsamer aus.
- **Leistung.** Die Auswertung rechnet im Browser; die Markersuche braucht etwa 1,4 ms je Bild bei 640 × 360. Auf sehr alten Tablets kann die Live-Anzeige langsamer werden; dann Video aufnehmen und danach auswerten.
- **Kamera.** Stativ oder Halterung; Handy mit Rückkamera ist ausreichend.
- **Tests im Repository.** `npm test` (Unit-Tests), `tests/e2e-*.mjs` (Playwright mit Demoquellen), `tests/e2e-offline.mjs` (Offline). Sie ersetzen keinen Test mit echten Geräten.

### Rückmeldung

Probleme bitte als Issue im Repository melden, mit Gerät, Browser, Schritten und möglichst Screenshot: <https://github.com/TJRSchmidbauer/Messblick>.

---

*Messblick ist von Tobias Schmidbauer (schmidbauer.io) unter CC BY-NC 4.0. Diese Handreichung wurde KI-gestützt erstellt.*
