"""Slides deel B: bescherming, praktijk GTA VI, gereedschap, praktijk Adobe (vereenvoudigde versie)."""
from helpers import *

B = []

# ------------ deel 4: bescherming ------------
B.append(divider('div-verdediging', 'Deel 4', 'Kan je je software beschermen?', 'Wat helpt, tegen wie, en waarom nooit volledig?',
"""Deel 4: kan je je software beschermen?

We zagen dat iedereen je programma kan teruglezen, ook gecompileerd en gestript. Wat helpt dan, en tegen wie? En waarom lukt het nooit helemaal?""",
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
"""Voor je iets beschermt, vraag je: tegen wie? Dat is een threat model. Zoals bij je fiets: een goedkoop slot houdt een voorbijganger tegen, maar geen dief met een slijpschijf.

Bovenaan drie aanvallers. Een nieuwsgierige gebruiker met een gratis tool geeft het na een uur op. Een concurrent of cracker heeft dagen, ervaring en goede tools. Een gemotiveerd team heeft maanden, geld en tegenwoordig AI. Tegen de eerste helpt bijna alles, tegen de laatste niets volledig.

Het doel is dus niet reverse engineering onmogelijk maken, maar kosten verhogen en tijd winnen. Wat die tijd waard is, zien we zo bij Denuvo. De rode zin: een verdediging zonder threat model is weggegooid geld. Waarom begin je altijd met tegen wie? Dat moet je kunnen uitleggen.""",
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
           ['**Virtualisatie**', 'Code omzetten naar een **eigen geheime instructieset**: opdrachten voor een processor die niet bestaat, plus een **interpreter** die ze uitvoert', 'Bijna alle tools', 'Veel trager (Denuvo)']], [22, 38, 20, 20], 29)
    + p('Allemaal hetzelfde idee: het **gedrag blijft**, enkel het **lezen** wordt duurder.', 34, ROOD),
"""Vijf technieken, van goedkoop naar duur. Strippen en minificeren haalt de naamkaartjes weg: niemand ziet nog bereken_korting. Bijna gratis, bij elke release. Native compileren levert machinecode in plaats van bytecode, voor C# met de .NET-optie NativeAOT: van niveau 1 naar 4, met grotere bestanden.

Teksten versleutelen: AP-2026 wordt pas ontsleuteld wanneer nodig, maar met een debugger zie je ze alsnog, want wie het programma draait, heeft de sleutel.

Obfuscation maakt code bewust onleesbaar met hetzelfde gedrag, bijvoorbeeld één grote lus die heen en weer springt, als een kookboek waarin elke stap naar een andere pagina verwijst. Trager en lastiger om zelf te debuggen. Virtualisatie zet je code om naar een geheime instructieset, opdrachten voor een processor die niet bestaat. Er komt een interpreter bij: een stukje code dat die opdrachten één voor één uitvoert. Zo werkt Denuvo. Veel trager, want elke opdracht wordt vertaald terwijl het programma draait.

Gemeen: het gedrag blijft, enkel lezen wordt duurder. Obfuscation en virtualisatie moet je kunnen uitleggen.""",
["Strippen/minificeren: altijd, bijna gratis",
 "Native compileren: van niveau 1 naar 4",
 "Teksten versleutelen: helpt niet tegen een debugger",
 "Obfuscation: onleesbaar, zelfde gedrag",
 "Virtualisatie: eigen geheime instructieset (Denuvo), traag",
 "Examen: obfuscation en virtualisatie uitleggen",
 "→ Anti-debugging: de app kijkt terug"], kern=True))

B.append(slide('kb-antidebug', 'Anti-debugging: de app kijkt terug',
    tabel(['De app vraagt zich af...', 'Hoe controleert ze dat?', 'Hoe omzeil je het?'],
          [['Hangt er een **debugger** aan mij?', 'Het besturingssysteem vragen (Windows: `IsDebuggerPresent`), of meten of code verdacht **traag** loopt', 'De controle wegpatchen, of met **Frida** (onderschept functies) laten antwoorden: "nee"'],
           ['Is mijn code **aangepast**?', 'Een controlegetal (checksum) van de eigen code berekenen', 'Ook die controle wegpatchen'],
           ['Draai ik op een **geroote** telefoon (met volledige beheerdersrechten) of in een emulator?', 'Zoeken naar typische bestanden en apps', 'De zoektocht laten mislukken'],
           ['Ben ik een **echte** app op een echt toestel?', '**Play Integrity** (Android), **App Attest** (iOS): Google of Apple tekent een verklaring, je **server** controleert ze', 'Veel moeilijker te vervalsen, want de controle gebeurt op de server. Niet onmogelijk']], [27, 41, 32], 27)
    + row(rood('Het patroon', 'Elke controle **op het toestel** is zelf code, en code kan je lezen en aanpassen. Je koopt tijd.', size=29),
          card('De keerzijde', 'Echte gebruikers met een geroote telefoon worden ook geweigerd. En malware gebruikt dezelfde trucs om analisten te ontwijken.', size=29), gap=28, align='stretch'),
"""Anti-debugging: de app kijkt terug. Hangt er een debugger aan? Vraag het aan Windows met IsDebuggerPresent, of meet de tijd. Is mijn code aangepast? Een checksum op de eigen code, zoals de controlecijfers van een rekeningnummer. Geroote telefoon of emulator? Rooten geeft je volledige beheerdersrechten op je telefoon, die de fabrikant normaal afschermt. Een emulator bootst een telefoon na op je pc. Met allebei kijk je makkelijker mee, dus bankapps zoeken naar typische bestanden.

Omzeilen, rechts: elke controle is code. Je patcht ze weg: je past een paar bytes in het programma aan, zodat de controle niets meer doet. Of je gebruikt Frida, een gratis tool die zich in een draaiend programma nestelt en functies onderschept, en laat de functie altijd antwoorden: geen debugger.

De vierde rij is anders: met Play Integrity en App Attest geeft Google of Apple een ondertekende verklaring die je server controleert. Een veel sterkere drempel, al is het niet onvervalsbaar.

Controles op het toestel kopen dus enkel tijd. Keerzijde: onschuldige gebruikers met een geroote telefoon worden geweigerd, en malware gebruikt dezelfde trucs tegen analisten. Twee technieken noemen en zeggen waarom ze geen garantie zijn: dat moet je kunnen.""",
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
"""Denuvo, de bekendste kopieerbeveiliging voor pc-games, combineert virtualisatie met controles op geknoei. Het wordt altijd gekraakt. Heeft het zin?

Econoom Volckmann onderzocht in 2025 86 Steam-games, met omzet geschat via reviews en spelers. Meteen gekraakt: ongeveer 20% omzetverlies. Houdt het 12 weken stand: bijna geen verlies, want wie wou betalen, heeft gekocht. Na drie maanden heeft Denuvo dus weinig zin. Kanttekening: de studie zit achter een betaalmuur, de cijfers komen uit de samenvatting en de pers.

Rechtsonder de prijs: trager. In 2021 haperde de beschermde Resident Evil Village, terwijl de gekraakte versie vlot liep. Wie betaalde, kreeg de slechtste versie. Daarom halen veel studio's Denuvo er later uit.

Een threat model met cijfers: de verdediger koopt tijd en weet wat die waard is.""",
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
"""Waarom lukt bescherming nooit volledig? Wat de processor kan lezen, kan de eigenaar van de computer ook lezen. Een kluis bij iemand thuis, samen met de code: de bewoner kijkt er altijd in.

En de strijd is oneerlijk, zie de tabel. De verdediger beschermt alles, de aanvaller heeft één gat nodig. De verdediger moet het goed doen vóór de release, de aanvaller heeft daarna alle tijd. De verdediger mag de gebruiker niet storen, de aanvaller mag traag werken. De controles van de verdediger kosten rekentijd, bij elke start en bij elke gebruiker. De aanvaller kraakt één keer en zet de crack online: daarna gebruikt iedereen die.

In het rood: in 2001 bewezen onderzoekers rond Barak dat perfecte obfuscation in het algemeen niet bestaat. Niet dat alles makkelijk te kraken is, wel dat geen methode elk programma perfect verbergt.

Deze asymmetrie moet je kunnen uitleggen.""",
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
"""Wat werkt wel? Kijk naar games. De client is het programma op jouw toestel, de server de computer van de maker.

Links: The Division, 2016. De game meldde zelf positie en gezondheid, en de server geloofde dat, dus cheaters teleporteerden of werden onsterfelijk. Midden: in 2002 bouwden fans bnetd, een eigen server voor Battle.net, de online dienst van Blizzard, die okay zei op elke licentiecode, en de game geloofde dat ook.

Rechts in het groen: Valorant, 2020, stuurt geen posities van vijanden die je niet kan zien, dus een wallhack, een cheat die vijanden door muren toont, heeft niets te lezen. Dat kost extra rekenwerk op de server.

De les: wat de client weet, weet de cheater, en wat de client beslist, beslist de cheater. Beslissingen horen op de server. Wat betekent dat concreet voor jou als ontwikkelaar?""",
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
"""In de praktijk vijf stappen, in deze volgorde. Eén: geen geheimen in de app, geen API-sleutels, wachtwoorden of kortingscodes. Twee: beslis op de server over prijzen, rechten en licenties. Drie: strip je releases, zonder debugbestanden of source maps; één vergeten debugbestand op een PlayStation-schijf gaf fans alle namen van Diablo. Vier: maak alles herroepbaar, zodat je een gelekte sleutel kan intrekken. Gebruik tokens, tijdelijke toegangsbewijzen, die snel vervallen, en een sleutel per gebruiker in plaats van één voor iedereen. Pas vijf: obfuscation, enkel waar het loont, en meet wat het kost.

In het rode kader: de kortingscode hoort niet beter verstopt, ze hoort niet in de app. De server beslist of ze klopt.

Waarom staat obfuscation achteraan? (Laat even reageren.) Die volgorde moet je kunnen motiveren.""",
["1 geen geheimen in de app · 2 server beslist · 3 strippen · 4 herroepbaar · 5 dan pas obfuscation",
 "Kortingscode: niet verstoppen, maar op de server controleren",
 "Examen: de volgorde motiveren",
 "→ Praktijk: web- en mobiele apps"], kern=True))

# ------------ praktijk: web- en mobiele apps ------------
B.append(divider('div-web', 'Praktijk', 'Web- en mobiele apps: wat lever je eigenlijk?', 'Waar je zelf het eerst met reverse engineering te maken krijgt',
"""Tot nu toe ging het vooral over machinecode. Maar de meesten van jullie bouwen webapps en mobiele apps, en daar is reverse engineering het makkelijkst.

Vier vragen: wat ziet iemand van je webapp, wat zit er in een mobiele app, waarom is je API publiek, en hoe vaak lekken sleutels?""",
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
"""Wat ziet iemand van je webapp? Alles. F12 opent de DevTools, de handigste reverse-engineeringtool, en je JavaScript draait bij de bezoeker.

Vier tabbladen. Sources: al je JavaScript, geminificeerd, maar de accoladeknop maakt het leesbaar. Staat er een source map online, dan ziet iedereen je originele code met commentaar. Network: elke API-aanroep met parameters en tokens. Application: cookies en localStorage.

Rechts ons voorbeeld geminificeerd: functie k, klant e, maar de logica staat er nog, en AP-2026 letterlijk tussen aanhalingstekens. Minificeren maakt kleiner, het beschermt niets: niveau 2.

Tip: Create React App maakte standaard source maps in productie, Vite en Next.js niet. Kijk na wat er op je server staat. Wat ziet een bezoeker van je webapp? Dat moet je kunnen uitleggen.""",
["DevTools (F12) = gratis RE-tool die iedereen heeft",
 "Sources (+ {} pretty print), source maps = originele broncode, Network, Application",
 "Minified: korte namen, logica en teksten blijven (niveau 2)",
 "Source maps: CRA standaard aan; Vite, Next.js standaard uit: controleer je build",
 "Examen: wat ziet een bezoeker van je webapp?",
 "→ En een mobiele app?"], kern=True))

B.append(slide('kb-mobiel', 'Een mobiele app: een zip-bestand vol code',
    tabel(['Gebouwd met', 'Wat zit er in de app?', 'Hoe leesbaar?'],
          [['**Kotlin / Java** (Android)', '`classes.dex`: bytecode', 'Niveau 1: een decompiler (**JADX**) maakt er bijna de broncode van. Niveau 2 met **R8**, de optimizer van Android: de namen worden `a`, `b`, `c`'],
           ['**React Native**', 'Een JavaScript-bundel, tegenwoordig vaak als Hermes-bytecode', 'Niveau 2: de logica en de teksten blijven'],
           ['**Flutter**', '`libapp.so`: Dart, gecompileerd naar machinecode', 'Niveau 3 à 4: moeilijker, maar de teksten blijven leesbaar'],
           ['**Swift** (iOS)', 'Machinecode, door de App Store versleuteld', 'Niveau 3: op een gejailbreakt toestel te ontsleutelen, en Swift bewaart veel namen']], [20, 38, 42], 28)
    + row(card('Altijd erbij', '`AndroidManifest.xml` of `Info.plist`: de rechten van de app en vaak de adressen van servers. Plus alle **resources**: teksten, afbeeldingen, configuratiebestanden.', size=28),
          rood('Probeer het zelf', 'Een APK is gewoon een **zip**. Hernoem hem naar `.zip` en open hem. Wat je meelevert, kan iedereen uitpakken.', size=28), gap=28, align='stretch'),
"""Een APK, het installatiebestand van een Android-app, is gewoon een zip-bestand: hernoem hem naar .zip. Een IPA, hetzelfde voor de iPhone, ook. Wat erin zit, hangt af van de bouw.

Kotlin of Java levert classes.dex, bytecode. JADX is een gratis decompiler die daar bijna de originele Java-code van maakt: niveau 1. Android heeft een ingebouwde optimizer, R8, die bij een release de namen van klassen en methodes vervangt door a, b en c, zoals minificeren bij JavaScript. Dan zit je op niveau 2. React Native levert een JavaScript-bundel, vaak als bytecode voor Hermes, de JavaScript-engine van React Native, maar logica en teksten blijven: niveau 2. Flutter compileert Dart naar machinecode in libapp.so, een gedeelde bibliotheek zoals een .dll op Windows, niveau 3 à 4, met leesbare teksten.

Swift op iOS is machinecode die de App Store versleutelt, maar op een gejailbreakt toestel, een iPhone waarvan je de beperkingen van Apple hebt verwijderd, zoals rooten bij Android, haal je de ontsleutelde versie uit het geheugen. Swift bewaart ook veel namen: niveau 3.

Linksonder: het manifest, AndroidManifest of Info.plist, toont rechten en vaak serveradressen, en in de resources zitten verrassend vaak sleutels. Daarover zo meer.""",
["APK en IPA = zip-bestanden",
 "Kotlin/Java: dex-bytecode; decompiler JADX → bijna broncode (niveau 1); optimizer R8 → namen a, b, c (niveau 2)",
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
"""Je API is publiek, ook ongedocumenteerd. Met een proxy zoals mitmproxy of HTTP Toolkit, een tussenstation voor al het verkeer, zie je elk verzoek en antwoord. Bij een webapp volstaat de Network-tab. Rechts het inzicht: de server ziet niet of een verzoek van jouw app komt.

Linksonder: de app vraagt bestelling 1042 op. Stuur 1043 en zie je andermans bestelling, dan checkt de server wel of je ingelogd bent, maar niet van wie de bestelling is. Een hotel dat je sleutelkaart checkt, maar niet voor welke kamer. Dat is BOLA, Broken Object Level Authorization, nummer 1 in de OWASP API Security Top 10 van 2023. OWASP is een open organisatie die lijsten van de meest voorkomende beveiligingsfouten publiceert.

Certificate pinning, rechtsonder: de app aanvaardt enkel het certificaat van jouw eigen server, dus niet dat van de proxy. Dat helpt even, maar Frida zet het uit. Opnieuw never trust the client: de server controleert elk verzoek. Waarom je API publiek is en wat BOLA is, moet je kunnen uitleggen.""",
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
                      'Geen source maps online; R8 aan op Android (korte namen)',
                      'Gelekt? **Intrekken** en vervangen, niet enkel uit de code halen'], 'groen', 28), gap=32, align='stretch'),
"""Hoe vaak gaat het mis? Cybernews, een onderzoekssite, pakte eind 2024 156.080 iOS-apps uit, ongeveer 8% van de App Store: 71% bevatte minstens één geheim, al zijn de meeste onschuldig, zoals publieke sleutels. Het beveiligingsbedrijf Symantec vond in 2022 AWS-sleutels, sleutels voor de clouddiensten van Amazon, in 1.859 apps, bijna allemaal iOS, en 77% werkte nog.

Gevolgen: 19 geheime Stripe-sleutels om betalingen en terugbetalingen te beheren, en 2.218 slecht beveiligde databanken bij Firebase, de clouddatabank van Google, met 19,8 miljoen records. Bij Symantec maakte één gedeelde bibliotheek in 5 bankapps meer dan 300.000 vingerafdrukken bereikbaar. Een vingerafdruk verander je niet. En dit is gewoon uitpakken en teksten zoeken: stap één, verkennen.

Wat doe je? Geen geheime sleutels in de app; publieke zoals Firebase mogen, als de serverregels kloppen. Geheime aanroepen laat je je server doen. Geen source maps, R8 aan. Lekt er een sleutel, trek hem in, want oude versies blijven op duizenden telefoons.""",
["Cybernews (2025): 156.080 iOS-apps, 71% met minstens één geheim (meeste onschuldig)",
 "Symantec (2022): AWS-sleutels in 1.859 apps, 77% werkten",
 "19 Stripe-sleutels; 2.218 Firebase-databanken (19,8 mln records); 300.000+ vingerafdrukken",
 "Geen geavanceerde RE: uitpakken en zoeken (stap 1)",
 "Geen geheime sleutels in de app; server doet de aanroep; intrekken bij een lek",
 "→ Praktijk: GTA VI"],
    bron='Cybernews, onderzoek 10/2024 (pers 03/2025); Symantec Threat Hunter Team (01/09/2022)', case='Apps'))

# ------------ praktijk: GTA VI ------------
B.append(divider('div-gta', 'Praktijk', 'GTA VI: een console-exclusive op pc?', 'Wat gebeurt er als een console eigenlijk een pc is?',
"""Nog een praktijkblok. Op 19 november 2026 verscheen GTA VI, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two 3,79 miljard dollar op dag 1, de grootste entertainmentlancering ooit. Geen pc-versie aangekondigd.

Binnen twee weken: een gelekte Xbox-versie, fans met AI-agents, en bijna 14.000 projecten van GitHub gehaald. Let op: veel beweringen zijn ongecontroleerd, ik zeg telkens wie iets beweert.""",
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
"""De tijdlijn. Op 19 november, de releasedag, zette Cyberleek een Xbox-versie van 209 gigabyte online, eerst zonder het hoofdprogramma. Xbox-games zijn versleuteld en niet bekend te kraken, dus het lek kwam waarschijnlijk van binnenuit.

Op 21 november startte een scholier, naar eigen zeggen 15, het project Leonida op GitHub. De Discord groeide naar bijna 180.000 leden. Op 23 november lekte het hoofdprogramma.

Op 24 november de eerste takedown: Take-Two vroeg GitHub om Leonida en 3.007 kopieën te verwijderen; de projectleider schreef: I quit guys, I'm sorry. Van 1 tot 3 december volgden 21 verzoeken voor ongeveer 10.900 projecten. Samen 22 verzoeken en bijna 13.900 projecten, vooral forks, kopieën van een project op GitHub.""",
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
"""Waarom zo snel, terwijl een port van een PlayStation 3-game, een versie voor een ander platform, jaren werk is? De PlayStation 3 had een andere processor, dus elke instructie moest vertaald worden. Een Xbox Series heeft een x86-processor van 64 bits zoals je laptop: de code draait gewoon.

Wat rest: de Xbox-functies voor geheugen, bestanden en controller nabootsen, zoals Wine dat doet met Windows op Linux, en 26.503 shaders vertalen, kleine programma's voor de grafische kaart, voorgecompileerd voor de consolechip.

Rechts waarom het nog niet lukt: in één project zonken alle boten, omdat de golven op de grafische kaart berekend werden maar de natuurkunde die nooit zag. Zo'n fout vind je enkel door te spelen.

En Leonida meldde dat alle vertaalde shaders door de controle kwamen, maar die kijkt enkel of code geldig is. Zoals een spellingscontrole. Geldig is niet hetzelfde als juist.""",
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
"""Kijk naar de rechterkolom: wie zegt het? Leonida toonde de openingsbeelden, dan een zwart scherm. Een ander project committe "Run GTA 6 from first boot into the world", maar een commitbericht is geen bewijs. Een derde maker claimt 26 tot 30 beelden per seconde op een RTX 5070 met framegeneratie, waarbij de grafische kaart extra tussenbeelden verzint, dus minder echte beelden, in de open wereld 6 tot 14. Het eerlijkste project schrijft: Full-game startup is unverified. Niets onafhankelijk nagemeten.

AI: een opvolger van Leonida spreekt van automated workers under a lead, en een analyse telde 9.404 pull requests in 71 uur, ook ongecontroleerd. De hype: een virale video bleek GTA V, en nep-projecten op GitHub installeerden wachtwoordstelers.

Vraag altijd: wie zegt dit, over welk bestand, en hoe controleer ik het? En voer nooit code uit omdat ze belooft wat je graag wil.""",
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
"""Take-Two stuurde 22 DMCA-verzoeken aan GitHub. De DMCA is een Amerikaanse auteurswet waarmee je een platform vraagt inbreukmakende inhoud weg te halen.

Take-Two schreef dat de projecten gelekte bestanden decompileerden, vertaalden en hercompileerden tot een pc-versie, nog voor de eigen commerciële release, terwijl er officieel geen pc-versie is aangekondigd. GitHub vond geen gekraakte beveiliging, geen gamecode, geen kraaktool, maar verwijderde toch op grond van auteursrecht: gebouwd om met gestolen bestanden te werken.

Drie lessen. Bescherming: de Xbox-versleuteling werd niet gekraakt, het lek kwam eromheen. Techniek: dezelfde processor is het makkelijke deel, en geldig is niet juist. Recht: in Europa mag reverse engineering soms, maar enkel met een rechtmatig verkregen programma, dus niet met een lek. Projecten met een zelf gekochte game staan nog online. Daar komen we op terug bij het recht.""",
["22 verzoeken; Take-Two: 'decompile, translate, and recompile … prior to commercial release'",
 "GitHub: geen kraaktool, wel auteursrecht (gestolen bestanden)",
 "Bescherming: niet gekraakt, lek kwam eromheen",
 "Techniek: zelfde processor makkelijk; geldig ≠ juist",
 "Recht: enkel met een rechtmatig exemplaar",
 "→ Deel 5: het gereedschap"],
    bron='github.com/github/dmca: 2026-11-24-take-two.md, 2026-12-01-take-two*.md, 2026-12-03-take-two*.md', case='Games'))

# ------------ deel 5: gereedschap ------------
B.append(divider('div-tools', 'Deel 5', 'Het gereedschap', 'Welke tool voor welk bestand?',
"""Deel 5: het gereedschap. Je moet geen tools van buiten kennen, wel weten dat elk soort bestand ander gereedschap vraagt, wat de grote namen zijn en hoe zo'n tool eruitziet.

Ons voorbeeld is Ghidra, gratis en van de NSA. De vraag: welke tool voor welk bestand?""",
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
"""De slide om te onthouden. Voor Java en Android geven JADX of CFR bijna de originele code terug, voor C# ILSpy en dnSpy: niveau 1, de bytecode bevat genoeg informatie.

Voor machinecode uit C, C++ of Rust zet een disassembler bytes om naar assembly, en maakt een decompiler daar pseudocode van. Ghidra is de bekendste gratis tool, IDA de commerciële standaard, Hopper goedkoper.

Draaiende programma's bekijk je met een debugger of met Frida, dat functies onderschept. Wireshark toont het netwerkverkeer, BinDiff toont wat een update veranderde.

De rode zin: hoe hoger op de ladder, hoe minder de tool teruggeeft. Op het examen moet je bij een bestand het soort tool kunnen kiezen.""",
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
"""Vijf namen voor machinecode. IDA Pro, sinds de jaren negentig de standaard, komt van Hex-Rays uit Luik: Belgisch, wereldwijd gebruikt door inlichtingendiensten, antivirusbedrijven en onderzoekers. Beste decompiler, 1.099 tot 8.599 euro per jaar, met een beperkte gratis versie. Ghidra, van de NSA, is gratis, open source sinds 2019, bijna even goed en geschikt voor teams.

Binary Ninja, van Vector 35 uit 2016, kost een paar honderd dollar en is makkelijk uit te breiden. Hopper kost ongeveer 100 dollar, voor macOS en Linux, en gebruikten wij voor de metingen. Radare2, sinds 2006, is gratis en open source op de commandoregel, met Cutter als grafische schil.

Linksonder: ze doen allemaal hetzelfde, van machinecode naar assembly naar pseudocode, met functies, teksten en oproepen. Ze verschillen in decompilerkwaliteit, processors en prijs.""",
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
"""De NSA, de Amerikaanse inlichtingendienst voor communicatie en computers, bouwde Ghidra vanaf begin jaren 2000 om malware en buitenlandse software te analyseren. In maart 2017 lekte het bestaan via WikiLeaks, in Vault 7, een grote verzameling gelekte documenten over de hacktools van de CIA. In maart 2019 gaf de NSA het weg op de RSA Conference, een grote beveiligingsconferentie. In april 2019 volgde de broncode op GitHub onder Apache 2.0, een open-sourcelicentie. In 2026 zit het aan versie 12, en een AI-agent bedient het via MCP, het protocol waarmee een agent tools oproept, met bv. GhidraMCP, de eerste trend verderop in deze les.

Waarom weggeven? Volgens de NSA: meer malware-analisten, een gemeenschap die de tool verbetert, en studenten die later misschien bij de NSA werken.

Een achterdeur? Een dag na de release opende Ghidra in debugmodus een netwerkpoort voor commando's van buiten. Een fout, snel opgelost, en ontdekt omdat iedereen kon kijken. Open source is niet vanzelf veilig, wel controleerbaar.""",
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
"""Ons gestripte kortingsprogramma in Ghidra, vereenvoudigd nagetekend. Links de functies: zonder naamkaartjes heten ze FUN plus het startadres. Enkel strcmp en printf houden hun naam, want het besturingssysteem moet ze vinden.

In het midden de assembly: laad een getal, vergelijk met 0x64, roep strcmp op. 0x64 is hexadecimaal voor 100.

Rechts de decompiler. In het rode kader wat weg is: geen bereken_korting, de klant heet param_1, en punten is het geheugen 8 bytes na de klant, want velden liggen als vakjes na elkaar. 25 staat er als 0x19.

In het groene kader wat blijft: de logica, meer dan 100 punten geeft 10%, de juiste code 25%, en AP-2026 leesbaar. Daarna geeft een analist stap voor stap zelf namen, en precies daar helpt AI tegenwoordig.""",
["Functies: geen namen, Ghidra verzint FUN_adres; strcmp, printf blijven",
 "Assembly: cmp met 0x64 = 100",
 "Decompiler: param_1, param_1 + 8, 0x19 = 25",
 "Gebleven: logica en de tekst \"AP-2026\" → geen geheimen in de app",
 "Analist geeft zelf namen; daar helpt AI",
 "→ Praktijk: Adobe"]))

# ------------ praktijk: Adobe ------------
B.append(divider('div-adobe', 'Praktijk', 'Adobe: software die blijft leven', 'Hoe herbouw je een programma dat zijn maker heeft opgegeven?',
"""Nog een praktijkblok: software die blijft leven. Hoe herbouw je een programma dat zijn maker heeft opgegeven?

Volgens de Video Game History Foundation is 87% van de klassieke games uit de Verenigde Staten niet meer te koop. Bewaart de maker het niet, dan blijft enkel reverse engineering over. We bekijken twee voorbeelden van Adobe: Flash en Photoshop.""",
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
"""Flash was jarenlang overal, en een van de grootste beveiligingsproblemen van het web. In 2015 lekten de tools uit van een Italiaans bedrijf dat spionagesoftware verkocht, met drie onbekende Flash-lekken. Alle drie geheugenfouten, precies wat de Rust-compiler weigert.

Adobe stopte op 31 december 2020 met Flash Player, en op 12 januari 2021 weigerde het zelf nog iets af te spelen.

Vrijwilligers bouwden Ruffle: Flash Player herschreven in Rust, via WebAssembly in elke browser, zonder uitbreiding. Het Internet Archive gebruikt het, de extensie heeft meer dan een miljoen gebruikers, en in november 2026 zette itch.io, een site voor indiegames, 2.581 Flash-games weer online. Ruffle bouwt nu 82% van de functies na, tegenover 25% in 2023.

Hoe bouw je zoiets na zonder Flash te decompileren? Dat zien we op de volgende slide.""",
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
"""Ruffle werkt in vier stappen, bovenaan. Een klein Flash-testprogramma schrijft tekst uit. Dat draait in de echte Flash Player, de uitvoer wordt bewaard, en dan draait het in Ruffle. Exact gelijk? Dan klopt het. Zo niet, dan is er een fout, of een rare eigenschap van Flash om na te bootsen. Meer dan 4.500 tests draaien bij elke wijziging.

Linksonder de hoofdregel: it is strictly forbidden to decompile Flash Player. Enkel kijken wat het doet, nooit hoe het vanbinnen werkt: black-box reverse engineering. Dat komt terug in de laatste trend.

Rechtsonder: echte games zijn de strengste test. Eén gemist detail gaf een zwart scherm in een typespel, of te dikke lijnen in Club Penguin.""",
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
"""Photoshop draait niet op Linux. Wine vangt de oproepen van een Windows-programma op en handelt ze af op Linux, maar de installer van Photoshop is gebouwd met de engine van Internet Explorer, en die bootste Wine net niet goed genoeg na. In januari 2026 repareerde een ontwikkelaar die verschillen, en nu installeert Photoshop gewoon.

Wine's regel, linksonder: niet disassembleren, geen gelekte broncode. Testprogramma's meten op een echte Windows-computer wat er gebeurt, en Wine moet hetzelfde doen. De reviewer: if tests pass on Windows reliably, it means the behavior is correct.

Herken je het? De methode van Ruffle: het origineel is de scheidsrechter.

Daarmee zijn we klaar voor de trends. De eerste: AI-agents als reverse engineers.""",
["Installer gebruikt de browser-engine van Windows; Wine bootste die niet goed na",
 "Jan. 2026: verschillen gerepareerd; installer werkt",
 "Regel van Wine: niet disassembleren, enkel testen tegen echt Windows",
 "Zelfde methode als Ruffle: het origineel is de scheidsrechter",
 "→ Trend 1: AI-agents"],
    bron='github.com/ValveSoftware/wine/pull/310; Wine Clean Room Guidelines', case='Adobe'))
