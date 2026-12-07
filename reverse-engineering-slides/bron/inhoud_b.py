"""Slides deel B: bescherming, praktijk GTA VI, gereedschap, praktijk Adobe (vereenvoudigde versie)."""
from helpers import *

B = []

# ------------ deel 4: bescherming ------------
B.append(divider('div-verdediging', 'Deel 4', 'Kan je je software beschermen?', 'Wat helpt, tegen wie, en waarom nooit volledig?',
"""Deel vier. Als iedereen je programma kan teruglezen, wat kan je dan doen om het te beschermen? En waarom lukt dat nooit helemaal?""",
["Wat helpt, tegen wie, en waarom nooit volledig?",
 "→ Tegen wie?"]))

B.append(slide('kb-dreiging', 'Eerst: tegen wie verdedig je?',
    row(card('Nieuwsgierige', 'Opent je app met een gratis tool en heeft een **uur** tijd.', size=34),
        card('Concurrent of cracker', 'Heeft **dagen** tijd, ervaring en goede tools.', size=34),
        card('Gemotiveerd team', '**Maanden** tijd, geld, en tegenwoordig ook AI.', size=34), gap=32, align='stretch')
    + spacer()
    + p('Het realistische doel: **kosten verhogen en tijd winnen**. "Onmogelijk maken" lukt niet.', 38)
    + p('Een verdediging zonder **threat model** is weggegooid geld.', 38, ROOD)
    + spacer(),
"""Voor je iets beschermt, stel je één vraag: tegen wie? Dat noemen we een threat model.

Kijk naar de drie soorten aanvallers. Een nieuwsgierige gebruiker opent je app met een gratis tool en geeft het na een uur op. Een concurrent of een cracker heeft dagen tijd, ervaring en goede tools. En een gemotiveerd team heeft maanden, geld, en tegenwoordig ook AI.

Tegen de eerste helpt bijna alles. Tegen de laatste helpt niets volledig. Het realistische doel is dus niet om reverse engineering onmogelijk te maken. Het doel is de kosten verhogen en tijd winnen.

Hoeveel tijd, en wat die tijd waard is, zien we zo bij Denuvo. Onthoud intussen de rode zin: een verdediging zonder threat model is weggegooid geld.""",
["Threat model: nieuwsgierige (uur), cracker (dagen), team (maanden + AI)",
 "Doel: kosten verhogen en tijd winnen, niet onmogelijk maken",
 "Examen: waarom eerst een threat model",
 "→ Wat kan je doen?"], kern=True))

B.append(slide('kb-technieken', 'Wat kan je doen?',
    tabel(['Techniek', 'Wat doet het?', 'Helpt tegen', 'Prijs'],
          [['**Strippen**, minificeren', 'Namen weghalen', 'Snel meelezen', 'Bijna niets: altijd doen'],
           ['**Native compileren**', 'Geen bytecode meer leveren (bv. C# NativeAOT)', 'Bytecode-decompilers', 'Grotere bestanden'],
           ['**Teksten versleutelen**', 'Pas ontsleutelen bij gebruik', 'Zoeken naar teksten', 'Niet tegen een debugger'],
           ['**Obfuscation**', 'Code bewust onleesbaar maken, met hetzelfde gedrag', 'Begrijpen', 'Trager, moeilijker te debuggen'],
           ['**Virtualisatie**', 'Code omzetten naar een **eigen geheime instructieset** met een eigen interpreter', 'Bijna alle tools', 'Veel trager (Denuvo)']], [22, 38, 20, 20], 29)
    + p('Allemaal hetzelfde idee: het **gedrag blijft**, enkel het **lezen** wordt duurder.', 34, ROOD),
"""Wat kan je dan doen? De tabel gaat van goedkoop naar duur.

Strippen en minificeren haalt de namen weg. Dat kost bijna niets en hoort bij elke release.

Native compileren betekent: je levert geen bytecode met namen meer, maar machinecode. Voor C# kan dat met NativeAOT. Zo spring je op de ladder van niveau één naar niveau vier.

Teksten versleutelen: de code AP-2026 staat dan niet meer leesbaar in het bestand, maar wordt pas ontsleuteld op het moment dat het programma ze nodig heeft. Met een debugger zie je ze dan alsnog verschijnen. Dat zagen we in deel twee: wie het programma draait, heeft ook de sleutel.

Obfuscation maakt code bewust onleesbaar, met hetzelfde gedrag. De structuur wordt bijvoorbeeld door elkaar gehaald tot één grote lus die van stukje naar stukje springt.

En het zwaarste middel is virtualisatie. Je code wordt omgezet naar een eigen, geheime instructieset, en er zit een interpreter mee in je programma die die instructies uitvoert. Een aanvaller moet dan eerst die geheime processor begrijpen. Dat is wat Denuvo doet. De prijs: alles wordt trager.

Wat hebben ze allemaal gemeen? Het gedrag blijft, want het programma moet nog werken. Enkel het lezen wordt duurder.""",
["Strippen/minificeren: altijd, bijna gratis",
 "Native compileren: van niveau 1 naar 4",
 "Teksten versleutelen: helpt niet tegen een debugger",
 "Obfuscation: onleesbaar, zelfde gedrag",
 "Virtualisatie: eigen geheime instructieset (Denuvo), traag",
 "Examen: obfuscation en virtualisatie uitleggen",
 "→ Anti-debugging: de app kijkt terug"], kern=True))

B.append(slide('kb-antidebug', 'Anti-debugging: de app kijkt terug',
    tabel(['De app vraagt zich af...', 'Hoe controleert ze dat?', 'Hoe omzeil je het?'],
          [['Hangt er een **debugger** aan mij?', 'Het besturingssysteem vragen (Windows: `IsDebuggerPresent`), of meten of code verdacht **traag** loopt', 'De controle wegpatchen, of met Frida laten antwoorden: "nee"'],
           ['Is mijn code **aangepast**?', 'Een controlegetal (checksum) van de eigen code berekenen', 'Ook die controle wegpatchen'],
           ['Draai ik op een **geroote** telefoon of in een emulator?', 'Zoeken naar typische bestanden en apps', 'De zoektocht laten mislukken'],
           ['Ben ik een **echte** app op een echt toestel?', '**Play Integrity** (Android), **App Attest** (iOS): Google of Apple tekent een verklaring, je **server** controleert ze', 'Veel moeilijker te vervalsen, want de controle gebeurt op de server. Niet onmogelijk']], [27, 41, 32], 27)
    + row(rood('Het patroon', 'Elke controle **op het toestel** is zelf code, en code kan je lezen en aanpassen. Je koopt tijd.', size=29),
          card('De keerzijde', 'Echte gebruikers met een geroote telefoon worden ook geweigerd. En malware gebruikt dezelfde trucs om analisten te ontwijken.', size=29), gap=28, align='stretch'),
"""Er is nog een familie van technieken die je vaak tegenkomt: anti-debugging. De app kijkt terug naar wie er meekijkt.

De tabel toont vier vragen die een app zich kan stellen.

Eén: hangt er een debugger aan mij? Dat kan je gewoon aan het besturingssysteem vragen. Op Windows bestaat daar zelfs een functie voor, IsDebuggerPresent. Of de app meet de tijd: wie stap voor stap door de code loopt met een debugger, is veel trager dan normaal.

Twee: is mijn code aangepast? De app berekent een controlegetal van haar eigen code, een checksum, en vergelijkt dat met de verwachte waarde. Heeft iemand een controle weggepatcht, dan klopt het getal niet meer.

Drie: draai ik op een geroote telefoon of in een emulator? Bankapps doen dat vaak. Ze zoeken naar typische bestanden en apps die op zo'n toestel staan.

Hoe omzeil je dat? Kijk naar de rechterkolom. Elke controle is zelf ook gewoon code. Je zoekt ze op, en je patcht ze weg. Of je gebruikt Frida om de functie te onderscheppen en altijd te laten antwoorden: nee, er hangt geen debugger aan.

De vierde rij is anders. Met Play Integrity op Android en App Attest op iOS vraagt de app aan Google of Apple een ondertekende verklaring: dit is de echte app, op een echt toestel. En die verklaring controleert je server, niet de app zelf. Dat is veel moeilijker te vervalsen, net omdat de beslissing op de server valt. Onmogelijk is het niet, maar het is een veel sterkere drempel.

Het patroon staat linksonder: elke controle op het toestel is code, en code kan je lezen en aanpassen. Je koopt tijd, zoals bij alle bescherming.

En rechtsonder de keerzijde. Gebruikers met een geroote telefoon, die niets verkeerds doen, worden ook geweigerd. En malware gebruikt precies dezelfde trucs, om analisten en hun virtuele machines te ontwijken.""",
["Debugger? (IsDebuggerPresent, timing) · code aangepast? (checksum) · root/emulator?",
 "Omzeilen: controle wegpatchen of met Frida laten liegen",
 "Play Integrity / App Attest: verklaring van Google/Apple, server controleert: veel sterker",
 "Patroon: controle op het toestel = code = aanpasbaar; koopt tijd",
 "Keerzijde: echte gebruikers geweigerd; malware gebruikt dezelfde trucs",
 "Examen: twee anti-debugtechnieken en waarom ze geen garantie zijn",
 "→ Case: wat levert dat op?"], kern=True))

B.append(slide('case-denuvo', 'Denuvo: wat koopt kopieerbeveiliging?',
    row(groot_getal('± 20%', 'minder omzet voor een game als Denuvo **meteen** gekraakt wordt', size=100),
        groot_getal('≈ 0', 'omzetverlies als Denuvo **12 weken** standhoudt', size=100), gap=40)
    + row(card('Het onderzoek', 'Volckmann (2025): 86 Steam-games, omzet geschat via reviews en spelers. Conclusie: na drie maanden heeft Denuvo **weinig zin** meer.', size=30),
          card('De prijs', 'Spellen worden trager: *Resident Evil Village* haperde, de **gekraakte** versie niet (2021). Veel studio\'s halen Denuvo er later uit.', size=30), gap=28, align='stretch')
    + p('Threat model met cijfers: de verdediger **koopt tijd**, en weet nu hoeveel die waard is.', 34, ROOD),
"""Denuvo is de bekendste kopieerbeveiliging voor pc-games. Het combineert virtualisatie met controles of er met de game geknoeid is, zoals we net zagen. En toch wordt het altijd gekraakt. Heeft het dan zin?

Een econoom, Volckmann, onderzocht dat voor 86 games op Steam. De omzet werd geschat via het aantal reviews en spelers. Het resultaat staat bovenaan. Wordt Denuvo meteen gekraakt, dan verliest een game ongeveer twintig procent van zijn totale omzet. Houdt het twaalf weken stand, dan is er bijna geen verlies meer. Wie wou betalen, heeft dan al gekocht. De conclusie: na drie maanden heeft Denuvo weinig zin meer. Een kanttekening: de studie zit achter een betaalmuur, dus deze cijfers komen uit de samenvatting en uit de pers.

En er is een prijs. Bij Resident Evil Village haperde de beschermde versie, terwijl de gekraakte versie vlot liep. Daarom halen veel studio's Denuvo er na een tijd weer uit.

Dit is een threat model met cijfers. Je koopt tijd, en je weet nu ook hoeveel die tijd waard is.""",
["Meteen gekraakt: ± 20% minder omzet; 12 weken standgehouden: ≈ 0",
 "Volckmann 2025: 86 Steam-games; na 3 maanden weinig zin",
 "Prijs: trager (Resident Evil Village); vaak later verwijderd",
 "Bescherming koopt tijd",
 "→ Waarom nooit volledig?"],
    bron='W. Volckmann II, Entertainment Computing 52 (2025); heise; Digital Foundry', case='Games'))

B.append(slide('kb-mate', 'Het fundamentele probleem',
    p('De processor moet de code kunnen uitvoeren. **Wat de processor kan lezen, kan de eigenaar van de processor ook lezen.**', 38)
    + tabel(['Verdediger', 'Aanvaller'],
            [['Moet **alles** beschermen', 'Heeft **één gat** nodig'],
             ['Moet het goed doen **vóór** de release', 'Heeft daarna **onbeperkt** tijd'],
             ['Mag de gebruiker niet storen', 'Mag traag en omslachtig werken'],
             ['De controles maken **elke** start trager', 'Kraakt **één keer**, daarna gebruikt **iedereen** de crack']], [50, 50], 33)
    + p('Wiskundigen bewezen in 2001: **perfecte obfuscation bestaat niet** in het algemeen.', 33, ROOD),
"""Waarom lukt bescherming nooit volledig? Omdat de processor de code moet kunnen uitvoeren. En wat de processor kan lezen, kan de eigenaar van de computer ook lezen. Die bezit het slot, de sleutel én de werkplaats.

Daarbovenop is de strijd oneerlijk verdeeld. Kijk naar de tabel. De verdediger moet alles beschermen, de aanvaller heeft één gat nodig. De verdediger moet het goed doen vóór de release, de aanvaller heeft daarna alle tijd van de wereld. De verdediger mag de gebruiker niet storen, de aanvaller mag zo traag en omslachtig werken als nodig. En de verdediger betaalt de prijs bij elke start van het programma, terwijl de aanvaller één keer kraakt en het resultaat deelt.

Er is ook een wiskundig antwoord. In 2001 bewees een groep onderzoekers dat perfecte obfuscation in het algemeen niet kan bestaan. Dat wil niet zeggen dat alles makkelijk te kraken is. Wel dat er geen methode bestaat die elk programma perfect kan verbergen.""",
["Wat de processor leest, kan de eigenaar ook lezen",
 "Asymmetrie: alles vs één gat; vooraf vs onbeperkt; elke start trager vs één crack voor iedereen",
 "2001: perfecte obfuscation bestaat niet in het algemeen",
 "Examen: de asymmetrie uitleggen",
 "→ Wat werkt dan wel? Een case uit games"], kern=True, bron='B. Barak e.a., CRYPTO 2001'))

B.append(slide('case-client', 'Never trust the client',
    row(rood('The Division (2016)', 'De game op je pc meldde zelf zijn positie en gezondheid aan de server. Cheaters **teleporteerden** en werden **onsterfelijk**.', size=31),
        rood('bnetd (2002)', 'Een nagebouwde Battle.net-server antwoordde "**okay**" op elke licentiecode. De game geloofde het.', size=31),
        groen('Valorant (2020)', 'De server stuurt **geen posities** van vijanden die je niet kan zien. Een cheat om door muren te kijken heeft niets te lezen.', size=31), gap=28, align='stretch')
    + spacer()
    + p('Wat de client **weet**, weet de cheater. Wat de client **beslist**, beslist de cheater.', 40, ROOD)
    + spacer(),
"""Wat werkt dan wel? Daarvoor kijken we naar games.

In The Division, uit 2016, meldde de game op je eigen pc zelf aan de server waar je stond en hoeveel gezondheid je had. En de server geloofde dat. Cheaters pasten die waarden gewoon aan, en konden zo teleporteren of werden onsterfelijk.

In 2002 bouwden fans een eigen versie van de Battle.net-server van Blizzard: bnetd. Die antwoordde gewoon okay op elke licentiecode. En de game geloofde dat ook.

Valorant draait het om. De server stuurt je computer geen posities door van vijanden die je toch niet kan zien. Een cheat om door muren te kijken heeft dan niets om te lezen. Dat kost wel extra rekenwerk op de server.

De les staat onderaan. Wat de client weet, weet de cheater. Wat de client beslist, beslist de cheater. Belangrijke beslissingen horen dus op de server.""",
["The Division: client meldde zelf positie en gezondheid → teleporteren",
 "bnetd: nagebouwde server zegt 'okay' op elke code",
 "Valorant: server stuurt geen onzichtbare vijanden",
 "Wat de client weet/beslist, weet/beslist de cheater",
 "→ Wat doe je dus in de praktijk?"],
    bron='Game Developer (27/04/2016); Riot Games tech blog (14/04/2020); Davidson v. Jung (8th Cir. 2005)', case='Games'))

B.append(slide('kb-praktijk', 'Wat doe je in de praktijk?',
    ul(['**Geen geheimen in de app**: geen API-sleutels, wachtwoorden of kortingscodes',
        '**Beslis op de server**: prijzen, rechten, licenties',
        '**Strip** je releases; lever geen debugbestanden of source maps mee',
        'Maak alles **herroepbaar**: korte tokens, een sleutel per gebruiker',
        'Pas dan **obfuscation**, enkel waar het de moeite is, en meet wat het kost'], size=38, ordered=True)
    + spacer()
    + rood('Ons voorbeeld', 'De kortingscode hoort niet **beter verstopt** te worden. Ze hoort **niet in de app**: de server controleert ze.', size=34, flex='none'),
"""Wat doe je dan in de praktijk? Vijf stappen, in deze volgorde.

Eén: zet geen geheimen in de app. Geen API-sleutels, geen wachtwoorden, geen kortingscodes. Alles wat je levert, kan gelezen worden.

Twee: beslis op de server. Prijzen, rechten en licenties controleer je daar, niet in de app.

Drie: strip je releases, en lever geen debugbestanden of source maps mee. Denk aan Diablo.

Vier: maak alles herroepbaar. Lekt er toch een sleutel, dan moet je die kunnen intrekken. Werk dus met tokens die snel vervallen, en met een aparte sleutel per gebruiker.

En pas dan, als vijfde stap, obfuscation. Enkel op het kleine deel dat het waard is, en meet wat het kost.

Wat betekent dat voor ons voorbeeld? De kortingscode moet niet beter verstopt worden. Ze hoort gewoon niet in de app. De app stuurt de code naar de server, en de server beslist of ze klopt.""",
["1 geen geheimen in de app · 2 server beslist · 3 strippen · 4 herroepbaar · 5 dan pas obfuscation",
 "Kortingscode: niet verstoppen, maar op de server controleren",
 "Examen: de volgorde motiveren",
 "→ Praktijk: web- en mobiele apps"], kern=True))

# ------------ praktijk: web- en mobiele apps ------------
B.append(divider('div-web', 'Praktijk', 'Web- en mobiele apps: wat lever je eigenlijk?', 'Waar je zelf het eerst met reverse engineering te maken krijgt',
"""Tot nu toe ging het vaak over machinecode: C, Rust, games. Maar de meesten van jullie gaan webapps en mobiele apps bouwen. En net daar is reverse engineering het makkelijkst.

In dit praktijkblok bekijken we vier dingen. Wat ziet iemand van je webapp in de browser? Wat zit er in een mobiele app? Waarom is je API eigenlijk publiek? En hoe vaak gaat het in het echt mis met sleutels in apps?""",
["Jullie bouwen web- en mobiele apps: daar is RE het makkelijkst",
 "Webapp in de browser, mobiele app, de API, sleutels in apps",
 "→ Een webapp in de DevTools"]))

B.append(slide('kb-web', 'Een webapp: je levert de broncode mee',
    row(col(lijstkaart('Wat zie je in de DevTools (F12)?',
                       ['**Sources**: al je JavaScript. De knop `{}` maakt geminificeerde code weer leesbaar',
                        'Een **source map** meegeleverd? Dan zie je de **originele bestanden**, met namen en commentaar',
                        '**Network**: elke API-aanroep, met adressen, parameters en tokens',
                        '**Application**: cookies en localStorage, alles wat de app bewaart'], 'blauw', 29), flex='1.1'),
        col(code('''// main.4f2a9c.js, zoals de browser het krijgt
function k(e,t){let n=0;e.p>100&&(n+=10);
t==="AP-2026"&&(n+=25);return n}''', 'ts', 24),
            rood('Minificeren is geen bescherming', 'De namen worden korter, maar de **logica** en de **teksten** blijven. Niveau 2 op de ladder.', size=28),
            card('Source maps in productie?', 'Create React App maakte ze standaard mee aan, Vite en Next.js niet. **Controleer je build.**', size=28)), gap=40, align='stretch'),
"""Begin bij een webapp. Wat ziet iemand daarvan? Alles. Druk in je browser op F12 en je opent de DevTools: de handigste reverse-engineeringtool die er bestaat, en iedereen heeft hem al.

Links zie je de vier tabbladen die tellen. In Sources staat al je JavaScript. Die is meestal geminificeerd, maar met de knop met de accolades maak je ze meteen weer netjes leesbaar.

Heb je een source map meegeleverd, dan is het nog makkelijker. Een source map is een bestand dat de geminificeerde code terugkoppelt aan je originele bestanden. Handig om te debuggen, maar staat ze online, dan ziet iedereen je originele broncode, met je namen en zelfs je commentaar.

In Network zie je elke aanroep naar je API: welke adressen, welke parameters, welke tokens. En in Application zie je wat de app bewaart in cookies en localStorage.

Rechts ons kortingsvoorbeeld, zoals het in een geminificeerde bundel zou staan. De functie heet k, de klant heet e. Maar de logica staat er nog: meer dan honderd punten geeft tien. En de geheime code staat er letterlijk. Minificeren maakt je bestand kleiner, het beschermt niets. Het is niveau twee op de ladder.

En een praktische tip. Of je source maps online komen, hangt af van je build-tool. Create React App maakte ze standaard mee aan in productie. Vite en Next.js doen dat standaard niet. Kijk dus na wat jouw build doet, en wat er echt op je server staat.""",
["DevTools (F12) = gratis RE-tool die iedereen heeft",
 "Sources (+ {} pretty print), source maps = originele broncode, Network, Application",
 "Minified: korte namen, logica en teksten blijven (niveau 2)",
 "Source maps: CRA standaard aan; Vite, Next.js standaard uit: controleer je build",
 "Examen: wat ziet een bezoeker van je webapp?",
 "→ En een mobiele app?"], kern=True))

B.append(slide('kb-mobiel', 'Een mobiele app: een zip-bestand vol code',
    tabel(['Gebouwd met', 'Wat zit er in de app?', 'Hoe leesbaar?'],
          [['**Kotlin / Java** (Android)', '`classes.dex`: bytecode', 'Niveau 1 à 2: JADX geeft bijna de broncode, R8 verkort de namen'],
           ['**React Native**', 'Een JavaScript-bundel, tegenwoordig vaak als Hermes-bytecode', 'Niveau 2: de logica en de teksten blijven'],
           ['**Flutter**', '`libapp.so`: Dart, gecompileerd naar machinecode', 'Niveau 3 à 4: moeilijker, maar de teksten blijven leesbaar'],
           ['**Swift** (iOS)', 'Machinecode, door de App Store versleuteld', 'Niveau 3: op een gejailbreakt toestel te ontsleutelen, en Swift bewaart veel namen']], [20, 38, 42], 28)
    + row(card('Altijd erbij', '`AndroidManifest.xml` of `Info.plist`: de rechten van de app en vaak de adressen van servers. Plus alle **resources**: teksten, afbeeldingen, configuratiebestanden.', size=28),
          rood('Probeer het zelf', 'Een APK is gewoon een **zip**. Hernoem hem naar `.zip` en open hem. Wat je meelevert, kan iedereen uitpakken.', size=28), gap=28, align='stretch'),
"""Dan mobiele apps. Een Android-app, een APK, is eigenlijk gewoon een zip-bestand. Hernoem hem naar punt zip en je kan hem openen. Een iPhone-app, een IPA, is dat ook.

Wat je erin vindt, hangt af van hoe de app gebouwd is. Kijk naar de tabel.

Een gewone Android-app in Kotlin of Java bevat classes.dex: bytecode, net als Java. Met JADX krijg je bijna de originele broncode terug. Niveau één op de ladder. Zet je R8 aan, de optimizer van Android, dan worden de namen korter, en zit je op niveau twee.

Een React Native-app bevat een JavaScript-bundel. Tegenwoordig is die vaak omgezet naar bytecode voor Hermes, de JavaScript-motor van React Native. Maar de logica en de teksten blijven: niveau twee.

Flutter compileert Dart naar echte machinecode, in een bestand libapp.so. Dat is een stuk moeilijker, niveau drie à vier. Maar de teksten blijven leesbaar.

En een iOS-app in Swift is machinecode, die de App Store bovendien versleutelt. Klinkt veilig, maar op een gejailbreakt toestel haal je de ontsleutelde versie gewoon uit het geheugen. Denk aan de slide over versleuteling: wie het programma draait, heeft de sleutel. En Swift bewaart veel namen, zoals we op de ladder zagen.

Onderaan: bij elke app zit ook een manifest, met de rechten die de app vraagt en vaak de adressen van de servers. En alle resources: teksten, afbeeldingen en configuratiebestanden. Daar vind je verrassend vaak sleutels in. Daarover zo meer.""",
["APK en IPA = zip-bestanden",
 "Kotlin/Java: dex-bytecode, JADX (niveau 1–2, R8 verkort namen)",
 "React Native: JS-bundel / Hermes-bytecode (niveau 2)",
 "Flutter: libapp.so, machinecode (niveau 3–4), teksten leesbaar",
 "Swift: versleuteld door App Store, maar ontsleuteld in het geheugen; veel namen",
 "Manifest + resources: rechten, serveradressen, configuratie",
 "→ De API achter je app"], kern=True))

B.append(slide('kb-api', 'Je API is publiek, ook als je ze niet documenteert',
    flow(card('Je app', 'Stuurt verzoeken naar je server', size=28),
         card('Een proxy op een laptop', '**mitmproxy** of **HTTP Toolkit** toont elk verzoek en elk antwoord', size=28),
         card('Je server', 'Ziet niet of een verzoek van **jouw** app komt', size=28))
    + row(col(code('''GET /api/bestellingen/1042
Authorization: Bearer eyJhbGciOi...

# zelfde token, ander nummer:
GET /api/bestellingen/1043''', 'http', 26), flex='1'),
          col(rood('Broken Object Level Authorization', 'Zie je nu de bestelling van iemand anders? Dan controleert de server niet **van wie** het object is. Nummer 1 in de OWASP API Security Top 10 (2023).', size=28),
              card('Certificate pinning', 'De app vertrouwt enkel het certificaat van jouw server, zodat een proxy niet kan meekijken. Met **Frida** zet je dat uit: het koopt tijd.', size=28), flex='1'), gap=32, align='stretch'),
"""En dan het belangrijkste deel van een web- of mobiele app: de API erachter.

Veel ontwikkelaars denken: mijn API is niet gedocumenteerd, dus niemand kent hem. Maar bovenaan zie je hoe makkelijk je meekijkt. Je zet een proxy op je laptop, zoals mitmproxy of HTTP Toolkit, en laat je telefoon daarlangs surfen. Dan zie je elk verzoek dat de app stuurt, en elk antwoord van de server. Bij een webapp heb je zelfs geen proxy nodig: de Network-tab van daarnet doet hetzelfde.

En het belangrijkste inzicht: de server kan niet zien of een verzoek van jouw app komt. Elk verzoek kan ook met de hand gemaakt worden.

Links een voorbeeld. De app vraagt bestelling 1042 op, met het token van de ingelogde gebruiker. Wat als je hetzelfde verzoek stuurt, maar met 1043? Krijg je dan de bestelling van iemand anders te zien, dan controleert de server wel of je ingelogd bent, maar niet van wie die bestelling is. Dat heet Broken Object Level Authorization. Het staat op nummer één in de OWASP API Security Top 10 van 2023. Het is dus niet exotisch: het is de meest voorkomende fout in API's.

Rechtsonder: kan je dat meekijken niet tegenhouden? Met certificate pinning vertrouwt je app enkel het certificaat van jouw eigen server, zodat een proxy niet zomaar kan meekijken. Maar met Frida, de tool die we bij het gereedschap zien, zet je die controle in de app gewoon uit. Het koopt tijd, meer niet.

Dit is opnieuw never trust the client. Net zoals bij de kortingscode: de server moet bij elk verzoek zelf controleren of het mag.""",
["Proxy (mitmproxy, HTTP Toolkit) of Network-tab: elk verzoek zichtbaar",
 "Server ziet niet of het verzoek van jouw app komt",
 "BOLA: /bestellingen/1043 van iemand anders → OWASP API Top 10 #1 (2023)",
 "Certificate pinning: Frida zet het uit; koopt tijd",
 "Never trust the client: controleer per verzoek op de server",
 "Examen: waarom je API publiek is, en wat BOLA is",
 "→ Hoe vaak gaat het mis?"], kern=True))

B.append(slide('case-sleutels', 'Sleutels in apps: hoe vaak gaat het mis?',
    row(groot_getal('71%', 'van **156.080** iOS-apps had minstens één geheim in de code (Cybernews, 2025)', size=96),
        groot_getal('1.859', 'apps met **AWS-sleutels** in de code. Bij 77% werkten ze nog (Symantec, 2022)', size=96), gap=40)
    + row(lijstkaart('Wat vonden ze?',
                     ['**19** geheime Stripe-sleutels: daarmee beheer je betalingen',
                      '**2.218** slecht beveiligde Firebase-databanken, met samen 19,8 miljoen records',
                      'Vijf bankapps met dezelfde bibliotheek: meer dan **300.000** digitale vingerafdrukken bereikbaar'], 'rood', 28),
          lijstkaart('Wat doe je als ontwikkelaar?',
                     ['Geen **geheime** sleutels in de app. Publieke sleutels mogen, met regels op de server',
                      'Heb je een geheime sleutel nodig? Laat je **server** de aanroep doen',
                      'Geen source maps online; R8 aan op Android',
                      'Gelekt? **Intrekken** en vervangen, niet enkel uit de code halen'], 'groen', 28), gap=32, align='stretch'),
"""Hoe vaak gaat dat nu echt mis? Twee onderzoeken.

Links: Cybernews pakte eind 2024 meer dan 156.000 iOS-apps uit, ongeveer acht procent van de hele App Store. In 71 procent stond minstens één geheim in de code: een sleutel, een wachtwoord, een adres van een databank. Eerlijkheidshalve: de onderzoekers zeggen zelf dat de meeste daarvan onschuldig zijn, zoals publieke sleutels die mogen gekend zijn. Maar niet allemaal.

Rechts: Symantec vond in 2022 sleutels voor Amazon Web Services in 1.859 apps, bijna allemaal voor iOS. Bij 77 procent werkten die sleutels nog, en gaven ze toegang tot privégegevens in de cloud.

Linksonder wat ze daarmee konden. Bij Cybernews: negentien geheime sleutels van Stripe, waarmee je betalingen kan beheren en terugbetalingen kan doen. En meer dan tweeduizend Firebase-databanken die slecht beveiligd waren, met samen bijna twintig miljoen records. Bij Symantec deelden vijf bankapps dezelfde bibliotheek van een leverancier. Via de sleutel daarin waren meer dan 300.000 digitale vingerafdrukken van klanten bereikbaar.

Merk op: dit is geen geavanceerd reverse engineering. Het is de app uitpakken en zoeken naar teksten. Stap één van de aanpak, verkennen.

Rechtsonder wat je als ontwikkelaar doet. Zet geen geheime sleutels in je app. Publieke sleutels, zoals de configuratie van Firebase, zijn bedoeld om gekend te zijn, maar dan moeten de beveiligingsregels op de server wel kloppen. Heb je een geheime sleutel nodig, bijvoorbeeld voor betalingen of voor een AI-dienst, laat dan je eigen server die aanroep doen. Zet geen source maps online, en zet R8 aan op Android. En lekt er toch een sleutel, trek hem dan in en maak een nieuwe. Hem enkel uit de volgende versie halen helpt niet: de oude versies staan nog op duizenden telefoons.""",
["Cybernews (2025): 156.080 iOS-apps, 71% met minstens één geheim (meeste onschuldig)",
 "Symantec (2022): AWS-sleutels in 1.859 apps, 77% werkten",
 "19 Stripe-sleutels; 2.218 Firebase-databanken (19,8 mln records); 300.000+ vingerafdrukken",
 "Geen geavanceerde RE: uitpakken en zoeken (stap 1)",
 "Geen geheime sleutels in de app; server doet de aanroep; intrekken bij een lek",
 "→ Praktijk: GTA VI"],
    bron='Cybernews, onderzoek 10/2024 (pers 03/2025); Symantec Threat Hunter Team (01/09/2022)', case='Apps'))

# ------------ praktijk: GTA VI ------------
B.append(divider('div-gta', 'Praktijk', 'GTA VI: een console-exclusive op pc?', 'Wat gebeurt er als een console eigenlijk een pc is?',
"""Nog een praktijkblok, met een verhaal van de voorbije weken.

Op 19 november verscheen GTA VI, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two bracht de game op de eerste dag 3,79 miljard dollar op: de grootste lancering ooit in de entertainmentwereld. Een pc-versie is niet aangekondigd.

Binnen twee weken lekte een volledige Xbox-versie, probeerden fans met AI-agents ze op pc te laten draaien, en haalde Take-Two bijna 14.000 projecten van GitHub. Dit verhaal raakt bijna alles wat we tot nu toe gezien hebben.

Een waarschuwing vooraf: veel beweringen in dit verhaal heeft niemand gecontroleerd. Ik zeg er telkens bij wie iets beweert.""",
["GTA VI 19/11/2026: enkel PS5 en Xbox; $3,79 mld op dag één (volgens Take-Two)",
 "Lek, port-pogingen met AI, ± 14.000 projecten offline",
 "Veel claims ongecontroleerd",
 "→ De tijdlijn"]))

B.append(slide('case-gta6-tijdlijn', 'Twee weken in november',
    tabel(['Datum', 'Wat gebeurde er?'],
          [['19/11', 'Release. Een lekker, "**Cyberleek**", zet een Xbox-versie van **209 GB** online, eerst zonder het hoofdprogramma'],
           ['21/11', 'Project **Leonida** op GitHub, gestart door een scholier (15 jaar volgens eigen zeggen). Discord: bijna **180.000** leden'],
           ['23/11', 'Ook het hoofdprogramma lekt'],
           ['24/11', 'Eerste takedown van Take-Two: Leonida en **3.007** kopieën. "I quit guys. I\'m sorry."'],
           ['1–3/12', 'Nog **21** takedowns, samen ± **10.900** projecten, ook de opvolgers van Leonida']], [12, 88], 31)
    + p('Samen: **22 verzoeken, ± 13.900 projecten** op GitHub offline, vooral kopieën (forks).', 34, ROOD),
"""Eerst de feiten op een rij.

Op de dag van de release zette een lekker die zich Cyberleek noemt een Xbox-versie van 209 gigabyte online. Eerst nog zonder het hoofdprogramma. Hoe de lekker aan die versie kwam, weet niemand. Xbox-games zijn versleuteld, en er is geen bekende manier om ze van een gewone console te halen. Het lek kwam dus waarschijnlijk van binnenuit, niet door de beveiliging te kraken.

Twee dagen later startte een scholier, die zegt vijftien te zijn, het project Leonida op GitHub. De Discord-server groeide naar bijna 180.000 leden. Op 23 november lekte ook het hoofdprogramma.

Op 24 november vroeg Take-Two voor het eerst aan GitHub om projecten te verwijderen: Leonida en 3.007 kopieën ervan. De projectleider schreef: I quit guys, I'm sorry. Begin december volgden nog 21 zulke verzoeken.

Samen gaat het om bijna 13.900 projecten. Maar let op: dat zijn geen 13.900 echte projecten. Het zijn vooral forks, kopieën die je op GitHub met één klik maakt.""",
["19/11: Cyberleek lekt Xbox-versie (209 GB); hoe precies: onbekend",
 "21/11: Leonida (scholier, 15); Discord ± 180.000",
 "24/11: eerste takedown, 3.007 repos; 'I quit'",
 "1–3/12: nog 21 takedowns",
 "Totaal ± 13.900, vooral forks",
 "→ Waarom kon dit zo snel?"],
    bron='github.com/github/dmca (2026/11, 2026/12); Notebookcheck (22–23/11/2026); XDA; Decrypt (24/11)', case='Games'))

B.append(slide('case-gta6-hoe', 'Waarom kon het zo snel, en waarom lukt het toch niet?',
    row(col(card('Een Xbox is bijna een pc', 'Dezelfde soort **processor** (x86-64) als je laptop. De code van de game moet **niet vertaald** worden. Bij een PlayStation 3 moest dat wel.', size=30),
            lijstkaart('Wat moet je dan nog doen?', ['De **Xbox-functies** nabootsen die de game oproept, zoals Wine dat met Windows doet', 'De **grafische code** vertalen: 26.503 kleine programma\'s voor de GPU'], size=28), flex='1'),
        col(rood('Fouten die je pas ziet als je speelt', '**Boten zonken**: de golven werden berekend op de grafische kaart, maar de natuurkunde van de game kreeg ze nooit te zien.', size=30),
            rood('Geldig ≠ juist', 'Leonida meldde trots dat alle vertaalde grafische code **door de controle** kwam. Die controleert de vorm, niet of het **hetzelfde doet**.', size=30), flex='1'), gap=40),
"""Hoe kon dit in een paar dagen, terwijl een PlayStation 3-game naar pc brengen jaren werk is?

Linksboven het antwoord. De PlayStation 3 had een heel andere processor dan een pc. Elke instructie van de game moest dus vertaald worden. Een Xbox Series heeft dezelfde soort processor als je laptop. De code van de game kan dus gewoon draaien.

Wat moet er dan nog gebeuren? Twee dingen. De game roept functies van de Xbox op, voor geheugen, bestanden en de controller. Die bestaan niet op Windows, dus moet je ze nabootsen, zoals Wine dat met Windows doet op Linux. En de code voor de grafische kaart, 26.503 kleine programma's, is voorgecompileerd voor de chip van de console. Die moet je vertalen.

Rechts zie je waarom het toch nog niet lukt. In één project zonken alle boten. De golven werden op de grafische kaart berekend, maar de natuurkunde van de game kreeg die gegevens nooit te zien. Zo'n fout vind je enkel door te spelen.

En dan een les die we nog vaak zullen zien. Leonida meldde trots dat alle vertaalde grafische code door de controle kwam. Maar die controle kijkt enkel of de code geldig is, niet of ze hetzelfde doet. Geldig is niet hetzelfde als juist.""",
["Xbox = zelfde soort processor als een pc → code draait zonder vertalen",
 "Nog nodig: Xbox-functies nabootsen (zoals Wine) en grafische code vertalen",
 "Boten zonken: gegevens van de GPU nooit bij de game",
 "Geldig ≠ juist: de controle keek enkel naar de vorm",
 "→ Hoe ver kwamen ze?"],
    bron='github.com/fxceless/blackbebec (docs, 04/12/2026); github.com/ProjectLeonida/Mandy-MacOS; Notebookcheck (22/11)', case='Games'))

B.append(slide('case-gta6-claims', 'Hoe ver kwamen ze? Wie zegt wat?',
    tabel(['Bewering', 'Wie zegt het?'],
          [['Leonida: openingsbeelden, dan een **zwart scherm**', 'Beelden van het project'],
           ['"Run GTA VI from first boot **into the world**"', 'Een commitbericht'],
           ['26–30 fps op een RTX 5070, **met** framegeneratie', 'De maker zelf'],
           ['6–14 fps in de open wereld', 'De maker zelf'],
           ['"Full-game startup is **unverified**"', 'De maker zelf, eerlijk']], [62, 38], 31)
    + row(card('AI-agents', 'Een opvolger van Leonida schrijft: "developed by **automated workers** under a lead". Een analyse claimt 9.404 pull requests in 71 uur.', size=29),
          rood('Nep en malware', 'Een virale video bleek **GTA V**. Nep-projecten op GitHub die een "port" beloofden, installeerden een programma dat **wachtwoorden steelt**.', size=29), gap=28, align='stretch'),
"""Hoe ver kwamen ze? Kijk vooral naar de rechterkolom: wie zegt het?

Leonida toonde de openingsbeelden, en daarna een zwart scherm. Een ander project heeft een commit met als boodschap: van de eerste start tot in de wereld. Maar een commitbericht is een bewering, geen bewijs. Een derde maker claimt dertig beelden per seconde, maar met framegeneratie. Dan gokt de grafische kaart een deel van de beelden. En het eerlijkste project schrijft letterlijk: het opstarten van de volledige game is niet geverifieerd.

Al die cijfers komen van de makers zelf. Niemand heeft ze onafhankelijk nagemeten.

Linksonder de rol van AI. Een opvolger van Leonida schrijft in zijn README dat de code gemaakt wordt door geautomatiseerde workers onder een leider. Een analyse telde 9.404 pull requests in 71 uur. Maar ook dat heeft niemand gecontroleerd.

Rechtsonder de keerzijde van de hype. Een virale video bleek gemaakt met beelden van GTA V. En criminelen zetten nep-projecten online die een pc-versie beloofden, maar een programma installeerden dat wachtwoorden steelt.

Stel bij elke bewering drie vragen: wie zegt dit, over welk bestand, en hoe controleer ik het? En voer nooit zomaar code uit omdat ze belooft wat je graag wil.""",
["Leonida: zwart scherm; anderen: commitbericht, eigen fps-claims",
 "Alles zelf gerapporteerd; 'Full-game startup is unverified'",
 "AI: 'automated workers'; 9.404 PR's in 71 u (ongecontroleerd)",
 "Nep: video met GTA V-beelden; nep-repo's met wachtwoordstelers",
 "Wie zegt dit, over welk bestand, hoe controleer ik het?",
 "→ Take-Two slaat terug"],
    bron='READMEs en commits op GitHub (05/12/2026); Daily Caller (25/11); Bitdefender (26/11); XDA', case='Games'))

B.append(slide('case-gta6-dmca', 'Take-Two slaat terug, en wat we leren',
    row(rood('Take-Two', '"…**decompile, translate, and recompile** these leaked console binaries into an unauthorized, functioning PC build… **prior to Take-Two\'s commercial release**."', size=29),
        groen('GitHub', 'Geen bewijs dat de projecten een beveiliging **kraakten**. Wel een geldige claim op **auteursrecht**: ze bouwden verder op gestolen bestanden.', size=29), gap=28, align='stretch')
    + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">'
    + card('Bescherming', 'De versleuteling werd **niet** gekraakt. Het lek kwam eromheen.', size=30)
    + card('Techniek', 'Zelfde processor = het makkelijke deel. Het werk zit in de **rest**. Geldig ≠ juist.', size=30)
    + rood('Recht', 'Reverse engineering mag soms, maar enkel met een **rechtmatig** exemplaar. Een gelekte versie valt erbuiten.', size=30)
    + '</div>',
"""Take-Two reageerde met 22 verzoeken aan GitHub om projecten te verwijderen. Lees linksboven de woorden die ze gebruikten: de projecten zouden gelekte console-bestanden decompileren, vertalen en opnieuw compileren tot een werkende pc-versie, en dat nog voor de commerciële release van Take-Two. Dat laatste is opvallend, want officieel is er geen pc-versie aangekondigd.

GitHub vond geen bewijs dat de projecten een beveiliging kraakten. Er zat geen gamecode in en geen kraaktool. Toch verwijderde GitHub ze, op grond van auteursrecht: ze waren gebouwd om met gestolen bestanden te werken.

Wat leren we hieruit? Onderaan staan drie lessen. Over bescherming: de versleuteling van de Xbox werd niet gekraakt, het lek kwam eromheen. Over techniek: als de processor dezelfde is, heb je het makkelijke deel gehad. Het echte werk zit in de rest, en geldig is niet hetzelfde als juist. En over recht: reverse engineering mag in Europa soms, maar enkel als je het programma rechtmatig hebt. Een gelekte versie valt daarbuiten. Projecten die werken met een game die je zelf gekocht hebt, staan wel nog online. Daar komen we op terug bij het recht.""",
["22 verzoeken; Take-Two: 'decompile, translate, and recompile … prior to commercial release'",
 "GitHub: geen kraaktool, wel auteursrecht (gestolen bestanden)",
 "Bescherming: niet gekraakt, lek kwam eromheen",
 "Techniek: zelfde processor makkelijk; geldig ≠ juist",
 "Recht: enkel met een rechtmatig exemplaar",
 "→ Deel 5: het gereedschap"],
    bron='github.com/github/dmca: 2026-11-24-take-two.md, 2026-12-01-take-two*.md, 2026-12-03-take-two*.md', case='Games'))

# ------------ deel 5: gereedschap ------------
B.append(divider('div-tools', 'Deel 5', 'Het gereedschap', 'Welke tool voor welk bestand?',
"""Deel vijf: het gereedschap. Je moet geen tools van buiten kennen. Wel moet je weten dat er voor elk soort bestand ander gereedschap bestaat, wat de grote namen zijn, en hoe zo'n tool eruitziet. We nemen Ghidra als voorbeeld: gratis, en gemaakt door de NSA.""",
["Overzicht, de grote namen, Ghidra als voorbeeld",
 "→ Welke tool voor welk bestand?"]))

B.append(slide('kb-tools', 'Welke tool voor welk bestand?',
    tabel(['Wat heb je?', 'Tool (voorbeelden)', 'Wat krijg je?'],
          [['Java- of Android-app', 'JADX, CFR', 'Bijna de originele Java-code'],
           ['C#-programma', 'ILSpy, dnSpy', 'Bijna de originele C#-code'],
           ['Programma in C, C++, Rust', '**Ghidra** (gratis, van de NSA), IDA, Hopper', 'Assembly en pseudocode'],
           ['Een draaiend programma', 'Debugger, Frida', 'Echte waarden, tijdens het draaien'],
           ['Netwerkverkeer', 'Wireshark', 'Wat het programma verstuurt'],
           ['Twee versies', 'BinDiff', 'Wat er veranderd is']], [26, 38, 36], 31)
    + p('De ladder weerspiegelt zich hier: hoe hoger de taal op de ladder, hoe minder de tool je kan teruggeven.', 32, ROOD),
"""Dit is de slide om te onthouden: voor elk soort bestand is er ander gereedschap.

Voor Java- en Android-apps krijg je met JADX bijna de originele code terug. Voor C# doet ILSpy hetzelfde. Dat zijn de talen van niveau één op de ladder.

Voor machinecode, uit C, C++ of Rust, heb je een disassembler en een decompiler nodig. De bekendste gratis tool is Ghidra, en de commerciële standaard is IDA. Daarmee krijg je assembly en pseudocode.

Wil je een programma bekijken terwijl het draait, dan gebruik je een debugger, of Frida. Met Frida kan je in een draaiend programma functies onderscheppen en zien wat erin en eruit gaat. Wireshark toont het netwerkverkeer. En BinDiff vergelijkt twee versies van een programma, zodat je ziet wat een update veranderd heeft.

Merk het verband op met de ladder: hoe hoger de taal op de ladder, hoe minder de tool je kan teruggeven.""",
["Java/Android: JADX · C#: ILSpy → bijna originele code",
 "C/C++/Rust: Ghidra (gratis, NSA), IDA → assembly en pseudocode",
 "Dynamisch: debugger, Frida · netwerk: Wireshark · versies: BinDiff",
 "Examen: voor een gegeven bestand het soort tool kiezen",
 "→ Voor machinecode: de grote namen"], kern=True))

B.append(slide('tools-landschap', 'Voor machinecode: de grote namen',
    tabel(['Tool', 'Van wie?', 'Prijs', 'Waarom kies je het?'],
          [['**IDA Pro**', 'Hex-Rays, **Luik** (sinds de jaren 90)', '€ 1.099 tot € 8.599 per jaar', 'De industriestandaard, de beste decompiler'],
           ['**Ghidra**', 'De **NSA**, open source sinds 2019', '**Gratis**', 'Bijna even goed, gratis, ook voor teams'],
           ['**Binary Ninja**', 'Vector 35 (2016)', 'Een paar honderd dollar', 'Modern, makkelijk uit te breiden'],
           ['**Hopper**', 'Klein bedrijf, voor macOS en Linux', '± $ 100', 'Goedkoop en eenvoudig'],
           ['**radare2** / Cutter', 'Open-sourcegemeenschap (sinds 2006)', '**Gratis**', 'Voor de commandoregel, scriptbaar']], [16, 32, 22, 30], 30)
    + row(card('Ze doen allemaal hetzelfde', 'Machinecode → **assembly** (disassembler) → **pseudocode** (decompiler), met een lijst van functies, teksten en verwijzingen.', size=30),
          rood('Belgisch', 'De duurste en bekendste, **IDA**, komt uit **Luik**. Inlichtingendiensten, antivirusbedrijven en beveiligingsonderzoekers gebruiken het.', size=30), gap=28, align='stretch'),
"""Voor machinecode zijn er vijf namen die je zeker zal tegenkomen.

IDA Pro is al sinds de jaren negentig de industriestandaard. Het wordt gemaakt door Hex-Rays, een bedrijf uit Luik. Een Belgisch product dus, dat gebruikt wordt door inlichtingendiensten, antivirusbedrijven en beveiligingsonderzoekers over de hele wereld. Het heeft de beste decompiler, maar het kost tussen de elfhonderd en achtduizend zeshonderd euro per jaar. Er bestaat wel een beperkte gratis versie.

Ghidra is het gratis alternatief, gemaakt door de NSA en sinds 2019 open source. Daar zoomen we zo meteen op in.

Binary Ninja is jonger, van 2016. Het kost een paar honderd dollar en is populair omdat je het makkelijk uitbreidt met eigen scripts. Hopper is goedkoop en eenvoudig, voor macOS en Linux. Wij gebruikten het voor de metingen in deze les. En radare2 is gratis, open source en werkt vanaf de commandoregel. Cutter is er een grafische schil rond.

Het belangrijkste staat onderaan: ze doen allemaal hetzelfde. Ze zetten machinecode om naar assembly, dat is het werk van de disassembler, en daarna naar pseudocode, dat is de decompiler. Daarbij tonen ze een lijst van functies, de teksten in het programma, en welke functie welke andere oproept. De verschillen zitten in de kwaliteit van de decompiler, het aantal processors dat ze kennen, en de prijs.""",
["IDA Pro: Hex-Rays (Luik), standaard, € 1.099–8.599/jaar",
 "Ghidra: NSA, gratis, open source sinds 2019",
 "Binary Ninja (2016, uitbreidbaar) · Hopper (goedkoop, wij gebruikten het) · radare2/Cutter (gratis, commandoregel)",
 "Allemaal: disassembler + decompiler + functies, teksten, verwijzingen",
 "→ Ghidra van dichterbij"], bron='hex-rays.com/pricing (12/2026); binary.ninja; hopperapp.com; rada.re'))

B.append(slide('tools-ghidra', 'Ghidra: de reverse-engineeringtool van de NSA',
    tijdlijn([('begin jaren 2000', 'De NSA bouwt Ghidra **voor intern gebruik**: malware en vreemde software analyseren'),
              ('maart 2017', 'Het bestaan lekt uit via **WikiLeaks** (Vault 7)'),
              ('maart 2019', 'De NSA geeft Ghidra **gratis** weg op de RSA Conference'),
              ('april 2019', 'Ook de **broncode** op GitHub (Apache 2.0)'),
              ('2026', 'Versie 12; een AI-agent kan Ghidra bedienen via **MCP** (GhidraMCP)')], size=26)
    + row(card('Waarom geeft een geheime dienst dit weg?', 'Meer mensen die malware kunnen analyseren, een gemeenschap die het **verbetert**, en een manier om **talent** te vinden.', size=29),
          rood('Kan je de NSA vertrouwen?', 'Eén dag na de release vond een onderzoeker een **open netwerkpoort** in de debugmodus. Een fout, geen achterdeur, en snel opgelost. Dat kon iedereen nakijken, net **omdat** het open source is.', size=29), gap=28, align='stretch'),
"""Ghidra van dichterbij, want het heeft een opmerkelijke geschiedenis.

De NSA is de Amerikaanse inlichtingendienst die communicatie en computers onderzoekt. Vanaf het begin van de jaren tweeduizend bouwde de NSA Ghidra voor eigen gebruik: om malware en buitenlandse software te analyseren. Lange tijd bleef het geheim. In maart 2017 lekte het bestaan uit via WikiLeaks, in een reeks documenten over de CIA die Vault 7 heet.

Twee jaar later, in maart 2019, gaf de NSA Ghidra gratis weg. Dat gebeurde op de RSA Conference, een van de grootste beveiligingsconferenties ter wereld. Een maand later volgde de volledige broncode op GitHub, onder een open-sourcelicentie. Vandaag zit Ghidra aan versie twaalf. En een AI-agent kan het tegenwoordig zelf bedienen via MCP, met een uitbreiding zoals GhidraMCP. Dat sluit aan bij de trend van straks.

Waarom geeft een geheime dienst zijn gereedschap weg? Volgens de NSA zelf om drie redenen: meer mensen die malware kunnen analyseren, een gemeenschap die de tool verbetert, en studenten die ermee leren en misschien later bij de NSA komen werken.

En dan de vraag die iedereen stelde: zit er een achterdeur in? Eén dag na de release vond een onderzoeker dat Ghidra in de debugmodus een netwerkpoort openzette. Iemand anders op het netwerk kon daardoor commando's sturen. Dat bleek een fout te zijn, geen achterdeur, en ze werd snel opgelost. Maar kijk hoe het ontdekt werd: omdat iedereen de software kon onderzoeken. Open source maakt een tool niet vanzelf veilig, wel controleerbaar.""",
["Begin jaren 2000: intern bij de NSA; 2017: bestaan lekt via WikiLeaks (Vault 7)",
 "Maart 2019: gratis op RSA Conference; april 2019: broncode op GitHub (Apache 2.0)",
 "2026: versie 12; AI-agents via MCP (GhidraMCP)",
 "Waarom: meer analisten, gemeenschap, rekrutering",
 "Debugpoort ontdekt dag na release: fout, geen achterdeur; open source = controleerbaar",
 "→ Hoe ziet het eruit?"],
    bron='nsa.gov (persberichten 05/03/2019 en 04/04/2019); en.wikipedia.org/wiki/Ghidra; github.com/NationalSecurityAgency/ghidra'))


def _paneel(titel, regels, flex):
    body = '<br>'.join(regels)
    return (f'<div style="flex:{flex};display:flex;flex-direction:column;border:1px solid #3C3C3C;min-width:0">'
            f'<p style="background:#2D2D2D;color:#E0E0E0;font-size:22px;padding:6px 14px;font-family:{ARIAL};font-weight:700">{titel}</p>'
            f'<p style="background:#1E1E1E;color:#D4D4D4;font-family:{MONO};font-size:23px;line-height:1.45;padding:12px 14px;flex:1;white-space:pre">{body}</p></div>')


def _k(t, kleur):
    return f'<span style="color:{kleur}">{t}</span>'


GEEL, BLAUW, GROEN, ORANJE = '#DCDCAA', '#569CD6', '#6A9955', '#CE9178'
GHIDRA = ('<div style="display:flex;flex-direction:column;border:2px solid #3C3C3C">'
          f'<p style="background:#C00000;color:#FFFFFF;font-family:{ARIAL};font-size:24px;padding:6px 16px;font-weight:700">CodeBrowser: korting (gestript)</p>'
          '<div style="display:flex">'
          + _paneel('Functies', [_k('FUN_100003e8c', GEEL), 'entry', '_strcmp', '_printf', '_atoi'], '0.55')
          + _paneel('Listing (assembly)', ['ldr  w9, [x0, #0x8]', 'cmp  w9, #0x64', 'cset w8, gt', '...', 'adrp x1, ' + _k('"AP-2026"', ORANJE), 'bl   _strcmp'], '0.85')
          + _paneel('Decompiler', [_k('int', BLAUW) + ' ' + _k('FUN_100003e8c', GEEL) + '(' + _k('long', BLAUW) + ' param_1,',
                                   '                  ' + _k('char', BLAUW) + ' *param_2)',
                                   '{',
                                   '  ' + _k('int', BLAUW) + ' iVar1 = 0;',
                                   '  ' + _k('if', BLAUW) + ' (100 < *(' + _k('int', BLAUW) + ' *)(param_1 + 8))',
                                   '    iVar1 = 10;',
                                   '  ' + _k('if', BLAUW) + ' (_strcmp(param_2, ' + _k('"AP-2026"', ORANJE) + ') == 0)',
                                   '    iVar1 = iVar1 + 0x19;',
                                   '  ' + _k('return', BLAUW) + ' iVar1;',
                                   '}'], '1.6')
          + '</div></div>')

B.append(slide('tools-ghidra-scherm', 'Zo ziet het eruit: ons voorbeeld in Ghidra',
    GHIDRA
    + p('Vereenvoudigd nagetekend, in de stijl van Ghidra.', 22, '#7F7F7F')
    + row(rood('Weg', '`bereken_korting` heet nu `FUN_100003e8c`, `klant` heet `param_1`, en `klant->punten` is `param_1 + 8`.', size=28),
          groen('Gebleven', 'De **logica**: meer dan 100 punten geeft 10, de juiste code geeft 25 (`0x19`). En de tekst `"AP-2026"`.', size=28), gap=28, align='stretch'),
"""Zo ziet het eruit als je ons kortingsprogramma, gestript, in Ghidra opent. Ik heb het scherm vereenvoudigd nagetekend, in de stijl van Ghidra.

Links zie je de lijst met functies. Omdat het programma gestript is, kent Ghidra de namen niet. Het verzint er zelf een op basis van het adres: FUN, gevolgd door een adres. Enkel functies uit de standaardbibliotheek, zoals strcmp en printf, behouden hun naam. Die moet het besturingssysteem namelijk kunnen vinden.

In het midden staat de assembly. De disassembler zet de bytes één op één om naar instructies: laad een getal uit het geheugen, vergelijk het met 0x64, dat is honderd in hexadecimaal, en roep strcmp op.

Rechts het venster waar iedereen naar kijkt: de decompiler. Die maakt er iets van dat op C lijkt. Kijk wat er weg is. De functie heet niet meer bereken_korting. De klant heet param_1. En het veld punten is gewoon het geheugen acht bytes verder. Het getal 25 staat er als 0x19, ook hexadecimaal.

Maar kijk vooral naar wat er gebleven is: de logica. Meer dan honderd punten geeft tien procent, de juiste code geeft vijfentwintig. En de geheime code staat er gewoon, leesbaar. Daarom zeiden we bij de bescherming: zo'n geheim hoort niet in de app.

In de praktijk geeft een analist de functies en variabelen dan zelf namen, stap voor stap, tot alles weer leesbaar is. Dat is het eigenlijke werk. En precies daar helpt AI tegenwoordig.""",
["Functies: geen namen, Ghidra verzint FUN_adres; strcmp, printf blijven",
 "Assembly: cmp met 0x64 = 100",
 "Decompiler: param_1, param_1 + 8, 0x19 = 25",
 "Gebleven: logica en de tekst \"AP-2026\" → geen geheimen in de app",
 "Analist geeft zelf namen; daar helpt AI",
 "→ Praktijk: Adobe"]))

# ------------ praktijk: Adobe ------------
B.append(divider('div-adobe', 'Praktijk', 'Adobe: software die blijft leven', 'Hoe herbouw je een programma dat zijn maker heeft opgegeven?',
"""Een tweede praktijkblok. Wat gebeurt er als een fabrikant met software stopt?

Volgens de Video Game History Foundation is 87 procent van de klassieke games die in de Verenigde Staten verschenen, niet meer te koop. Als de maker het niet bewaart, blijft er één weg over: reverse engineering. We bekijken twee voorbeelden van Adobe: Flash en Photoshop.""",
["87% van klassieke games niet meer te koop (VGHF, 2023)",
 "Dan blijft reverse engineering over",
 "→ Flash"]))

B.append(slide('case-flash', 'Flash: van lekkenparadijs naar Rust',
    tijdlijn([('2015', 'Gelekte hackertools bevatten **drie lekken** in Flash, allemaal geheugenfouten'),
              ('31/12/2020', 'Adobe stopt met Flash Player'),
              ('12/01/2021', 'Flash Player **blokkeert zichzelf**'),
              ('nov 2026', '**itch.io** speelt 2.581 Flash-games met **Ruffle**')], size=27)
    + row(groot_getal('82%', 'van de Flash-functies nagebouwd (2023: 25%)', size=96),
          groot_getal('1 miljoen+', 'gebruikers van de browserextensie', size=96), gap=40)
    + p('**Ruffle**: Flash Player herschreven in **Rust**, draait in elke browser via **WebAssembly**. Gebruikt door het Internet Archive.', 32),
"""Flash was jarenlang overal: in games, in animaties, op hele websites. Het was ook een van de grootste beveiligingsproblemen van het web. Toen in 2015 de tools uitlekten van een Italiaans bedrijf dat spionagesoftware verkocht, zaten daar drie onbekende lekken in Flash bij. Alle drie waren het geheugenfouten: precies het soort fout dat de Rust-compiler weigert.

Adobe stopte eind 2020 met Flash. Op 12 januari 2021 weigerde Flash Player zelf om nog iets af te spelen.

Maar wat dan met tienduizenden games en animaties? Vrijwilligers bouwden Ruffle: een Flash Player, volledig opnieuw geschreven in Rust, die via WebAssembly in elke browser draait. Het Internet Archive gebruikt het, de browserextensie heeft meer dan een miljoen gebruikers, en in november 2026 zette itch.io meer dan 2.500 Flash-games weer online. Ruffle bouwt intussen 82 procent van de functies van Flash na.

Hoe bouw je zoiets na, zonder Flash zelf te decompileren? Dat zien we op de volgende slide.""",
["2015: drie Flash-lekken, allemaal geheugenfouten (zie Rust)",
 "Eind 2020 stopt Adobe; jan. 2021 blokkeert Flash zichzelf",
 "Ruffle: Rust + WebAssembly; 82% nagebouwd; Internet Archive, itch.io",
 "→ Hoe bouw je dat na?"],
    bron='adobe.com (Flash Player EOL); ruffle.rs/blog (04/11/2026); itch.io (11/2026)', case='Adobe'))

B.append(slide('case-ruffle', 'Hoe bouw je Flash na zonder erin te kijken?',
    flow(card('1. Klein testprogramma', 'Een mini-Flash-bestand dat iets doet en tekst uitschrijft', size=30),
         card('2. Echte Flash Player', 'Voer het uit en **bewaar de uitvoer**', size=30),
         card('3. Ruffle', 'Voer hetzelfde uit', size=30),
         rood('4. Vergelijk', 'Is de uitvoer **exact gelijk**? Meer dan 4.500 tests', size=30))
    + row(rood('De regel van het project', '"It is strictly forbidden to **decompile** Flash Player…" Enkel kijken naar wat het **doet**.', size=31),
          card('Fout nagebouwd?', 'Een **zwart scherm** in een typespel, te dikke lijnen in *Club Penguin*. Echte games zijn de strengste test.', size=31), gap=28, align='stretch'),
"""Hoe bouw je een groot programma na waarvan niemand de binnenkant kent? Ruffle volgt een strikte methode. Je ziet ze bovenaan.

Ze schrijven een klein Flash-testprogramma dat iets doet en tekst uitschrijft. Dat voeren ze uit in de echte Flash Player, en ze bewaren de uitvoer. Dan voeren ze hetzelfde programma uit in Ruffle. Is de uitvoer exact gelijk? Dan klopt het. Zo niet, dan hebben ze een fout gevonden, of een rare eigenschap van Flash ontdekt. Meer dan 4.500 zulke tests draaien bij elke wijziging.

Linksonder staat de belangrijkste regel van het project: het is strikt verboden om Flash Player te decompileren. Ze kijken enkel naar wat het doet, nooit naar hoe het vanbinnen werkt. Dat heet black-box reverse engineering, en het komt terug in de laatste trend van vandaag.

En rechtsonder: echte games zijn de strengste test. Eén gemist detail gaf een zwart scherm in een typespel, of te dikke lijnen in Club Penguin.""",
["Testprogramma → uitvoer van echte Flash bewaren → Ruffle → vergelijken; 4.500+ tests",
 "Regel: Flash decompileren verboden; enkel kijken wat het doet (black-box)",
 "Gemist detail → zwart scherm, dikke lijnen",
 "→ Photoshop op Linux"],
    bron='github.com/ruffle-rs/ruffle (CONTRIBUTING.md, tests/README.md)', case='Adobe'))

B.append(slide('case-photoshop', 'Photoshop op Linux, zonder Windows te decompileren',
    flow(card('Photoshop-installer', 'Gebouwd met de **webbrowser van Windows** (Internet Explorer)', size=30),
         card('Wine', 'Bootst Windows na op Linux, **met kleine verschillen**', size=30),
         card('Januari 2026', 'Een ontwikkelaar repareert die verschillen; de installer werkt', size=30))
    + row(rood('De regel van Wine', 'Geen Windows-code **disassembleren**, geen gelekte broncode. Enkel **testprogramma\'s** die meten wat echt Windows doet.', size=31),
          card('De reviewer', '"If tests pass on Windows reliably, it means the behavior is **correct**."', size=31), gap=28, align='stretch'),
"""Het tweede voorbeeld: Photoshop draait niet op Linux.

Er bestaat wel Wine: software die Windows nabootst op Linux. Daarmee draaien veel Windows-programma's prima. Maar de installer van Photoshop lukte niet. Die is gebouwd met de webbrowser-engine van Windows, Internet Explorer, en Wine bootste die net niet goed genoeg na.

In januari 2026 repareerde een ontwikkelaar die kleine verschillen. Sindsdien installeert Photoshop gewoon onder Linux.

Hoe vind je die verschillen zonder in de code van Windows te kijken? Wine heeft daarvoor een harde regel: je mag Windows niet disassembleren, en je mag geen gelekte broncode gebruiken. Je schrijft testprogramma's die op een echte Windows-computer meten wat er gebeurt, en Wine moet hetzelfde doen. De reviewer zei het zo: als de tests betrouwbaar slagen op Windows, dan is het gedrag correct.

Herken je het? Het is precies de methode van Ruffle. Het origineel is de scheidsrechter.""",
["Installer gebruikt de browser-engine van Windows; Wine bootste die niet goed na",
 "Jan. 2026: verschillen gerepareerd; installer werkt",
 "Regel van Wine: niet disassembleren, enkel testen tegen echt Windows",
 "Zelfde methode als Ruffle: het origineel is de scheidsrechter",
 "→ Trend 1: AI-agents"],
    bron='github.com/ValveSoftware/wine/pull/310; Wine Clean Room Guidelines', case='Adobe'))
