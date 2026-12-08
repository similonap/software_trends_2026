# Ingesproken versie (ongeveer 2 uur)
Spreektekst voor tweedejaarsstudenten Toegepaste Informatica, ingesproken met ElevenLabs (model eleven_v4, stem Andie) en gemonteerd met HyperFrames. Video: `ingesproken-reverse-engineering-2026.mp4`. Bron: `ingesproken/script.md`; dit bestand wordt gegenereerd door `ingesproken/bouw_video.py`.

## 0:00:00 – Slide 1: Software Trends

Welkom bij deze les van Software Trends. Het onderwerp is reverse engineering. Dat betekent: een afgewerkt programma onderzoeken om te begrijpen hoe het werkt, zonder dat je de broncode hebt.

Wat bedoel ik met een afgewerkt programma? Denk aan een app die je downloadt, of een game die je installeert. Dan krijg je niet de code van de ontwikkelaar, maar een bestand dat je computer kan uitvoeren. De vraag van deze les is: hoeveel kan je uit zo'n bestand nog terughalen?

Eerst een geruststelling. Je hebt geen voorkennis nodig van assembly, van C of van speciale tools. We blijven bij de ideeën, en elk nieuw begrip leg ik uit wanneer het opduikt. We maken het concreet met verhalen uit de praktijk: games die fans opnieuw opbouwden, kopieerbeveiliging en cheats, een gelekte GTA 6, en een Photoshop-kloon die door AI-agents geschreven werd.

Door de hele les loopt één rode draad. Compileren gooit veel informatie weg, maar nooit het gedrag van het programma. Wie genoeg tijd heeft, kan dat gedrag terugvinden. En AI maakt die tijd korter.

## 0:01:13 – Slide 2: Agenda

Zo ziet de les eruit.

We beginnen met de basis van Rust, en met de vraag waarom zoveel bedrijven hun software nu naar Rust herschrijven. Dat lijkt misschien een omweg. Maar Rust is een van de moeilijkste talen om terug te lezen, en het komt de hele les terug. Daarna bekijken we wat reverse engineering precies is, waarom het zo moeilijk is, en waarom de ene programmeertaal veel opener is dan de andere.

Dan de verdediging: kan je je eigen software beschermen? We kijken wat iemand van jouw webapp, je mobiele app en je API kan zien. Met GTA 6 zien we hoe het bij een grote game loopt. Daarna het gereedschap, en wat er gebeurt met software van Adobe wanneer Adobe ermee stopt.

We eindigen met twee trends. Eerst AI-agents die zelf reverse engineeren. Dan programma's nabouwen zonder ooit in de code te kijken. En helemaal op het einde: wat mag er eigenlijk volgens de wet?

Nog iets praktisch over de slides. Staat er rechtsboven in het rood Kernbegrip, dan is dat examenstof. Een blauw label CASE betekent een voorbeeld uit de praktijk. De cijfers daarvan moet je niet kennen. Het begrip dat ze tonen, wel.

## 0:02:30 – Slide 3: Het lopende voorbeeld: een geheime kortingscode

Eerst een klein voorbeeld, want dat komt de hele les terug.

Stel: een webshop-app berekent korting. Heb je meer dan honderd klantenpunten, dan krijg je tien procent. En wie de geheime code AP 2026 kent, krijgt er nog vijfentwintig procent bij.

Links staat de code, in de taal C. Je hoeft geen C te kennen om dit te lezen. Lees het gewoon als pseudocode. Op regel drie begint de korting op nul. Op regel vier kijken we of de klant meer dan honderd punten heeft. Zo ja, dan komt er tien bij. Op regel zes vergelijkt de functie strcmp twee teksten: de code die de klant intypte, en de tekst AP 2026. Zijn ze gelijk, dan komt er vijfentwintig bij. Twee keer een if, en één keer twee teksten vergelijken. Meer is het niet.

Dan de vraag van deze les. Iemand heeft enkel de geïnstalleerde app, niet deze broncode. Kan die persoon de geheime code vinden? Wat denk jij? Denk daar even over na.

Het korte antwoord is ja. De rest van de les gaat over hoe dat gaat, waarom het in de ene taal veel moeilijker is dan in de andere, en wat je als ontwikkelaar kan doen. Eén ding verklap ik al: de code beter verstoppen is niet het antwoord.

## 0:03:54 – Slide 4: Reverse engineering in het wild

Voor we de theorie induiken: dit is geen droog onderwerp. Reverse engineering gebeurt elke dag, in software die je kent. Op het scherm zie je zes voorbeelden die later in de les terugkomen.

Linksboven GTA Online. Een speler ergerde zich aan zes minuten laadtijd, vond de oorzaak zonder broncode, en maakte het laden 70 procent korter. Rockstar gaf hem daarvoor tienduizend dollar. Daarnaast Super Mario 64. Fans schreven de broncode opnieuw, zo precies dat er byte per byte exact dezelfde game uitkomt. Dan GTA 6. Daarvan lekte een Xbox-versie, en twee weken na de release draaide die half op pc. Take-Two liet daarop 13.900 projecten offline halen.

Onderaan Flash. Adobe stopte ermee, en vrijwilligers bouwden de speler na in Rust. PhotoCraft is een Photoshop-kloon, geschreven door AI-agents, zonder in de code van Adobe te kijken. En bij Denuvo rekende een econoom uit wat drie maanden kopieerbeveiliging in games echt oplevert.

Bij elk van die verhalen zie je later rechtsboven het blauwe label CASE.

## 0:05:14 – Slide 5: De basis van Rust

Dan het eerste deel: de basis van Rust.

Waarom Rust, in een les over reverse engineering? Om twee redenen. Ten eerste is Rust een van de populairste nieuwe talen voor systeemsoftware. Windows, Linux, Android en de grote browsers gebruiken het al. Ten tweede is een gecompileerd Rust-programma een van de moeilijkste dingen om terug te lezen. Als we begrijpen waarom, begrijpen we meteen veel over reverse engineering.

## 0:05:45 – Slide 6: Wat is Rust?

Rust is een gecompileerde taal, net als C en C plus plus. Wat betekent dat, gecompileerd?

De processor in je computer begrijpt geen Rust en geen Java. Hij begrijpt enkel machinecode: lange reeksen getallen, waarbij elk getal staat voor een heel kleine opdracht, zoals tel deze twee getallen op, of spring naar een andere plaats. Een compiler is het programma dat jouw leesbare code op voorhand vertaalt naar zulke machinecode. Dat vertaalde bestand geef je dan aan de gebruiker.

Het grote verschil tussen Rust en C zit in één belofte: Rust is geheugenveilig, zonder garbage collector.

Wat bedoelen we met geheugen? Een programma dat draait, bewaart zijn gegevens in het werkgeheugen van de computer. Het programma vraagt een stukje geheugen, gebruikt het, en moet het daarna teruggeven. Dat teruggeven noemen we vrijgeven, of opruimen.

Kijk nu naar de tabel. In C doe je dat opruimen zelf. Vergeet je het, dan lekt je programma geheugen: het neemt steeds meer plaats in. Gebruik je een stuk geheugen nog nadat je het vrijgegeven hebt, dan heb je een beveiligingslek, want intussen kan daar iets anders staan. Zulke geheugenfouten zijn de oorzaak van een groot deel van alle lekken in Windows en Chrome. En het venijnige is: zo'n programma compileert gewoon. Het crasht of lekt pas later.

Java en C sharp lossen dat op met een garbage collector: een stuk software dat tijdens het draaien opruimt wat niet meer gebruikt wordt.

Rust kiest een derde weg. De compiler controleert vooraf wie eigenaar is van welk stuk geheugen, en voegt zelf de code toe om het op te ruimen. Gebruik je geheugen fout, dan compileert je programma gewoon niet.

Voor deze les is de laatste rij het belangrijkst. Java en C sharp leveren bytecode. Dat is een tussenvorm, die pas op de computer van de gebruiker verder vertaald wordt, en daarin staan de namen en types nog. C en Rust leveren machinecode: enkel instructies voor de processor. Onthoud dat goed. Het bepaalt straks hoe makkelijk iemand je programma kan teruglezen.

Dit moet je kunnen uitleggen: de drie manieren van geheugenbeheer, naast elkaar.

## 0:08:02 – Slide 7: Ownership en borrowing

Het hart van Rust bestaat uit twee regels.

Links zie je de eerste: ownership, of eigenaarschap. Elke waarde heeft precies één eigenaar. Verdwijnt de eigenaar, dan wordt de waarde opgeruimd. Op regel twee maken we een tekst Noor, en a is de eigenaar. Op regel drie geven we die tekst door van a aan b. In Java zouden a en b daarna allebei naar hetzelfde object wijzen. In Rust verhuist het eigendom: b is nu de eigenaar, en a is ongeldig. Wie a toch nog gebruikt, zoals op regel vier, krijgt een compileerfout.

Waarom zo streng? Als a en b allebei eigenaar waren, zouden ze op het einde allebei dezelfde tekst opruimen. Hetzelfde stuk geheugen twee keer vrijgeven, dat is in C een klassiek beveiligingslek.

Rechts de tweede regel: borrowing, of lenen. Je kan een waarde ook uitlenen. Om te lezen gebruik je een ampersand, dat zie je op regel drie. Om te schrijven gebruik je ampersand mut, op regel vijf. De regel is: veel lezers tegelijk, of één schrijver, maar nooit allebei. Denk aan een gedeeld document. Iedereen mag tegelijk lezen, maar wie schrijft, doet dat alleen. Anders lees je een zin die iemand op dat moment aan het veranderen is. De compiler controleert dat voor jou.

En nu het belangrijkste voor deze les. Wat blijft daarvan over in het gecompileerde programma? Niets. Al die controles zijn bewijzen voor de compiler, en daarna verdwijnen ze. In de machinecode is een lening gewoon een adres: een nummer dat zegt waar in het geheugen iets staat, zoals een huisnummer in een straat. Wie het programma later terugleest, ziet geen eigenaars en geen leningen meer. Enkel adressen.

Ownership en borrowing uitleggen, en zeggen wat ervan overblijft: dat is examenstof.

## 0:09:59 – Slide 8: Geen null: Option en Result

Een tweede idee uit Rust: er bestaat geen null.

In Java of C sharp kan een variabele null zijn: er zit dan gewoon niets in. Vergeet je dat te controleren, dan crasht je programma met de beruchte null pointer exception.

Rust lost dat anders op. Wil een functie zeggen dat er misschien geen waarde is, dan geeft ze een Option terug. Dat is ofwel Some, met een waarde erin, ofwel None. In het voorbeeld vragen we het zesde element van een lijst met maar twee elementen. Dat geeft None, en het programma drukt af: geen zesde klant.

Kan een functie mislukken, dan geeft ze een Result terug: Ok met het resultaat, of Err met een foutmelding. Bovenaan zie je de functie deel. Delen door nul geeft hier dus Err, met de tekst delen door nul.

Met match behandel je elk geval apart. Het lijkt een beetje op een switch in Java. Het verschil is dat de compiler controleert dat je er geen enkel geval vergeet. Een vergeten null kan zo gewoon niet voorkomen.

En voor reverse engineering? Ook deze types verdwijnen bij het compileren. Wat overblijft, zijn getallen in het geheugen. Wie het programma terugleest, moet zelf herkennen dat die getallen ooit een Option of een Result waren.

## 0:11:18 – Slide 9: Waarom Rust? Vergeleken met andere talen

We kennen nu de bouwstenen: ownership, borrowing, Option en Result. Waarom is Rust zo interessant, vergeleken met de talen die je al kent?

De zin bovenaan vat het samen. Rust is de enige gangbare taal die zo snel is als C, en tegelijk geheugenveilig.

Kijk naar de tabel, rij per rij. C en C plus plus zijn snel en hebben geen garbage collector, maar ze zijn niet geheugenveilig. Daarom zitten ze in besturingssystemen, browsers en games: daar telt elke milliseconde. Zig is een nieuwere taal in dezelfde hoek. Veiliger dan C, maar niet geheugenveilig.

Go, Java en C sharp zijn wel geheugenveilig, maar ze hebben een garbage collector. Java en C sharp hebben ook nog een runtime nodig: een extra programma dat mee moet draaien om de bytecode uit te voeren. Dat is prima voor een server. Maar niet voor een kernel, het hart van het besturingssysteem, of voor een stuurprogramma dat je grafische kaart aanstuurt.

En dan Rust, onderaan: twee keer ja. Daarom kan Rust op plaatsen komen waar tot nu toe enkel C en C plus plus konden: kernels, browsers en tools op de commandolijn.

Onderaan nog drie redenen waarom ontwikkelaars Rust graag gebruiken. Links: geen data races. Een thread is een deel van je programma dat tegelijk met de rest loopt. Twee threads die tegelijk hetzelfde stuk geheugen aanpassen, dat compileert gewoon niet. Het is dezelfde regel als bij borrowing: veel lezers of één schrijver. Dan: Rust praat met C. Je kan een Rust-functie oproepen vanuit C, en omgekeerd. Dat is cruciaal, want zo hoef je niet alles in één keer te herschrijven. En Cargo: één tool om te bouwen, te testen en bibliotheken binnen te halen, zoals npm bij JavaScript. In C en C plus plus is dat al decennia een gevecht.

Maar rechts staat de prijs. Rust is moeilijk om te leren. De compiler weigert veel programma's die in een andere taal gewoon zouden werken. En compileren duurt lang. Hoe zou jij reageren als de compiler je code tien keer na elkaar weigert? Denk daar even over na.

Rust plaatsen tegenover C en C plus plus, en tegenover talen met een garbage collector: dat moet je kunnen.

## 0:13:42 – Slide 10: Waarom herschrijft iedereen naar Rust?

Rust is dus interessant. Maar waarom zien we nu overal projecten die bestaande software herschrijven in Rust? Er zijn vier redenen, en ze komen samen.

Kijk eerst links. Zowel Microsoft als het Chrome-team kwamen tot hetzelfde cijfer: ongeveer 70 procent van de ernstige beveiligingslekken zijn geheugenfouten. Geheugen dat te vroeg vrijgegeven wordt en daarna toch nog gebruikt wordt. Dat heet use-after-free. Of buiten een lijst schrijven: een lijst heeft tien plaatsen, en je schrijft op plaats elf, bovenop gegevens die daar niets mee te maken hebben. Precies wat Rust bij het compileren tegenhoudt.

Dat is reden één, rechtsboven: veiligheid. Een hele klasse lekken verdwijnt. Niet omdat je beter oplet, maar omdat zo'n programma niet compileert.

Reden twee: de overheid duwt. Het Amerikaanse cyberagentschap CISA en de FBI vroegen makers van kritieke software om tegen 1 januari 2026 een plan te publiceren. Hoe bouw je C en C plus plus af, of hoe pak je die geheugenfouten aan? Het is geen wet, maar wel een duidelijk signaal aan wie aan de overheid wil verkopen.

Reden drie: het kan stap voor stap. Omdat Rust met C praat, kan je één module vervangen en de rest laten staan. En Google ontdekte iets verrassends: lekken zitten vooral in nieuwe code. Oude code die al jaren draait, is grotendeels uitgekuist. Dus schreef Android nieuwe code in Rust, en liet de oude staan. Het resultaat zie je links onderaan. In 2019 was 76 procent van de lekken in Android een geheugenfout. In 2025 was dat minder dan 20 procent.

Reden vier is de nieuwste: AI maakt herschrijven goedkoop. Bij Microsoft mikt een onderzoeksproject op één ontwikkelaar, één maand, een miljoen regels code omgezet. Het is een doel, geen resultaat, en Microsoft zei er snel bij dat Windows niet herschreven wordt. Maar Bun, een JavaScript-runtime, is wel echt met Claude omgezet van Zig naar Rust. Daar komen we bij de trends op terug.

De rode lijn onderaan is belangrijk. Geheugenveilig is niet hetzelfde als correct. Een rewrite moet al het gedrag van de oude versie behouden, ook de rare kantjes waar iemand op rekent. Hoe je dat controleert, is eigenlijk reverse engineering van je eigen software.

De vier redenen voor de trend naar Rust moet je kunnen opsommen en uitleggen.

## 0:16:17 – Slide 11: Wie herschrijft er al?

Wie doet dat al? Volg de tijdlijn van links naar rechts.

In 2017 schreef Mozilla de CSS-engine van Firefox opnieuw, in Rust. Dat is het deel van de browser dat berekent hoe elke pagina eruitziet. Mozilla had Rust zelf mee ontwikkeld. In 2021 begon Android nieuwe systeemcode in Rust te schrijven. Eind 2022 kwam in Linux 6.1 de eerste Rust-code in de kernel. In 2023 volgde een stuk van de Windows-kernel, een onderdeel dat GDI heet. In 2025 verving Ubuntu het commando sudo en heel wat basiscommando's door Rust-versies. En in december 2025 besloten de Linux-ontwikkelaars: Rust in de kernel is niet langer een experiment. In 2026 zagen we Bun, en de klonen van Adobe-software waar we later op terugkomen.

Onderaan drie kanttekeningen. Links: het werkt. Google mat dat Rust-code in Android per regel ongeveer duizend keer minder geheugenlekken bevat dan C en C plus plus. En Rust-wijzigingen moeten vier keer minder vaak teruggedraaid worden. Veiliger dus, en toch niet trager om te ontwikkelen.

In het midden: het is niet altijd Rust. Toen het TypeScript-team in 2025 zijn compiler wilde versnellen, koos het voor Go. De bestaande code leek veel meer op Go, en een garbage collector was voor een compiler geen probleem. Het resultaat was ongeveer tien keer sneller. Kies dus de taal die bij het probleem past, niet de taal die in de mode is.

En rechts de link met onze les. Al die rewrites leveren machinecode op, net als C. Een programma dat vroeger in Java of C sharp geschreven was en nu in Rust, is veel moeilijker terug te lezen. Waarom precies, zien we in deel drie.

## 0:18:16 – Slide 12: Wat doet de compiler met je code?

Wat doet de compiler eigenlijk met je code? Hij vertaalt in stappen, zoals je bovenaan ziet.

Je begint links met jouw Rust-code. Daarin staan namen, types en de regels van ownership. Eerst controleert de compiler of alles klopt. Gebruik je een waarde die al verhuisd is, dan stopt hij hier. Dan optimaliseert hij: hij herschrijft je code zodat ze sneller en kleiner wordt, zonder dat het resultaat verandert. Op het einde blijft machinecode over: instructies en getallen voor één soort processor.

Onderweg gebeuren drie dingen die het terugvinden van je code moeilijk maken.

Het eerste is kopiëren. Je kent generics misschien uit Java of C sharp: een lijst van gehele getallen of een lijst van teksten, met één en dezelfde code. Stel dat je in Rust een generieke functie grootste schrijft, die werkt voor gehele getallen, kommagetallen en letters. Dan maakt de compiler voor elk type een aparte kopie. Eén koekjesvorm, veel koekjes. Wie het programma terugleest, ziet dus drie functies in plaats van één.

Het tweede is verdwijnen. Een kleine functie wordt rechtstreeks ingevuld op de plaats waar je ze oproept. Dat heet inlining. Het programma wordt er sneller van. Maar de functie zelf bestaat daarna niet meer.

Het derde is toevoegen. Rust controleert bijvoorbeeld bij elke toegang tot een lijst of de index er wel binnen valt. Die controles staan niet in jouw broncode: de compiler voegt ze toe. Loopt het fout, dan stopt het programma met een panic. Dat lijkt op een exception die niemand opvangt.

Het gevolg zie je in de rode balk: wat in het gecompileerde bestand zit, lijkt niet meer op wat je geschreven hebt. Meer code, een andere vorm, en geen namen van types. Generics, inlining en panic in je eigen woorden uitleggen: dat moet je kunnen.

## 0:20:20 – Slide 13: Namen eruit: strip

En dan de namen. Een gecompileerd programma, ook wel een binary genoemd, bevat vaak nog symbolen. Zie een symbool als een naamkaartje: hier begint de functie bereken korting. De processor heeft die kaartjes niet nodig, want die springt gewoon naar een adres, een nummer. Maar voor een debugger, voor een crashrapport en voor een reverse engineer zijn ze goud waard. Met de namen weet je meteen waar bereken korting staat.

Het commando strip haalt al die naamkaartjes weg. Vergelijk het met de naambordjes van alle deuren in een gebouw halen. De kamers blijven precies hetzelfde, maar je moet zelf uitzoeken wat waar is. Is dit de keuken, of de vergaderzaal?

Rechts zie je wat dat deed in ons eigen Rust-voorbeeld. Met namen kon je bereken korting gewoon vinden. Na het strippen niet meer. Het aantal symbolen ging van 881 naar 72. Maar kijk naar de onderste rij: de machinecode bleef 221.436 bytes, tot op de byte hetzelfde. Strip verandert dus geen enkele instructie. Het programma doet exact hetzelfde. Het maakt het enkel moeilijker om te lezen.

Een praktische tip, onderaan in het rood: Rust stript standaard niet, ook niet bij een release-build. Dat moet je zelf aanzetten in het bestand Cargo.toml, met de instelling strip gelijk aan symbols.

Wat verwijdert strip wel, en wat niet? Dat moet je kunnen uitleggen.

## 0:21:59 – Slide 14: Strip vergeten: hoe Diablo terugkwam

Wat gebeurt er als je één bestand vergeet? Daar bestaat een mooi verhaal over.

Diablo is een klassieker van Blizzard uit 1996. De broncode werd nooit vrijgegeven. Maar in 1998 verscheen een Japanse versie voor de PlayStation, en op die schijf stond per ongeluk een debugbestand. Zo'n bestand maakt een ontwikkelaar om fouten te zoeken, en het hoort niet bij de versie die je verkoopt. Daarin stonden alle namen: van bestanden, functies, structuren en variabelen. Alle naamkaartjes van de vorige slide dus.

Waarom is dat zo veel waard? Namen en types raden kost maanden werk. Hier kon je ze gewoon opzoeken. Fans gebruikten dat bestand als woordenboek, en in 2018 verscheen Devilution: broncode die, gecompileerd met de oude compiler, exact de originele Diablo oplevert. Daarop bouwde DevilutionX verder. Dankzij dat project draait Diablo vandaag op Linux, macOS, telefoons en consoles. Links zie je hoe dat er vandaag uitziet: een gevecht met de Butcher, een van de bekendste vijanden uit de game.

De les voor jou als ontwikkelaar: één vergeten debugbestand in je release maakt al je strippen ongedaan. Bij een webapp is dat bijvoorbeeld een source map, een bestand dat je geminimaliseerde JavaScript terug koppelt aan je originele code. Controleer dus altijd wat je echt levert.

## 0:23:32 – Slide 15: Wat is reverse engineering?

Deel twee: wat is reverse engineering precies?

We bekijken de definitie, en waarom het nuttig is. Daarna zien we hoe je te werk gaat: met welk gereedschap, en in welke stappen. Hier komen ook een paar begrippen als machinecode, assembly en debugger terug, en die leggen we rustig uit.

## 0:23:54 – Slide 16: Wat is reverse engineering?

Eerst de definitie, bovenaan op de slide. Reverse engineering betekent: een afgewerkt product onderzoeken om te begrijpen hoe het werkt. Bij software wil het zeggen: je hebt enkel het programma, niet de broncode.

Links zie je een paar legitieme redenen. Malware analyseren, om te begrijpen wat een virus doet. Lekken vinden, ook in je eigen software. Een update vergelijken met de vorige versie, om te zien wat er gerepareerd werd. Samenwerken met een gesloten bestandsformaat of protocol. En oude software bewaren als de maker ermee stopt. Op de volgende slide gaan we daar dieper op in.

Rechts het misbruik. Met hetzelfde gereedschap kraak je licenties en kopieerbeveiliging, bouw je cheats voor online games, of maak je een product na. Hetzelfde gereedschap, een ander doel. Daarom eindigen we de les met de vraag wat mag.

En onthoud vooral de rode zin onderaan. Het doel is begrijpen, niet de originele broncode terugkrijgen. Die krijg je bijna nooit terug.

Voor het examen: de definitie, en drie legitieme redenen.

## 0:25:07 – Slide 17: Waarom is reverse engineering nuttig?

Reverse engineering klinkt als iets voor hackers en crackers. Maar het meeste reverse-engineeringwerk is volledig legaal, en vaak heel nuttig. Hier zie je zes doelen.

Beveiligen. Een antivirusbedrijf moet begrijpen wat een nieuwe malware doet, anders kan het die niet herkennen of stoppen. En wie een lek vindt voordat een aanvaller dat doet, kan het laten herstellen.

Laten samenwerken. LibreOffice kan Word-bestanden openen omdat mensen dat formaat ontrafeld hebben, lang voordat Microsoft het documenteerde. En Linux kan met Windows-netwerkschijven praten dankzij Samba. Daarover vertel ik zo meer.

Bewaren. Als een maker stopt of failliet gaat, is reverse engineering vaak de enige manier om software te laten leven. Denk aan Flash, aan oude games, maar ook aan bedrijfssoftware van een leverancier die verdwenen is.

Herstellen. Decompileren betekent: van een programma opnieuw leesbare code proberen te maken. In Europa mag wie een programma rechtmatig heeft, het decompileren om een fout te verbeteren. Dat besliste het Europees Hof in 2021, in een Belgische zaak. Selor, de dienst die toen de selectie-examens voor de federale overheid organiseerde, had software van een leverancier gedecompileerd om er fouten uit te halen. En dat mocht.

Controleren. Doet software wat ze belooft? Welke gegevens stuurt een app naar buiten? Bedriegt een auto bij de uitlaattest? Dat laatste verhaal zie je op de volgende slide.

En leren: begrijpen hoe goede software gebouwd is, en je eigen release onderzoeken zoals een aanvaller dat zou doen.

Tot slot de rode zin onderaan: het is ook een beroep. Malware-analisten, pentesters en beveiligingsonderzoekers doen dit elke dag. Een pentester is iemand die door een bedrijf betaald wordt om in te breken, zodat het bedrijf zijn zwakke plekken kent. En veel bedrijven betalen bug bounties: een beloning voor wie een lek vindt en het netjes meldt.

De legale doelen, elk met een voorbeeld: dat is examenstof.

## 0:27:18 – Slide 18: Drie keer reverse engineering voor het goede doel

Drie verhalen die tonen hoe waardevol reverse engineering kan zijn.

Links WannaCry, mei 2017. WannaCry was ransomware: malware die je bestanden versleutelt en dan losgeld vraagt om ze terug te geven. Ze versleutelde de bestanden van meer dan tweehonderdduizend computers in honderdvijftig landen. Ook Britse ziekenhuizen werden getroffen, en daar moesten operaties uitgesteld worden. Een jonge Britse onderzoeker, Marcus Hutchins, analyseerde de code. Hutchins zag dat de malware een vreemd webadres probeerde te bereiken, een adres dat niet bestond. Hutchins registreerde dat adres zelf, voor ongeveer tien dollar. En wat bleek? Zodra dat adres antwoordde, stopte de malware. Het was een noodrem, een kill switch, en de verspreiding stopte. Zonder reverse engineering had niemand die noodrem gevonden.

In het midden Dieselgate. In 2014 maten onderzoekers van een Amerikaanse universiteit dat Volkswagen-diesels op de weg veel meer uitstootten dan in het labo. Merk op: dat is black-box. Ze keken niet in de software, ze maten gewoon wat er uit de uitlaat kwam. In 2015 gaf Volkswagen toe dat het de test bedroog, voor ongeveer elf miljoen auto's. Later lazen onderzoekers de software van de motorcomputer terug, en vonden ze precies hoe het werkte: code die herkent dat de auto op een testbank staat, en dan schoner rijdt. Reverse engineering als controle op een bedrijf dat de regels omzeilde.

Rechts Samba. Begin jaren negentig wilde Andrew Tridgell een Unix-computer bestanden laten delen met Windows-computers. Er bestond geen documentatie. Dus bekeek Tridgell het netwerkverkeer, pakket per pakket, en bouwde na wat Windows deed. Vandaag zit Samba in bijna elke NAS: het netwerkopslagtoestel dat je misschien thuis of op kantoor hebt staan.

Drie keer hetzelfde gereedschap als een cracker. Maar met een ander doel: een aanval stoppen, een bedrijf controleren, en systemen laten samenwerken.

## 0:29:26 – Slide 19: Van bytes naar iets leesbaars

Hoe ga je nu van een programma naar iets wat een mens kan lezen? Lees de tabel van onder naar boven.

Helemaal onderaan staat machinecode: de bytes die de processor uitvoert. Een byte is een getal tussen nul en tweehonderdvijfenvijftig. Je schrijft het meestal in het hexadecimaal, het zestientallig stelsel, met twee tekens per byte. Daarom zie je daar groepjes van twee tekens, met cijfers en letters. Samen vormen die bytes een instructie voor de processor. Daar kan geen mens vlot iets mee.

Een disassembler vertaalt die bytes één op één naar assembly. Dat zijn leesbare instructies, met korte afkortingen. In de rij erboven staat cmp, wat staat voor compare: vergelijk een getal met honderd. Dat getal zit in w9, een register. Een register is een klein vakje in de processor zelf, waar hij de getallen bijhoudt waarmee hij op dat moment rekent. Een disassembler is betrouwbaar, want elke reeks bytes hoort bij precies één instructie. Maar hij werkt op heel laag niveau. Een kleine functie wordt al gauw tientallen regels.

Een decompiler gaat een stap verder. Die maakt er code van die op C lijkt: pseudocode. Kijk naar de tweede rij. De naam klant is arg0 geworden, het eerste argument. Het veld punten is gewoon plaats twee. En groter dan honderd is omgedraaid tot kleiner dan of gelijk aan honderd, met de twee takken van plaats gewisseld. Hetzelfde gedrag, een andere vorm.

Het belangrijkste verschil tussen de twee staat in de kaders onderaan. Een disassembler vertaalt, een decompiler reconstrueert. Een decompiler moet raden wat de variabelen zijn, welke types ze hebben, en of iets een if was of een lus. Die namen en types zijn dus verzonnen. Pseudocode is nooit de originele broncode.

Het verschil tussen een disassembler en een decompiler moet je kunnen uitleggen.

## 0:31:35 – Slide 20: Lezen of laten draaien?

Er zijn twee manieren om een programma te onderzoeken, en elk heeft zijn eigen sterktes.

Links static analysis: lezen. Je bekijkt het bestand zonder het uit te voeren, met een disassembler of een decompiler. Het voordeel is dat je alles ziet, ook code die maar zelden loopt. En het is veilig, ook bij malware, want je voert niets uit. Maar lezen heeft een blinde vlek. Teksten die versleuteld zijn, zie je enkel als onzin. En waarden die pas ontstaan als het programma draait, zoals wat de gebruiker intypt of wat een server terugstuurt, staan niet in het bestand.

Eronder een goede use case. Iemand krijgt een verdachte bijlage. Je opent ze niet, maar je leest ze: welke webadressen en bestandsnamen staan erin? Dat is veilig, en het vertelt vaak al veel. Ons eigen voorbeeld is ook zo'n geval: AP 2026 staat gewoon leesbaar in het bestand.

Rechts dynamic analysis: laten draaien. Je voert het programma uit en kijkt mee. Met een debugger pauzeer je het programma en kijk je in het geheugen. Je kent dat misschien uit je eigen ontwikkelomgeving: je zet een breakpoint, het programma stopt op die regel, en je bekijkt de waarden van je variabelen. Met een profiler zie je waar de tijd naartoe gaat. Of je bekijkt de logs en het netwerkverkeer. Zo zie je echte waarden en echt gedrag, ook wat het programma onderweg ontsleutelt.

Maar ook dit heeft een blinde vlek: je ziet enkel het pad dat op dat moment loopt. En slimme malware merkt soms dat ze in een virtuele machine draait, en houdt zich dan gewoon koest. Een virtuele machine is een nagebootste computer binnen je echte computer. Onderzoekers draaien malware daarin, zodat ze hun eigen toestel niet besmetten.

De use case eronder komt straks nog terug: GTA Online. Een speler liet de game laden met een profiler erbij, en zag zo welke twee functies alle tijd opslokten. Door te lezen zie je de code, maar niet hoeveel tijd ze kost.

In de praktijk wissel je de twee af. Door te lezen bouw je een vermoeden op. Door het programma te laten draaien, toets je dat vermoeden.

Voor het examen: de voor- en nadelen van beide, elk met een voorbeeld. Op de volgende slide zoomen we in op die blinde vlek van lezen: versleutelde gegevens.

## 0:33:55 – Slide 21: Versleuteld op schijf, leesbaar in het geheugen

Dan die blinde vlek. Stel dat je de kortingscode versleutelt in je app. Is ze dan veilig?

Een computer heeft twee soorten opslag. De schijf bewaart je bestanden, ook als de computer uitstaat. Het werkgeheugen is de plek waar een programma zijn gegevens bijhoudt terwijl het draait. Start je een app, dan wordt ze van de schijf in het werkgeheugen geladen.

Volg nu de drie stappen bovenaan. Op de schijf staat de code versleuteld. Wie het bestand leest, ziet enkel onzin.

Maar het programma moet de code van de klant ergens mee vergelijken. Op het moment dat het de geheime code nodig heeft, moet het die dus ontsleutelen. En om te ontsleutelen heeft het de sleutel nodig. Die sleutel moet dus ook in het programma zitten, of het programma moet hem kunnen berekenen.

En dan staat AP 2026 gewoon in het geheugen. Met een debugger pauzeer je het programma op het juiste moment en lees je de tekst. Of je maakt een geheugendump: een kopie van alles wat op dat moment in het geheugen staat. Vaak vind je daar ook de sleutel zelf, en dan kan je meteen alles ontsleutelen.

Is versleutelen dan zinloos? Nee. Alles hangt af van één vraag: wie heeft de sleutel?

Links het geval waarin het wél veilig is. Je laptop met BitLocker of FileVault. Dat is de ingebouwde schijfversleuteling van Windows en macOS. De sleutel komt uit je wachtwoord, of zit in een beveiligingschip in je laptop. Steelt iemand je laptop en bouwt die de schijf uit, dan ziet die persoon enkel onzin. De aanvaller heeft de sleutel niet. Natuurlijk staan je bestanden ontsleuteld in het geheugen terwijl je werkt, maar dan zit jij achter je eigen toestel. Hetzelfde geldt voor bestanden die je zelf versleutelt voor je ze in de cloud zet: de cloudaanbieder heeft de sleutel niet.

Rechts het geval waarin het niet veilig is: de aanvaller draait het programma zelf, op de eigen computer. Dan moet de sleutel mee in de app zitten. Denk aan een kortingscode, een API-sleutel of kopieerbeveiliging. Wie de app draait, heeft dus ook de sleutel. Versleutelen maakt het werk moeilijker, maar je koopt enkel tijd. Dat is precies het probleem van Denuvo, dat we straks zien.

Onthoud de rode zin. Encryptie beschermt tegen wie de sleutel niet heeft. Wie het programma draait, heeft hem. Daarom is ook hier het echte antwoord: zet het geheim niet in de app, maar laat de server beslissen.

Wanneer helpt versleutelen wel, en wanneer niet? Dat moet je kunnen uitleggen.

## 0:36:42 – Slide 22: De aanpak in vier stappen

Hoe pak je zo'n onderzoek concreet aan? In vier stappen, van links naar rechts.

Stap één is verkennen. Wat voor bestand is het: een Windows-programma, een Mac-app, een Android-app, Java? Welke teksten staan er leesbaar in? Welke bibliotheken gebruikt het, dus welke bestaande code van anderen zit erin? Dat kost een paar minuten en levert vaak al verrassend veel op.

Stap twee is zoeken. Een programma is groot, en je wil enkel het stukje dat je interesseert. Dat vind je door een spoor te volgen: een foutmelding die je op het scherm zag, een tekst, een netwerkverzoek. Je vraagt je af: waar wordt die tekst gebruikt? Daar zit de code die je zoekt.

Stap drie is begrijpen. Je leest dat stukje, je geeft functies en variabelen een zinvolle naam, en je vormt een vermoeden. Een functie die eerst nergens een naam had, noem je bijvoorbeeld controleer_code.

Stap vier is toetsen. Klopt dat vermoeden? Laat het programma draaien, verander iets en kijk wat er gebeurt.

Links onderaan zie je ons voorbeeld. Daar is stap één meteen raak. In het gecompileerde C-programma staat de tekst AP 2026 gewoon leesbaar.

En rechts nog een goede gewoonte: schrijf bij elke bewering op of je het gezien hebt, afgeleid, of gegokt. Dat onderscheid komt straks terug bij de AI-agents. De vier stappen moet je kennen.

## 0:38:15 – Slide 23: GTA Online: zes minuten laden, en waarom

Een echt verhaal met precies die vier stappen.

Begin 2021 duurde het laden van GTA Online al jaren ongeveer zes minuten. Iedereen klaagde, maar één speler wou weten waarom.

Eerst verkennen. Tijdens het laden stond één processorkern de hele tijd op honderd procent. De game was dus aan het rekenen, niet aan het wachten op het netwerk of op de schijf.

Dan zoeken. Met een profiler, een tool die toont waar een programma zijn tijd verliest, vond de speler twee functies die verantwoordelijk waren.

Dan begrijpen. De game laadde een lijst van zo'n 63.000 items uit een tekstbestand van tien megabyte. Bij elk item liep de code opnieuw door de hele resterende tekst. En elk nieuw item werd vergeleken met alle vorige. Dubbel werk dus, dat je in een les algoritmen kwadratisch zou noemen. Kwadratisch betekent: verdubbel je het aantal items, dan wordt het werk vier keer zo groot. Bij een kleine lijst merk je dat niet, bij tienduizenden items wel.

En toetsen. De speler verving beide functies door een snelle versie, en de laadtijd zakte naar één minuut vijftig. De laadtijd werd dus 69 procent korter.

Rockstar betaalde een beloning van tienduizend dollar en repareerde het daarna zelf. Een buitenstaander vond dus zonder broncode een fout die het bedrijf zelf jaren gemist had.

## 0:39:48 – Slide 24: Waarom is het moeilijk?

Deel drie. Als de geheime code gewoon leesbaar in het C-programma staat, waarom noemen we reverse engineering dan moeilijk? En waarom is een C sharp-programma bijna open, en een Rust-programma niet? We kijken wat er verloren gaat bij het compileren, en waarom sommige talen zoveel meer prijsgeven dan andere. Daar gaat dit deel over.

## 0:40:12 – Slide 25: Compileren is informatie weggooien

Dit is de kern van het hele onderwerp: compileren gooit informatie weg.

Wat verdwijnt er? Links zie je het. De namen van variabelen en functies. Types en structuren. Commentaar. Vaak zelfs waar een functie begint en eindigt, want na inlining lopen functies in elkaar over. En alle abstracties waarmee jij nadacht, zoals klassen, generics en ownership. Die bestonden enkel om jou en de compiler te helpen.

En wat blijft? Rechts. Het gedrag, want het programma moet nog altijd hetzelfde doen. Getallen zoals honderd, tien en vijfentwintig uit ons voorbeeld. Teksten, tenzij iemand ze bewust verbergt. En aanroepen naar het besturingssysteem, zoals een bestand openen of een netwerkverbinding maken. Een programma kan dat niet zelf, het moet het altijd aan het besturingssysteem vragen.

Vergelijk het met een taart. Je kan proeven wat erin zit, en een recept schrijven dat dezelfde taart oplevert. Maar de notities in de kantlijn van het originele recept krijg je nooit terug.

Daarom vindt een decompiler altijd een programma dat hetzelfde doet, maar nooit het programma dat jij geschreven hebt. Er bestaan oneindig veel broncodes die hetzelfde gedrag geven.

Wat verdwijnt en wat blijft, met voorbeelden: dat moet je kunnen uitleggen.

## 0:41:41 – Slide 26: Super Mario 64: byte per byte terug

Kan je dan toch het originele programma terugvinden? In één bijzonder geval bijna wel. Dat heet matching decompilation, en het bekendste voorbeeld is Super Mario 64.

Bovenaan zie je hoe het werkt, in vier stappen. Fans nemen één functie uit de game en schrijven er C-code voor. Tegenwoordig doet een AI dat soms ook. Die code compileren ze met de originele compiler uit 1996, met dezelfde instellingen. Dan vergelijken ze: zijn de bytes exact gelijk aan die in de game? Zo ja, door naar de volgende functie. Zo nee, herschrijven tot het past. De compiler is dus de scheidsrechter. En dat duizenden functies lang.

Waarom lukte dat net bij Mario 64? Dat zie je links onderaan. Nintendo had de eerste versies gecompileerd zonder optimalisatie. De compiler had dus nog niets gekopieerd, ingevuld of herschikt. Daardoor leek de machinecode nog sterk op de broncode.

Het resultaat geeft exact dezelfde game. Maar is het ook het programma? Nee. De namen en het commentaar zijn verzonnen door de fans. Het gedrag is gelijk, de gedachten van de ontwikkelaars niet.

In mei 2020 liet Nintendo de pc-versie die eruit voortkwam offline halen. De broncode zelf bleef online, want om die te bouwen heb je je eigen exemplaar van de game nodig. Onthoud deze aanpak: hij komt terug bij de AI-agents.

## 0:43:12 – Slide 27: De ladder: van bijna open naar heel moeilijk

Niet elke taal is even moeilijk om terug te lezen. Deze ladder helpt je redeneren.

Niveau één is bijna open. Java, Kotlin en C sharp leveren bytecode, en daarin staan de namen van klassen, methodes en velden nog. Een decompiler maakt er bijna de originele code van. Python en JavaScript lever je vaak zelfs gewoon als broncode. Open maar eens de ontwikkelaarstools van je browser, en je ziet de JavaScript van elke website.

Op niveau twee zijn de namen vervangen door a, b en c. Dat gebeurt bij geminificeerde JavaScript, waar een tool de code zo klein mogelijk maakt, en bij veel Android-apps. Maar de structuur en de teksten blijven staan.

Niveau drie zit tussenin. Go, Swift en Unity-games leveren machinecode, maar hun runtime heeft namen nodig, bijvoorbeeld voor foutmeldingen. Die namen blijven dus in het bestand. Ook WebAssembly staat hier.

Niveau vier is klassieke C en C plus plus zonder symbolen. Weinig informatie, maar er bestaan wel goede tools voor. Niveau vijf is gestripte Rust: door de kopieën, de inlining en de extra controles die we zagen, is dat nog moeilijker. En niveau zes is code die bewust omgezet is naar een eigen, geheime instructieset, zoals bij Denuvo en VMProtect. Daar komen we bij de bescherming op terug.

De les van deze slide staat in het rood: het gaat niet zozeer om de taal, maar om wat je levert. Bytecode met namen, of kale machinecode.

Een taal op de ladder plaatsen en uitleggen waarom: dat moet je kunnen.

## 0:44:54 – Slide 28: Minecraft: Java, verborgen namen en een ommekeer

Een voorbeeld van niveau één en twee: Minecraft.

Minecraft Java Edition werd vanaf 2009 geleverd met verborgen namen. Klassen en methodes heetten gewoon a, b en c. Maar Java-bytecode bewaart de structuur, de types en de teksten. De community kon dus alles lezen, en raadde de namen zelf. Voor elke nieuwe versie opnieuw. Een enorm werk.

In 2019 gaf Mojang zelf de echte namen vrij, onder een beperkte licentie. En sinds december 2025 zijn de namen zelfs helemaal niet meer verborgen. Waarom die ommekeer? Er was een enorme modding-community, mensen die zelf uitbreidingen voor de game maken, en die moesten bij elke update opnieuw raden. Het verbergen kostte meer dan het opbracht.

Let wel op, rechts in het rood: leesbaar is niet hetzelfde als open source. De licentie bleef dezelfde. Je mag de code lezen, maar je mag ze niet zomaar kopiëren.

## 0:45:57 – Slide 29: Waarom Rust zo moeilijk is, en wat het toch verraadt

En dan Rust. Waarom staat het zo hoog op de ladder? Kijk naar de twee getallen bovenaan, uit onze eigen proef. De kortingsfunctie in C is 180 bytes machinecode. Hetzelfde programma in Rust: 221.436 bytes. Dat is meer dan twaalfhonderd keer zoveel.

Hoe komt dat? Links zie je de oorzaken. Rust stopt alles in één groot bestand, ook de standaardbibliotheek. Dat is alle ingebouwde code die je gratis bij de taal krijgt, zoals de klassen voor lijsten en teksten in Java. Daarnaast maakt de compiler kopieën en vult hij functies in, zoals we in het eerste deel zagen. Hij voegt controles toe die je nooit geschreven hebt. En teksten worden soms in stukjes vergeleken, waardoor je AP 2026 niet meer als één geheel terugvindt. Je zoekt een naald in een hooiberg, en de naald is in stukken geknipt.

Maar rechts zie je dat Rust ook dingen verraadt. De foutmeldingen van panics staan in het bestand, met de namen van de bronbestanden erbij. Ook de namen van de gebruikte bibliotheken. In Rust heten die crates, vergelijkbaar met de pakketten die je met npm installeert. Verder staat er welke versie van de compiler gebruikt werd, en je herkent stukken van de standaardbibliotheek.

Microsoft gebruikt dat om malware in Rust te analyseren. Ze bouwen dezelfde bibliotheken zelf, herkennen ze in het bestand en strepen ze weg. Wat overblijft, is de code die de maker zelf geschreven heeft.

Twee oorzaken waarom Rust moeilijk is, en twee dingen die het toch verraadt: die moet je kunnen geven.

## 0:47:41 – Slide 30: Kan je je software beschermen?

Deel vier: kan je je software beschermen?

Tot nu toe zagen we dat iedereen je programma kan teruglezen, ook als het gecompileerd en gestript is. Wat kan je dan doen om het te beschermen? Wat helpt, en tegen wie? En waarom lukt het nooit helemaal? Daarover gaat dit deel.

## 0:48:02 – Slide 31: Eerst: tegen wie verdedig je?

Voor je iets beschermt, stel je één vraag: tegen wie? Dat noemen we een threat model.

Vergelijk het met je fiets. Een goedkoop slot houdt een voorbijganger tegen die het even wil proberen. Tegen een dief met een slijpschijf houdt geen enkel slot het lang vol. Je kiest je slot dus volgens de dief die je verwacht.

Kijk naar de drie soorten aanvallers bovenaan. Een nieuwsgierige gebruiker opent je app met een gratis tool en geeft het na een uur op. Een concurrent of een cracker, iemand die beveiligingen kraakt, heeft dagen tijd, ervaring en goede tools. En een gemotiveerd team heeft maanden, geld, en tegenwoordig ook AI.

Tegen de eerste helpt bijna alles. Tegen de laatste helpt niets volledig. Het realistische doel is dus niet om reverse engineering onmogelijk te maken. Het doel is de kosten verhogen en tijd winnen.

Hoeveel tijd, en wat die tijd waard is, zien we zo bij Denuvo. Onthoud intussen de rode zin: een verdediging zonder threat model is weggegooid geld. Dit moet je kunnen uitleggen: waarom begin je altijd met de vraag tegen wie?

## 0:49:18 – Slide 32: Wat kan je doen?

Wat kan je dan doen? De tabel toont vijf technieken, van goedkoop bovenaan naar duur onderaan.

Strippen en minificeren haalt de namen weg. Denk aan de naamkaartjes uit deel één: de code blijft dezelfde, maar niemand ziet nog dat een functie bereken korting heet. Dat kost bijna niets en hoort bij elke release.

Native compileren betekent: je levert geen bytecode met namen meer, maar machinecode. Bytecode, zoals bij Java en C sharp, bewaart veel namen en structuur. Machinecode is wat de processor rechtstreeks uitvoert, met veel minder informatie. Voor C sharp kan dat met NativeAOT. Zo spring je op de ladder van niveau één naar niveau vier. De prijs: grotere bestanden.

Teksten versleutelen: de code AP 2026 staat dan niet meer leesbaar in het bestand, maar wordt pas ontsleuteld op het moment dat het programma ze nodig heeft. Met een debugger zie je ze dan alsnog verschijnen. Dat zagen we in deel twee: wie het programma draait, heeft ook de sleutel.

Obfuscation maakt code bewust onleesbaar, met hetzelfde gedrag. De structuur wordt bijvoorbeeld door elkaar gehaald tot één grote lus die van stukje naar stukje springt. Stel je een kookboek voor waarin elke stap op een andere pagina staat, met telkens een verwijzing: ga nu naar pagina 87. Het gerecht blijft hetzelfde, maar het recept volgen wordt een hel. De prijs: trager, en ook voor jezelf moeilijker te debuggen.

En het zwaarste middel is virtualisatie. Je code wordt omgezet naar een eigen, geheime instructieset. Een verzonnen taal voor een processor die niet bestaat. Er zit een interpreter mee in je programma die die instructies één voor één leest en uitvoert. Een aanvaller moet dan eerst die geheime processor begrijpen. Dat is wat Denuvo doet. De prijs: alles wordt veel trager.

Wat hebben ze allemaal gemeen? Het gedrag blijft, want het programma moet nog werken. Enkel het lezen wordt duurder. Obfuscation en virtualisatie moet je kunnen uitleggen.

## 0:51:32 – Slide 33: Anti-debugging: de app kijkt terug

Er is nog een familie van technieken die je vaak tegenkomt: anti-debugging. De app kijkt terug naar wie er meekijkt.

Even opfrissen: met een debugger pauzeer je een draaiend programma, loop je er stap voor stap door, en kijk je in het geheugen. De tabel toont vier vragen die een app zich kan stellen.

Eén: hangt er een debugger aan mij? Dat kan je gewoon aan het besturingssysteem vragen. Op Windows bestaat daar zelfs een functie voor, IsDebuggerPresent. Of de app meet de tijd: wie stap voor stap door de code loopt met een debugger, is veel trager dan normaal.

Twee: is mijn code aangepast? De app berekent een controlegetal van haar eigen code, een checksum, en vergelijkt dat met de verwachte waarde. Je kent het principe van een rekeningnummer: de laatste cijfers zijn een controle op de rest. Heeft iemand een controle weggepatcht, dan klopt het getal niet meer.

Drie: draai ik op een geroote telefoon of in een emulator? Een geroote Android-telefoon is een toestel waarop de gebruiker zichzelf volledige beheerdersrechten gegeven heeft. Een emulator is een programma dat een telefoon nabootst op je computer. Bankapps controleren dat vaak. Ze zoeken naar typische bestanden en apps die op zo'n toestel staan.

Hoe omzeil je dat? Kijk naar de rechterkolom. Elke controle is zelf ook gewoon code. Je zoekt ze op, en je patcht ze weg. Patchen betekent: je past een paar bytes in het programma aan, zodat de controle bijvoorbeeld nooit meer beslist dat het programma moet stoppen. Of je gebruikt Frida. Frida is een tool die zich in een draaiend programma nestelt en functies kan onderscheppen. Zo laat je de functie altijd antwoorden: nee, er hangt geen debugger aan.

De vierde rij is anders. Met Play Integrity op Android en App Attest op iOS vraagt de app aan Google of Apple een ondertekende verklaring: dit is de echte app, op een echt toestel. En die verklaring controleert je server, niet de app zelf. Dat is veel moeilijker te vervalsen, net omdat de beslissing op de server valt. Onmogelijk is het niet, maar het is een veel sterkere drempel.

Het patroon staat linksonder: elke controle op het toestel is code, en code kan je lezen en aanpassen. Je koopt tijd, zoals bij alle bescherming.

En rechtsonder de keerzijde. Gebruikers met een geroote telefoon, die niets verkeerds doen, worden ook geweigerd. En malware gebruikt precies dezelfde trucs, om analisten en hun virtuele machines te ontwijken. Twee anti-debugtechnieken noemen, en uitleggen waarom ze geen garantie zijn: dat moet je kunnen.

## 0:54:18 – Slide 34: Denuvo: wat koopt kopieerbeveiliging?

Denuvo is de bekendste kopieerbeveiliging voor pc-games. Het combineert virtualisatie, de geheime instructieset van daarnet, met controles of er met de game geknoeid is, zoals we net zagen. En toch wordt het altijd gekraakt. Heeft het dan zin?

Een econoom, Volckmann, onderzocht dat in 2025 voor 86 games op Steam. De omzet werd geschat via het aantal reviews en spelers. Het resultaat staat bovenaan, in de twee grote getallen. Wordt Denuvo meteen gekraakt, dan verliest een game ongeveer twintig procent van zijn totale omzet. Houdt het twaalf weken stand, dan is er bijna geen verlies meer. Waarom? Wie wou betalen, heeft dan al gekocht. De conclusie: na drie maanden heeft Denuvo weinig zin meer. Een kanttekening: de studie zit achter een betaalmuur, dus deze cijfers komen uit de samenvatting en uit de pers.

En er is een prijs, rechtsonder. Spellen worden trager. In 2021 haperde de beschermde versie van Resident Evil Village, terwijl de gekraakte versie vlot liep. Wie betaald had, kreeg dus de slechtste versie. Daarom halen veel studio's Denuvo er na een tijd weer uit.

Dit is een threat model met cijfers. De verdediger koopt tijd, en weet nu ook hoeveel die tijd waard is.

## 0:55:46 – Slide 35: Het fundamentele probleem

Waarom lukt bescherming nooit volledig? Het antwoord staat bovenaan. De processor moet de code kunnen uitvoeren. En wat de processor kan lezen, kan de eigenaar van de computer ook lezen. Die bezit het slot, de sleutel én de werkplaats.

Denk aan een kluis die je bij iemand thuis zet, samen met de code, omdat die persoon de kluis elke dag moet kunnen openen. Hoe goed de kluis ook is, de bewoner kan er altijd in kijken.

Daarbovenop is de strijd oneerlijk verdeeld. Kijk naar de tabel. De verdediger moet alles beschermen, de aanvaller heeft één gat nodig. De verdediger moet het goed doen vóór de release, de aanvaller heeft daarna alle tijd van de wereld. De verdediger mag de gebruiker niet storen, de aanvaller mag zo traag en omslachtig werken als nodig. En de verdediger betaalt de prijs bij elke start van het programma, terwijl de aanvaller één keer kraakt en het resultaat deelt met iedereen.

Er is ook een wiskundig antwoord, onderaan in het rood. In 2001 bewees een groep onderzoekers rond Barak dat perfecte obfuscation in het algemeen niet kan bestaan. Dat wil niet zeggen dat alles makkelijk te kraken is. Wel dat er geen methode bestaat die elk programma perfect kan verbergen.

Deze asymmetrie moet je kunnen uitleggen.

## 0:57:09 – Slide 36: Never trust the client

Wat werkt dan wel? Daarvoor kijken we naar games. Eerst twee woorden. De client is het programma op jouw computer of console. De server is de computer van de maker, waarmee het spel verbonden is.

Links, in het rood: The Division, uit 2016. Daar meldde de game op je eigen pc zelf aan de server waar je stond en hoeveel gezondheid je had. En de server geloofde dat. Cheaters pasten die waarden gewoon aan, en konden zo teleporteren of werden onsterfelijk.

In het midden: in 2002 bouwden fans een eigen versie van de Battle.net-server van Blizzard, bnetd. Die antwoordde gewoon okay op elke licentiecode. En de game geloofde dat ook.

Rechts, in het groen: Valorant, uit 2020. Valorant draait het om. De server stuurt je computer geen posities door van vijanden die je toch niet kan zien. Een cheat om door muren te kijken heeft dan niets om te lezen. Dat kost wel extra rekenwerk op de server.

De les staat onderaan. Wat de client weet, weet de cheater. Wat de client beslist, beslist de cheater. Belangrijke beslissingen horen dus op de server. Wat betekent dat concreet voor jou als ontwikkelaar?

## 0:58:26 – Slide 37: Wat doe je in de praktijk?

Wat doe je dan in de praktijk? Vijf stappen, in deze volgorde. De volgorde is belangrijk.

Eén: zet geen geheimen in de app. Geen API-sleutels, geen wachtwoorden, geen kortingscodes. Alles wat je levert, kan gelezen worden.

Twee: beslis op de server. Prijzen, rechten en licenties controleer je daar, niet in de app.

Drie: strip je releases, en lever geen debugbestanden of source maps mee. Denk aan Diablo: één vergeten debugbestand op een PlayStation-schijf gaf fans alle namen van het spel.

Vier: maak alles herroepbaar. Lekt er toch een sleutel, dan moet je die kunnen intrekken. Werk dus met tokens die snel vervallen, en met een aparte sleutel per gebruiker. Dan kan je één gebruiker afsluiten zonder dat iedereen getroffen wordt.

En pas dan, als vijfde stap, obfuscation. Enkel op het kleine deel dat het waard is, en meet wat het kost.

Wat betekent dat voor ons voorbeeld? Kijk naar het rode kader onderaan. De kortingscode moet niet beter verstopt worden. Ze hoort gewoon niet in de app. De app stuurt de code naar de server, en de server beslist of ze klopt.

Waarom staat obfuscation helemaal achteraan, en niet vooraan? Denk daar even over na. Die volgorde moet je kunnen motiveren.

## 0:59:48 – Slide 38: Web- en mobiele apps: wat lever je eigenlijk?

Tot nu toe ging het vaak over machinecode: C, Rust, games. Maar de meesten van jullie gaan webapps en mobiele apps bouwen. En net daar is reverse engineering het makkelijkst. Dit is waar je zelf het eerst mee te maken krijgt.

In dit praktijkblok bekijken we vier dingen. Wat ziet iemand van je webapp in de browser? Wat zit er in een mobiele app? Waarom is je API eigenlijk publiek? En hoe vaak gaat het in het echt mis met sleutels in apps?

## 1:00:20 – Slide 39: Een webapp: je levert de broncode mee

Begin bij een webapp. Wat ziet iemand daarvan? Alles. Druk in je browser op F12 en je opent de DevTools: de handigste reverse-engineeringtool die er bestaat, en iedereen heeft hem al. Je JavaScript draait in de browser van de bezoeker, dus de bezoeker kan het ook lezen.

Links zie je de vier tabbladen die tellen. In Sources staat al je JavaScript. Die is meestal geminificeerd: spaties en regeleinden weg, en korte namen. Maar met de knop met de accolades maak je die meteen weer netjes leesbaar.

Heb je een source map meegeleverd, dan is het nog makkelijker. Een source map is een bestand dat de geminificeerde code terugkoppelt aan je originele bestanden. Handig om te debuggen, maar staat ze online, dan ziet iedereen je originele broncode, met je namen en zelfs je commentaar.

In Network zie je elke aanroep naar je API: welke adressen, welke parameters, welke tokens. En in Application zie je wat de app bewaart in cookies en localStorage.

Rechts ons kortingsvoorbeeld, zoals het in een geminificeerde bundel zou staan. De functie heet k, de klant heet e. Maar de logica staat er nog: meer dan honderd punten geeft tien. En de geheime code AP 2026 staat er letterlijk, tussen aanhalingstekens. Minificeren maakt je bestand kleiner. Het beschermt niets. Het is niveau twee op de ladder.

En een praktische tip, rechtsonder. Of je source maps online komen, hangt af van je build-tool. Create React App maakte ze standaard mee aan in productie. Vite en Next.js doen dat standaard niet. Kijk dus na wat jouw build doet, en wat er echt op je server staat.

Wat ziet een bezoeker van je webapp? Dat moet je kunnen uitleggen.

## 1:02:19 – Slide 40: Een mobiele app: een zip-bestand vol code

Dan mobiele apps. Een Android-app, een APK, is eigenlijk gewoon een zip-bestand. Hernoem hem naar punt zip en je kan hem openen, zoals rechtsonder staat. Een iPhone-app, een IPA, is dat ook. Wat je meelevert, kan iedereen uitpakken.

Wat je erin vindt, hangt af van hoe de app gebouwd is. Kijk naar de tabel.

Een gewone Android-app in Kotlin of Java bevat een bestand classes punt dex: bytecode, net als bij Java op je laptop. Met JADX krijg je bijna de originele broncode terug. Niveau één op de ladder. Zet je R8 aan, de optimizer van Android, dan worden de namen korter, en zit je op niveau twee.

Een React Native-app is in JavaScript geschreven, en bevat dus een JavaScript-bundel. Tegenwoordig is die vaak omgezet naar bytecode voor Hermes, de JavaScript-motor van React Native. Maar de logica en de teksten blijven: niveau twee.

Flutter compileert Dart naar echte machinecode, in een bestand libapp punt so. Dat is een stuk moeilijker, niveau drie à vier. Maar de teksten blijven leesbaar.

En een iOS-app in Swift is machinecode, die de App Store bovendien versleutelt. Klinkt veilig, maar op een gejailbreakt toestel haal je de ontsleutelde versie gewoon uit het geheugen. Jailbreaken is voor de iPhone wat rooten is voor Android: jezelf volledige controle geven over het toestel. Denk aan de slide over versleuteling: wie het programma draait, heeft de sleutel. En Swift bewaart veel namen, zoals we op de ladder zagen. Niveau drie dus.

Linksonder: bij elke app zit ook een manifest. Op Android heet dat AndroidManifest, op iOS Info punt plist. Daarin staan de rechten die de app vraagt, zoals toegang tot je camera of je locatie, en vaak de adressen van de servers. En alle resources: teksten, afbeeldingen en configuratiebestanden. Daar vind je verrassend vaak sleutels in. Daarover zo meer.

## 1:04:30 – Slide 41: Je API is publiek, ook als je ze niet documenteert

En dan het belangrijkste deel van een web- of mobiele app: de API erachter. De app praat met je server via HTTP-verzoeken.

Veel ontwikkelaars denken: mijn API is niet gedocumenteerd, dus niemand kent hem. Maar bovenaan zie je hoe makkelijk je meekijkt. Je zet een proxy op je laptop, zoals mitmproxy of HTTP Toolkit, en laat je telefoon daarlangs surfen. Een proxy is een tussenstation: al het verkeer gaat erdoor, en jij leest mee. Dan zie je elk verzoek dat de app stuurt, en elk antwoord van de server. Bij een webapp heb je zelfs geen proxy nodig: de Network-tab van daarnet doet hetzelfde.

En het belangrijkste inzicht, rechts in het schema: de server kan niet zien of een verzoek van jouw app komt. Elk verzoek kan ook met de hand gemaakt worden.

Linksonder een voorbeeld. De app vraagt bestelling 1042 op, met het token van de ingelogde gebruiker. Wat als je hetzelfde verzoek stuurt, maar met 1043? Krijg je dan de bestelling van iemand anders te zien, dan controleert de server wel of je ingelogd bent, maar niet van wie die bestelling is. Het is alsof een hotel controleert dat je een sleutelkaart hebt, maar niet voor welke kamer. Dat heet Broken Object Level Authorization, afgekort BOLA. Het staat op nummer één in de OWASP API Security Top 10 van 2023. Het is dus niet exotisch: het is de meest voorkomende fout in API's.

Rechtsonder: kan je dat meekijken niet tegenhouden? Met certificate pinning vertrouwt je app enkel het certificaat van jouw eigen server. Zo'n certificaat is het digitale identiteitsbewijs van een server bij een HTTPS-verbinding. Maar met Frida, de tool van daarnet, zet je die controle in de app gewoon uit. Het koopt tijd, meer niet.

Dit is opnieuw never trust the client. Net zoals bij de kortingscode: de server moet bij elk verzoek zelf controleren of het mag. Waarom je API publiek is, en wat BOLA is, moet je kunnen uitleggen.

## 1:06:46 – Slide 42: Sleutels in apps: hoe vaak gaat het mis?

Hoe vaak gaat dat nu echt mis? Twee onderzoeken.

Links: Cybernews pakte eind 2024 156.080 iOS-apps uit, ongeveer acht procent van de hele App Store. In 71 procent stond minstens één geheim in de code: een sleutel, een wachtwoord, een adres van een databank. Eerlijkheidshalve: de onderzoekers zeggen zelf dat de meeste daarvan onschuldig zijn, zoals publieke sleutels die mogen gekend zijn. Maar niet allemaal.

Rechts: Symantec vond in 2022 sleutels voor Amazon Web Services, de clouddienst van Amazon, in 1.859 apps, bijna allemaal voor iOS. Bij 77 procent werkten die sleutels nog, en gaven ze toegang tot privégegevens in de cloud.

Linksonder wat ze daarmee konden. Bij Cybernews: negentien geheime sleutels van Stripe, een betaaldienst. Daarmee kan je betalingen beheren en terugbetalingen doen. En 2.218 Firebase-databanken die slecht beveiligd waren, met samen 19,8 miljoen records. Bij Symantec deelden vijf bankapps dezelfde bibliotheek van een leverancier. Via de sleutel daarin waren meer dan 300.000 digitale vingerafdrukken van klanten bereikbaar. Een wachtwoord kan je veranderen. Een vingerafdruk niet.

Merk op: dit is geen geavanceerd reverse engineering. Het is de app uitpakken en zoeken naar teksten. Stap één van de aanpak, verkennen.

Rechtsonder wat je als ontwikkelaar doet. Zet geen geheime sleutels in je app. Publieke sleutels, zoals de configuratie van Firebase, zijn bedoeld om gekend te zijn, maar dan moeten de beveiligingsregels op de server wel kloppen. Heb je een geheime sleutel nodig, bijvoorbeeld voor betalingen of voor een AI-dienst, laat dan je eigen server die aanroep doen. Zet geen source maps online, en zet R8 aan op Android. En lekt er toch een sleutel, trek hem dan in en maak een nieuwe. Hem enkel uit de volgende versie halen helpt niet: de oude versies staan nog op duizenden telefoons.

## 1:09:01 – Slide 43: GTA VI: een console-exclusive op pc?

Nog een praktijkblok.

Op 19 november 2026 verscheen GTA 6, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two, de uitgever, bracht de game op de eerste dag 3,79 miljard dollar op: de grootste lancering ooit in de entertainmentwereld. Een pc-versie is niet aangekondigd.

Binnen twee weken lekte een volledige Xbox-versie, probeerden fans met AI-agents ze op pc te laten draaien, en haalde Take-Two bijna 14.000 projecten van GitHub. Dit verhaal raakt bijna alles wat we tot nu toe gezien hebben.

Een waarschuwing vooraf: veel beweringen in dit verhaal heeft niemand gecontroleerd. Ik zeg er telkens bij wie iets beweert.

## 1:09:52 – Slide 44: Twee weken in november

Eerst de feiten op een rij, in de tabel.

Op 19 november, de dag van de release, zette een lekker die zich Cyberleek noemt een Xbox-versie van 209 gigabyte online. Eerst nog zonder het hoofdprogramma. Dat is het programma dat de game start. Hoe de lekker aan die versie kwam, weet niemand. Xbox-games zijn versleuteld, en er is geen bekende manier om ze van een gewone console te halen. Het lek kwam dus waarschijnlijk van binnenuit, niet door de beveiliging te kraken.

Op 21 november startte een scholier, die zegt vijftien te zijn, het project Leonida op GitHub. De Discord-server groeide naar bijna 180.000 leden. Op 23 november lekte ook het hoofdprogramma.

Op 24 november vroeg Take-Two voor het eerst aan GitHub om projecten te verwijderen: Leonida en 3.007 kopieën ervan. De projectleider schreef: I quit guys, I'm sorry. Van 1 tot 3 december volgden nog 21 zulke verzoeken, samen voor ongeveer 10.900 projecten, ook de opvolgers van Leonida.

Samen gaat het om 22 verzoeken en bijna 13.900 projecten. Maar let op: dat zijn geen 13.900 echte projecten. Het zijn vooral forks, kopieën die je op GitHub met één klik maakt.

## 1:11:19 – Slide 45: Waarom kon het zo snel, en waarom lukt het toch niet?

Hoe kon dit in een paar dagen, terwijl een PlayStation 3-game naar pc brengen jaren werk is?

Linksboven het antwoord. Elke soort processor spreekt zijn eigen taal: een eigen set machine-instructies. De PlayStation 3 had een heel andere processor dan een pc. Elke instructie van de game moest dus vertaald worden. Een Xbox Series heeft dezelfde soort processor als je laptop, een x86-processor van 64 bits. De code van de game moet dus niet vertaald worden. Ze kan gewoon draaien.

Wat moet er dan nog gebeuren? Linksonder staan twee dingen. Eén: de game roept functies van de Xbox op, voor geheugen, bestanden en de controller. Die bestaan niet op Windows, dus moet je ze nabootsen. Dat doet Wine ook, met Windows op Linux. Twee: de code voor de grafische kaart. Dat zijn 26.503 kleine programma's, shaders genoemd, en ze zijn voorgecompileerd voor de chip van de console. Die moet je vertalen.

Rechts zie je waarom het toch nog niet lukt. In één project zonken alle boten. De golven werden op de grafische kaart berekend, maar de natuurkunde van de game kreeg die gegevens nooit te zien. Zo'n fout vind je enkel door te spelen.

En dan een les die we nog vaak zullen zien. Leonida meldde trots dat alle vertaalde grafische code door de controle kwam. Maar die controle kijkt enkel of de code geldig is, niet of ze hetzelfde doet. Vergelijk het met een spellingscontrole: een zin kan perfect gespeld zijn en toch iets helemaal anders betekenen. Geldig is niet hetzelfde als juist.

## 1:13:06 – Slide 46: Hoe ver kwamen ze? Wie zegt wat?

Hoe ver kwamen ze? Kijk vooral naar de rechterkolom van de tabel: wie zegt het?

Leonida toonde de openingsbeelden, en daarna een zwart scherm. Een ander project heeft een commit met als boodschap: Run GTA 6 from first boot into the world. Van de eerste start tot in de spelwereld dus. Maar een commitbericht is een bewering, geen bewijs.

Een derde maker claimt 26 tot 30 beelden per seconde op een RTX 5070, maar met framegeneratie. Dan gokt de grafische kaart een deel van de beelden, tussen de echte beelden in. In de open wereld zakt dat volgens dezelfde maker naar 6 tot 14 beelden per seconde. En het eerlijkste project schrijft letterlijk: Full-game startup is unverified. Het opstarten van de volledige game is niet geverifieerd.

Al die cijfers komen van de makers zelf. Niemand heeft ze onafhankelijk nagemeten.

Linksonder de rol van AI. Een opvolger van Leonida schrijft in de README dat de code gemaakt wordt door automated workers under a lead: geautomatiseerde werkers onder een leider. Een analyse telde 9.404 pull requests in 71 uur. Maar ook dat heeft niemand gecontroleerd.

Rechtsonder de keerzijde van de hype. Een virale video bleek gemaakt met beelden van GTA 5. En criminelen zetten nep-projecten op GitHub die een pc-versie beloofden, maar een programma installeerden dat wachtwoorden steelt.

Stel bij elke bewering drie vragen: wie zegt dit, over welk bestand, en hoe controleer ik het? En voer nooit zomaar code uit omdat ze belooft wat je graag wil.

## 1:14:59 – Slide 47: Take-Two slaat terug, en wat we leren

Take-Two reageerde met 22 verzoeken aan GitHub om projecten te verwijderen. Dat gebeurt via de DMCA, een Amerikaanse auteurswet: wie auteursrecht heeft, kan een platform vragen om inbreukmakende inhoud weg te halen.

Lees linksboven de woorden die Take-Two gebruikte: de projecten zouden gelekte console-bestanden decompileren, vertalen en opnieuw compileren tot een werkende pc-versie, en dat nog voor de commerciële release van Take-Two. Dat laatste is opvallend, want officieel is er geen pc-versie aangekondigd.

Rechtsboven het oordeel van GitHub. GitHub vond geen bewijs dat de projecten een beveiliging kraakten. Er zat geen gamecode in en geen kraaktool. Toch verwijderde GitHub ze, op grond van auteursrecht: ze waren gebouwd om met gestolen bestanden te werken.

Wat leren we hieruit? Onderaan staan drie lessen. Over bescherming: de versleuteling van de Xbox werd niet gekraakt, het lek kwam eromheen. Over techniek: als de processor dezelfde is, heb je het makkelijke deel gehad. Het echte werk zit in de rest, en geldig is niet hetzelfde als juist. En over recht: reverse engineering mag in Europa soms, maar enkel als je het programma rechtmatig hebt. Een gelekte versie valt daarbuiten. Projecten die werken met een game die je zelf gekocht hebt, staan wel nog online. Daar komen we op terug bij het recht.

## 1:16:32 – Slide 48: Het gereedschap

Deel vijf: het gereedschap. Je moet geen tools van buiten kennen. Wel moet je weten dat er voor elk soort bestand ander gereedschap bestaat, wat de grote namen zijn, en hoe zo'n tool eruitziet. We nemen Ghidra als voorbeeld: gratis, en gemaakt door de NSA. De vraag van dit deel staat op het scherm: welke tool voor welk bestand?

## 1:16:58 – Slide 49: Welke tool voor welk bestand?

Dit is de slide om te onthouden: voor elk soort bestand is er ander gereedschap.

Voor Java- en Android-apps krijg je met JADX of CFR bijna de originele code terug. Voor C sharp doen ILSpy en dnSpy hetzelfde. Dat zijn de talen van niveau één op de ladder: de bytecode bevat nog zoveel informatie dat de tool er bijna je broncode van kan maken.

Voor machinecode, uit C, C plus plus of Rust, heb je een disassembler en een decompiler nodig. Ter herinnering: een disassembler zet de bytes om naar assembly, leesbare instructies voor de processor. Een decompiler probeert daar weer iets van te maken dat op een gewone programmeertaal lijkt: pseudocode. De bekendste gratis tool is Ghidra, gemaakt door de NSA. De commerciële standaard is IDA, en Hopper is een goedkoper alternatief.

Wil je een programma bekijken terwijl het draait, dan gebruik je een debugger, of Frida. Met Frida kan je in een draaiend programma functies onderscheppen en zien wat erin en eruit gaat. Wireshark toont het netwerkverkeer: wat het programma verstuurt. En BinDiff vergelijkt twee versies van een programma, zodat je ziet wat een update veranderd heeft.

Merk het verband op met de ladder, in de rode zin onderaan: hoe hoger de taal op de ladder, hoe minder de tool je kan teruggeven.

Krijg je op het examen een bestand, dan moet je het soort tool kunnen kiezen.

## 1:18:31 – Slide 50: Voor machinecode: de grote namen

Voor machinecode zijn er vijf namen die je zeker zal tegenkomen.

IDA Pro is al sinds de jaren negentig de industriestandaard. Het wordt gemaakt door Hex-Rays, een bedrijf uit Luik. Een Belgisch product dus, zoals rechtsonder staat, dat gebruikt wordt door inlichtingendiensten, antivirusbedrijven en beveiligingsonderzoekers over de hele wereld. Het heeft de beste decompiler, maar het kost tussen 1.099 en 8.599 euro per jaar. Er bestaat wel een beperkte gratis versie.

Ghidra is het gratis alternatief, gemaakt door de NSA en sinds 2019 open source. Het is bijna even goed, en je kan er ook met een team in werken. Daar zoomen we zo meteen op in.

Binary Ninja is jonger, van 2016, gemaakt door het bedrijf Vector 35. Het kost een paar honderd dollar en is populair omdat je het makkelijk uitbreidt met eigen scripts. Hopper komt van een klein bedrijf, kost ongeveer honderd dollar, en is goedkoop en eenvoudig, voor macOS en Linux. Wij gebruikten het voor de metingen in deze les. En radare2 bestaat sinds 2006, is gratis, open source en werkt vanaf de commandoregel. Cutter is er een grafische schil rond.

Het belangrijkste staat linksonder: ze doen allemaal hetzelfde. Ze zetten machinecode om naar assembly, dat is het werk van de disassembler, en daarna naar pseudocode, dat is de decompiler. Daarbij tonen ze een lijst van functies, de teksten in het programma, en welke functie welke andere oproept. De verschillen zitten in de kwaliteit van de decompiler, het aantal processors dat ze kennen, en de prijs.

## 1:20:17 – Slide 51: Ghidra: de reverse-engineeringtool van de NSA

Ghidra van dichterbij, want het heeft een opmerkelijke geschiedenis.

De NSA is de Amerikaanse inlichtingendienst die communicatie en computers onderzoekt. Vanaf het begin van de jaren tweeduizend bouwde de NSA Ghidra voor eigen gebruik: om malware en buitenlandse software te analyseren. In maart 2017 lekte het bestaan uit via WikiLeaks, in een reeks documenten over de CIA die Vault 7 heet.

Twee jaar later, in maart 2019, gaf de NSA Ghidra gratis weg. Dat gebeurde op de RSA Conference, een van de grootste beveiligingsconferenties ter wereld. Een maand later, in april 2019, volgde de volledige broncode op GitHub, onder de open-sourcelicentie Apache versie 2.0. In 2026 zit Ghidra aan versie twaalf. En een AI-agent kan het tegenwoordig zelf bedienen via MCP, met een uitbreiding zoals GhidraMCP. MCP is een standaard waarmee een AI-model tools kan gebruiken. Dat sluit aan bij de eerste trend, verderop in deze video.

Waarom geeft een geheime dienst zijn gereedschap weg? Linksonder staan de drie redenen die de NSA zelf geeft: meer mensen die malware kunnen analyseren, een gemeenschap die de tool verbetert, en studenten die ermee leren en misschien later bij de NSA komen werken.

En dan de vraag die iedereen stelde, rechtsonder: zit er een achterdeur in? Een achterdeur is een verborgen ingang waarmee de maker ongemerkt binnen kan. Eén dag na de release vond een onderzoeker dat Ghidra in de debugmodus een netwerkpoort openzette. Iemand anders op het netwerk kon daardoor commando's sturen. Dat bleek een fout te zijn, geen achterdeur, en ze werd snel opgelost. Maar kijk hoe het ontdekt werd: omdat iedereen de software kon onderzoeken. Open source maakt een tool niet vanzelf veilig, wel controleerbaar.

## 1:22:25 – Slide 52: Zo ziet het eruit: ons voorbeeld in Ghidra

Zo ziet het eruit als je ons kortingsprogramma, gestript, in Ghidra opent. Het scherm is vereenvoudigd nagetekend, in de stijl van Ghidra.

Links zie je de lijst met functies. Omdat het programma gestript is, zijn de naamkaartjes weg en kent Ghidra de namen niet. Het verzint er zelf een op basis van het adres: FUN, gevolgd door het adres waar de functie begint. Enkel functies uit de standaardbibliotheek, zoals strcmp en printf, behouden hun naam. Die moet het besturingssysteem namelijk kunnen vinden.

In het midden staat de assembly. De disassembler zet de bytes één op één om naar instructies: laad een getal uit het geheugen, vergelijk het met nul x 64, en roep strcmp op. Nul x 64 is een getal in hexadecimaal. Dat is een talstelsel met zestien cijfers in plaats van tien: na de negen komen de letters a tot en met f. Nul x 64 is honderd in ons gewone stelsel.

Rechts het venster waar iedereen naar kijkt: de decompiler. Die maakt er iets van dat op C lijkt. Kijk wat er weg is, in het rode kader linksonder. De functie heet niet meer bereken korting. De klant heet param_1. En het veld punten is gewoon het geheugen acht bytes verder dan het begin van de klant. In het geheugen liggen de velden van een object namelijk na elkaar, als vakjes in een rij. Het getal 25 staat er als nul x 19, ook hexadecimaal.

Maar kijk vooral naar wat er gebleven is, in het groene kader: de logica. Meer dan honderd punten geeft tien procent, de juiste code geeft vijfentwintig. En de geheime code AP 2026 staat er gewoon, leesbaar. Daarom zeiden we bij de bescherming: zo'n geheim hoort niet in de app.

In de praktijk geeft een analist de functies en variabelen dan zelf namen, stap voor stap, tot alles weer leesbaar is. Dat is het eigenlijke werk, en precies daar helpt AI tegenwoordig.

## 1:24:37 – Slide 53: Adobe: software die blijft leven

Nog een praktijkblok: software die blijft leven. Wat gebeurt er als een fabrikant met software stopt? En hoe herbouw je een programma dat zijn maker heeft opgegeven?

Volgens de Video Game History Foundation is 87 procent van de klassieke games die in de Verenigde Staten verschenen, niet meer te koop. Als de maker het niet bewaart, blijft er één weg over: reverse engineering. We bekijken twee voorbeelden van Adobe: Flash en Photoshop.

## 1:25:10 – Slide 54: Flash: van lekkenparadijs naar Rust

Flash was jarenlang overal: in games, in animaties, op hele websites. Het was ook een van de grootste beveiligingsproblemen van het web.

Kijk naar de tijdlijn. Toen in 2015 de tools uitlekten van een Italiaans bedrijf dat spionagesoftware verkocht, zaten daar drie onbekende lekken in Flash bij. Alle drie waren het geheugenfouten: het programma las of schreef op een plek in het geheugen waar het niet mocht. Precies het soort fout dat de Rust-compiler weigert.

Adobe stopte op 31 december 2020 met Flash Player. Op 12 januari 2021 weigerde Flash Player zelf om nog iets af te spelen.

Maar wat dan met tienduizenden games en animaties? Vrijwilligers bouwden Ruffle: een Flash Player, volledig opnieuw geschreven in Rust, die via WebAssembly in elke browser draait. WebAssembly is een formaat waarmee gecompileerde code, bijvoorbeeld uit Rust, in de browser kan draaien, zonder uitbreiding. Het Internet Archive gebruikt Ruffle, de browserextensie heeft meer dan een miljoen gebruikers, en in november 2026 zette itch punt io 2.581 Flash-games weer online. Ruffle bouwt intussen 82 procent van de functies van Flash na. In 2023 was dat nog maar 25 procent.

Hoe bouw je zoiets na, zonder Flash zelf te decompileren? Dat zien we op de volgende slide.

## 1:26:42 – Slide 55: Hoe bouw je Flash na zonder erin te kijken?

Hoe bouw je een groot programma na waarvan niemand de binnenkant kent? Ruffle volgt een strikte methode. Je ziet ze bovenaan, in vier stappen.

Stap één: ze schrijven een klein Flash-testprogramma dat iets doet en tekst uitschrijft. Stap twee: dat voeren ze uit in de echte Flash Player, en ze bewaren de uitvoer. Stap drie: ze voeren hetzelfde programma uit in Ruffle. Stap vier: is de uitvoer exact gelijk? Dan klopt het. Zo niet, dan hebben ze een fout gevonden, of een rare eigenschap van Flash ontdekt die Ruffle ook moet nabootsen. Meer dan 4.500 zulke tests draaien bij elke wijziging.

Linksonder staat de belangrijkste regel van het project: it is strictly forbidden to decompile Flash Player. Het is strikt verboden om Flash Player te decompileren. Ze kijken enkel naar wat het doet, nooit naar hoe het vanbinnen werkt. Dat heet black-box reverse engineering: je behandelt het programma als een gesloten doos. Die aanpak komt terug in de laatste trend van deze les.

En rechtsonder: echte games zijn de strengste test. Eén gemist detail gaf een zwart scherm in een typespel, of te dikke lijnen in Club Penguin.

## 1:28:00 – Slide 56: Photoshop op Linux, zonder Windows te decompileren

Het tweede voorbeeld: Photoshop draait niet op Linux.

Er bestaat wel Wine: software die Windows nabootst op Linux. Wine vangt de oproepen op die een Windows-programma aan Windows doet, en handelt ze zelf af op Linux. Daarmee draaien veel Windows-programma's prima. Maar de installer van Photoshop lukte niet. Kijk naar het schema bovenaan. Die installer is gebouwd met de webbrowser-engine van Windows, Internet Explorer. En Wine bootste die net niet goed genoeg na, met kleine verschillen.

In januari 2026 repareerde een ontwikkelaar die kleine verschillen. Sindsdien installeert Photoshop gewoon onder Linux.

Hoe vind je die verschillen zonder in de code van Windows te kijken? Wine heeft daarvoor een harde regel, linksonder: je mag Windows niet disassembleren, en je mag geen gelekte broncode gebruiken. Je schrijft testprogramma's die op een echte Windows-computer meten wat er gebeurt, en Wine moet hetzelfde doen. Rechtsonder staat wat de reviewer zei: if tests pass on Windows reliably, it means the behavior is correct. Als de tests betrouwbaar slagen op Windows, dan is het gedrag correct.

Herken je het? Het is precies de methode van Ruffle. Het origineel is de scheidsrechter.

Daarmee zijn we klaar voor de trends. De eerste: AI-agents als reverse engineers.

## 1:29:25 – Slide 57: AI-agents als reverse engineers

Dan de eerste trend: AI-agents als reverse engineers.

Al het gereedschap dat we zagen, zoals Ghidra en de andere decompilers, vroeg tot voor kort een ervaren mens met jaren oefening. Nu bedienen AI-agents dat gereedschap. Een agent is een taalmodel dat zelf tools mag oproepen en stap voor stap een taak afwerkt. Zo'n taalmodel is net goed in wat een klassieke decompiler niet kan: betekenis geven, namen raden, en uitleggen wat een functie doet.

Maar hoe goed zijn die agents echt?

## 1:30:03 – Slide 58: Hoe goed zijn AI-agents?

Twee studies uit het najaar van 2026 geven een antwoord.

De eerste studie zie je bovenaan. Ze heet Humans versus Machines en verscheen in oktober 2026. Negen AI-modellen kregen dezelfde opgaven als 48 menselijke analisten, mensen die reverse engineering als beroep doen. De drie sterkste modellen scoorden even goed als de tien beste mensen. En ze deden het in ongeveer tien minuten, in plaats van meer dan een uur. Zwakkere modellen scoorden bijna niets.

Het interessantste is hoe ze werkten. Mensen keren voortdurend terug naar code die ze al gezien hebben. Agents verzamelen vooral nieuwe code, en herlezen zelden wat ze al zagen.

De tweede studie heet CyberBinGym, uit november 2026. Je ziet ze in de twee grote getallen. Agents kregen honderd echte beveiligingslekken in programma's zonder broncode. Ze hadden dus enkel het gecompileerde programma: de bytes die de processor uitvoert. De beste agent vond het lek in 88 procent van de gevallen. Maar er iets mee doen dat echt werkt, lukte maar in 20 procent. Zoiets heet een exploit: een stukje code dat het lek echt misbruikt, bijvoorbeeld om het programma iets te laten doen wat het nooit mocht doen.

De les staat onderaan in het rood. Begrijpen lukt veel vaker dan correct doen. Een agent geeft een plausibele uitleg, maar plausibel is niet hetzelfde als juist. Wat een agent zegt, moet je dus controleren. Waarom begrijpen niet hetzelfde is als correct doen, moet je kunnen uitleggen.

Hoe je dat controleren kan organiseren, zien we straks bij REA. Maar eerst een gevolg van die 88 procent.

## 1:31:54 – Slide 59: Patches verraden lekken: update snel

Een gevolg dat jou raakt, als gebruiker en als ontwikkelaar: patches verraden lekken.

Een patch is een update die een fout herstelt. Volg de vier stappen bovenaan. Een maker vindt een lek en brengt een update uit. Goed nieuws, zou je denken. Maar een aanvaller legt de oude en de nieuwe versie naast elkaar. Dat heet patch diffing.

Je kent git diff: dat toont welke regels code veranderd zijn. Patch diffing doet hetzelfde, maar dan met gecompileerde programma's, zonder broncode. Een tool als BinDiff, die we bij het gereedschap zagen, toont precies welke functies veranderd zijn. Vaak is dat één nieuwe controle. Is deze lengte niet te groot? Is deze gebruiker wel ingelogd? En die controle wijst exact aan waar het lek zat. Want waarom zou een maker een controle toevoegen, als er niets mis was? Vanaf dan is iedereen die nog niet geüpdatet heeft, een doelwit.

Linksonder: vroeger vroeg dat werk een ervaren analist. Toch kende de sector al lang het gezegde Patch Tuesday, Exploit Wednesday. Op dinsdag brengt Microsoft zijn maandelijkse updates uit, en op woensdag duiken de eerste aanvallen op.

Rechtsonder: en nu doen agents dat werk. Dat is de tweede studie van de vorige slide, CyberBinGym. Agents kregen echte patches, zonder broncode. De beste agent vond het lek in 88 procent van de gevallen, en bouwde in 20 procent meteen een werkende aanval. Twintig procent lijkt weinig. Maar het gebeurt automatisch, voor elke patch, en het wordt elk jaar beter.

Wat betekent dat voor jou? Dat staat onderaan. Als gebruiker: update snel. Het venster tussen een update en de eerste aanval wordt korter. En als ontwikkelaar: zorg dat je updates snel en automatisch bij je gebruikers komen. Een app die je pas maanden later bijwerkt, of een server die je pas bij het volgende onderhoud patcht, is een open deur.

## 1:33:59 – Slide 60: Post-quantum: vandaag versleuteld, morgen gelezen

Nog een trend die begin december 2026 in het nieuws kwam, en die alles te maken heeft met AI en met updates: post-quantum cryptografie.

Eerst wat achtergrond. Surf je naar een website via HTTPS, met het slotje in je browser, dan is die verbinding versleuteld. Daarvoor moeten jij en de server een geheime sleutel afspreken, terwijl iedereen kan meeluisteren. Daarvoor dienen RSA en elliptische curves. Ze worden ook gebruikt voor handtekeningen: het bewijs dat een bericht echt van die server komt.

Begin nu linksboven, bij het probleem. Een grote quantumcomputer kan de wiskunde achter RSA en elliptische curves breken. Dat is een heel ander soort computer, die bepaalde wiskundige problemen veel sneller kan oplossen. Zo'n computer bestaat, voor zover we weten, nog niet. Waarom is het dan nu al een probleem? Door harvest now, decrypt later: nu oogsten, later ontcijferen. Een aanvaller slaat nu versleuteld verkeer op, en leest het over tien jaar. Denk aan medische gegevens of staatsgeheimen: die moeten ook over tien jaar nog geheim zijn. Symmetrische encryptie, waarbij beide kanten dezelfde sleutel gebruiken, zoals AES met 256 bits, blijft wel veilig.

Linksonder de oplossing. NIST, het Amerikaanse instituut voor standaarden, publiceerde in 2024 nieuwe standaarden: ML-KEM om sleutels uit te wisselen, en ML-DSA voor handtekeningen. In de praktijk gebruikt men ze hybride in TLS, het protocol achter HTTPS: de klassieke methode en de nieuwe samen. Vergelijk het met twee sloten op je voordeur. Breekt er één, dan houdt de andere nog stand. Chrome, Cloudflare en rustls, de TLS-bibliotheek van Rust, doen dat al standaard.

En dan het nieuws, rechtsboven. Op 2 december 2026 vroeg de Amerikaanse NSA om de overstap onmiddellijk te versnellen. De aanleiding is opvallend: grote AI-bedrijven hadden de overheid op de hoogte gebracht van ontdekkingen die sommige cryptografie raken. Welke cryptografie, werd niet gezegd. Officieel is er geen onmiddellijke en wijdverspreide dreiging, en experts lezen het heel verschillend. Maar het past in het verhaal van deze trend: AI vindt zwakke plekken sneller dan we gewoon waren.

Rechtsonder: Europa had al een plan. Elke lidstaat begint tegen eind 2026, en kritieke infrastructuur, de systemen waar een land op draait, moet tegen eind 2030 over zijn.

Wat neem je mee? De rode lijn onderaan: crypto-agility. Weet welke cryptografie je software gebruikt, en zorg dat je ze kan vervangen met een gewone update. Net als bij patches: wie snel kan updaten, is in het voordeel. Weet jij welke cryptografie jouw laatste project gebruikte? Denk daar even over na.

Harvest now, decrypt later, en waarom je daardoor nu al overstapt: dat moet je kunnen uitleggen.

## 1:37:22 – Slide 61: Rust en post-quantum: wat zit er in jouw dependencies?

Hoe ziet zo'n overstap er concreet uit? De Rust Foundation schreef er op 4 december 2026 een stuk over, en het is een mooi voorbeeld van wat we in deze les zagen.

Eerst drie woorden. Een crate is een bibliotheek in Rust, zoals een package bij npm. Cargo is de bouwtool, zoals npm zelf. En crates punt io is de centrale plaats waar alle crates staan.

Volg de tijdlijn bovenaan. Al sinds mei 2025 kiest rustls standaard voor post-quantum sleuteluitwisseling. Sinds augustus 2025 doet cargo dat ook, vanaf versie 1.89, behalve op Windows. Na het NSA-advies van 2 december 2026 ging het snel. Op 3 december verscheen rustls versie 0.23.48, die altijd post-quantum kiest als de andere kant het ondersteunt. En op 4 december volgde crates punt io.

Klaar, zou je denken. Maar kijk linksonder naar de valkuil. Een crate kan features hebben: onderdelen die je aan of uit kan zetten. Veel bibliotheken zetten de standaardfeatures van rustls uit, met default-features gelijk aan false, om alleen te nemen wat ze nodig hebben. Daardoor viel ook de feature prefer-post-quantum weg. Stil, zonder foutmelding. Niemand merkte het.

En daaronder: ring, een heel populaire crypto-bibliotheek, ondersteunt helemaal geen post-quantum. Het advies van de Rust Foundation is om over te stappen.

Hoe weet je of jij geraakt bent? Rechts staan twee commando's. In je eigen project vraag je met cargo tree, met de optie min i: welke van mijn dependencies trekt ring binnen?

En heb je enkel een gecompileerd programma? Dan gebruik je wat we in deel drie zagen: Rust verraadt de namen en versies van zijn crates in de binary. Het commando strings haalt alle leesbare tekst uit het bestand. En grep filtert daaruit alles wat lijkt op ring, gevolgd door een versienummer.

Dat is de les van deze case, rechtsonder in het groen: wat een aanvaller helpt om je programma te begrijpen, helpt jou ook om het te controleren. Reverse engineering is ook een auditinstrument.

## 1:39:52 – Slide 62: REA: gereedschap voor agents

Dan terug naar de agents. REA staat voor Reverse Engineer Anything. Het is een open-sourceproject uit april 2026 dat reverse-engineeringtools beschikbaar maakt voor AI-agents.

Bovenaan zie je hoe het werkt, in vier stappen. Jij stelt een vraag, bijvoorbeeld: waar staat de kortingscode in dit programma? De agent leest eerst de skill. Dat is een map met instructies, geschreven in Markdown, die zegt welke tool bij welk bestand hoort, en hoe je iets bewijst. Een soort handleiding voor een nieuwe collega.

Dan geeft REA de tools aan de agent via MCP. Dat protocol ken je uit de les over GraphQL. Het is een afgesproken manier waarop een agent kan ontdekken welke tools er zijn, en ze kan oproepen. En dan doen de bestaande tools het echte werk: Ghidra, Hopper, IDA en JADX, die je eerder zag.

Hou de twee onderdelen in het midden goed uit elkaar. De skill bestaat uit instructies en voert zelf niets uit. De MCP-server bevat de tools, die effectief iets doen met het bestand. Wat REA is, en het verschil tussen de skill en de MCP-server, moet je kunnen uitleggen.

Rechts het grootste misverstand: REA decompileert zelf niets. Het is een laag tussen de agent en het bestaande gereedschap. Het echte analysewerk komt altijd van een andere tool.

Onderaan: het project is open source, onder de MIT-licentie, en razend populair op GitHub. Maar populariteit meet aandacht, geen kwaliteit. Of het ook beter werkt, zien we op de volgende slide.

## 1:41:38 – Slide 63: Controleerbaar is niet hetzelfde als juist

Kan je zo'n agent dan vertrouwen? REA probeert dat op te lossen met wat het evidence noemt: bewijsmateriaal.

Links zie je wat elk resultaat erbij zegt. Eén: over welk bestand het gaat, exact, met een hash. Een hash is een soort vingerafdruk van het bestand: een korte code die berekend wordt uit alle bytes. Verander één byte, en de hash is volledig anders. Twee: welke tool het zegt. Drie: of het iets is dat gezien werd, berekend werd, of enkel vermoed. Vier: wat het niet bewijst.

Dat is waardevol, en dat zie je linksonder in het groen: je kan nakijken waar een bewering vandaan komt. Maar rechtsonder staat de andere kant. Controleerbaar is niet hetzelfde als juist. Een tool kan zich vergissen, en een agent kan een vermoeden opblazen tot een conclusie.

Rechtsboven de nuchtere metingen. Een onafhankelijk team deed 482 runs, met en zonder REA. Met REA lukten de opgaven niet vaker, en het duurde ongeveer dubbel zo lang. Een ander project gaf een agent enkel een kort instructiebestand en gewone commando's, en haalde bijna dezelfde score. Beide metingen zijn klein en gaan over oudere versies. Maar de les is duidelijk: meer tools geven niet vanzelf een beter resultaat.

Onthoud dus: controleerbaar is niet hetzelfde als juist. Op het examen moet je dat kunnen uitleggen met een voorbeeld, en deze metingen zijn er een goed. Het idee komt straks bij PhotoCraft nog eens terug.

## 1:43:22 – Slide 64: Waar agents wél uitblinken: een N64-game

Waar werken agents dan wel uitstekend? Denk terug aan de matching decompilation van Mario 64. Daarbij schrijf je C-code die, als je ze compileert met de originele compiler, exact dezelfde bytes oplevert als het originele spel. Niet ongeveer dezelfde, maar exact.

Chris Lewis liet dat werk doen door AI-agents, voor de Nintendo 64-game Snowboard Kids. In het midden zie je de lus. Een agent krijgt één functie en schrijft er C-code voor. De originele compiler compileert die code, en het resultaat wordt byte per byte vergeleken met het origineel. Klopt het, dan wordt het bewaard. Zo niet, dan probeert de agent opnieuw, of gaat de functie naar een mens.

Bovenaan de resultaten. Met vier agents tegelijk was de game na 84 dagen volledig gedecompileerd. Slechts 4,8 procent van de functies had nog een mens nodig.

Waarom werkt het hier zo goed, terwijl agents elders vaak falen? Dat zie je linksonder. De compiler is een automatische scheidsrechter. Een poging is juist of fout, en de machine controleert dat zelf. Een agent die gokt, wordt meteen betrapt. Vergelijk dat met de studies van daarnet: daar kon een agent een plausibele uitleg geven die niemand automatisch kon nakijken.

Maar rechtsonder staat de keerzijde. Identieke bytes is nog geen begrip. Veel namen zijn nog nietszeggend: ze vertellen niets over wat een functie doet. Een mens moet de betekenis nog geven.

Onthoud dat idee van een automatische scheidsrechter. Het komt terug in de volgende trend.

## 1:45:04 – Slide 65: decomp.dev stopt: decompileren is geen jarenwerk meer

Wat gebeurt er als iedereen kan wat Snowboard Kids deed? Dat zie je bij decomp punt dev.

Links: wat was decomp punt dev? Sinds 2024 was het de centrale plek voor matching decompilation, de techniek van Mario 64 en Snowboard Kids. Per game zag je een voortgangsbalk: hoeveel procent van de code was al teruggeschreven. Vroeger was dat jaren werk voor een team van vrijwilligers, en elke procent voortgang kostte echt mensenwerk. Die balk zien stijgen was de motivatie.

In het midden: wat veranderde er in 2026? Volgens de beheerder kenden de AI-modellen begin 2026 de tools van de community al, zonder dat iemand ze die uitlegde. Maar het resultaat vroeg nog veel opkuis, en soms speelden ze vals: code die wel exact dezelfde bytes oplevert, maar die geen enkele ontwikkelaar ooit zo geschreven zou hebben.

De nieuwere modellen gaan veel verder. Ze schrijven zelf kleine scripts die veel varianten van de broncode uitproberen, tot de bytes kloppen. Ze zoeken namen op in debuginformatie, de extra informatie die een compiler soms achterlaat om fouten te zoeken. Ze houden lange taken vol zonder te ontsporen, en ze zijn sneller en goedkoper.

Rechts: waarom stopt decomp punt dev dan? Niet omdat AI slecht werkt, maar omdat het zo goed werkt. Mensen forkten projecten van anderen, dat wil zeggen dat ze er een eigen kopie van maakten op GitHub. Die lieten ze door AI afmaken, zonder bij te dragen aan het origineel. Anderen haastten zich om met een half afgewerkte decompilatie een pc-port uit te brengen: een versie van een consolegame die op een gewone pc draait. Die werkte maar half. En de ranglijst werd volgens de beheerder een hol cijferspel: tokens verbranden om een getal te laten stijgen. Tokens zijn de stukjes tekst waarin een taalmodel rekent, en waarvoor je betaalt. Daarom zijn het overzicht en het toevoegen van nieuwe projecten uitgeschakeld. De bestaande projectpagina's blijven wel online.

Let op de nuance in de rode zin onderaan. De beheerder schrijft niet dat AI het probleem is. Met de juiste begeleiding, menselijke input en code review helpt AI enorm. Decompileren is dus bijna triviaal geworden. Het moeilijke deel is nu niet meer de techniek, maar de kwaliteit, de community, en de vraag wat mag. Dat laatste kennen we al van GTA 6.

En dat brengt ons bij de tweede trend. Als je zo makkelijk in de code kan kijken, wat als je dat helemaal niet meer nodig hebt?

## 1:47:51 – Slide 66: Black-box reverse engineering met AI

De tweede trend draait alles om. Tot nu toe keken we bijna altijd in het programma. Maar wat als je nooit naar binnen kijkt? Je bekijkt enkel wat het programma doet, en een AI-agent bouwt het na.

Dat is geen theorie meer. Eind september 2026 verscheen PhotoCraft: een Photoshop-kloon in Rust, grotendeels geschreven door AI-agents. Eerst bekijken we twee begrippen, black-box en clean room. Dan PhotoCraft, met een kritische blik. En we eindigen met een ironie over Rust.

## 1:48:27 – Slide 67: White-box of black-box?

Er zijn twee manieren om een programma te onderzoeken. Je ziet ze naast elkaar in de tabel.

Tot nu toe deden we vooral white-box: je kijkt in de code zelf, en zo leer je hoe het werkt. Diablo, Mario 64 en Snowboard Kids waren allemaal white-box.

Black-box is het omgekeerde. Denk aan een drankautomaat. Je steekt er een munt in, je drukt op een knop, en er valt een blikje uit. Wat er binnenin gebeurt, zie je niet. Zo werkt black-box: je geeft het programma invoer en kijkt wat eruit komt. Zo leer je wat het doet, maar niet hoe. Ruffle en Wine werken zo, en PhotoCraft ook.

Kijk naar de laatste rij van de tabel. Juridisch is het verschil groot. Decompileren mag in Europa enkel onder strikte voorwaarden. Maar een programma dat je rechtmatig gebruikt observeren en testen, dat mag altijd, en geen licentie kan dat verbieden. Daarom kiezen nabouwprojecten bijna altijd voor black-box.

Onderaan staat het belangrijkste idee: het origineel is de scheidsrechter. In het Engels heet dat een oracle. Volg de vier stappen. Je maakt een invoer, bijvoorbeeld een bestand of een klik. Je voert die uit in het origineel en in je nabouw. Je vergelijkt de uitvoer: pixels, tekst of bytes. Is er een verschil, dan heb je een bug in je nabouw gevonden. Dat deed Ruffle met Flash. En bij Snowboard Kids speelde de compiler die rol.

Het lijkt op een unit test, maar het verwachte resultaat moet je niet zelf bedenken. Het origineel geeft het je.

En hier komt AI binnen. Die lus is saai en eindeloos, en je kan ze automatisch controleren. Dat is precies het soort werk waar agents goed in zijn.

## 1:50:17 – Slide 68: Clean room: twee teams en een muur

Black-box zegt hoe je kijkt. Clean room zegt hoe je een team organiseert, zodat je achteraf kan bewijzen dat je niets gekopieerd hebt.

Bovenaan zie je twee teams met een muur ertussen. Links team A. Dat bestudeert het origineel en schrijft een beschrijving van het gedrag, zonder code. In het midden de muur: iemand, vaak een jurist, controleert dat er geen code of namen doorsijpelen. En rechts team B. Dat heeft het origineel nooit gezien, en bouwt enkel met die beschrijving.

Waarom al die moeite? Auteursrecht beschermt de code, niet het idee. Vergelijk het met een boek: het idee van een detective die een moord oplost, is van niemand, maar de tekst van het boek wel. Wordt team B beschuldigd van kopiëren, dan kan het aantonen dat het de code nooit gezien heeft.

In 1984 bouwde het bedrijf Phoenix op die manier een BIOS die werkte zoals die van IBM. De BIOS is het kleine programma dat als eerste start wanneer je een pc aanzet. Dat maakte de IBM-compatibele pc's mogelijk, de voorouders van je laptop.

En wat als de twee teams AI-agents zijn? Dan komen er drie nieuwe vragen bij. Je ziet ze in de rode kaders onderaan. Die vragen zijn examenstof.

Eén: het geheugen. Een taalmodel is getraind op een groot deel van het internet. Zat daar de originele code in, of gelekte code? Dan was team B nooit echt schoon.

Twee: de muur. Bij mensen zijn er aparte kantoren en getuigen. Maar wie controleert dat een agent zich aan de regels gehouden heeft? Dat een project zegt dat het clean room werkt, bewijst niets.

Drie: de grens. Een venster bekijken is observeren. Maar een bestand openen in de installatiemap van het programma? Dan wordt de grens tussen black-box en white-box vaag.

Laten we kijken hoe PhotoCraft daarmee omgaat.

## 1:52:21 – Slide 69: PhotoCraft: Photoshop nagebouwd door agents

Dan de case. Op 30 september 2026 verscheen de eerste commit van PhotoCraft: Photoshop, herbouwd in pure Rust, en volgens de makers met een clean room. Achter het project zit Brandon Thomas van ArtCraft. In oktober 2026 volgden klonen van zes andere Adobe-programma's, zoals Illustrator en Premiere. De samenvatting van de maker ging viraal: software is over.

Hoe deden ze dat? Volgens het project met ongeveer acht AI-agents tegelijk. Op 5 december 2026 had het 83.000 sterren op GitHub, meer dan 20.000 commits en meer dan 650 bijdragers. En dat in twee maanden.

Hoe goed is het? De makers zijn eerlijk. Volgens hun eigen meting is het voor ongeveer 45 procent klaar voor dagelijks professioneel werk. Het is gratis en open source, en de makers noemen het zelf early alpha: een heel vroege versie, nog lang niet af.

Onderaan in het rood een reactie van Eric Raymond, een van de grondleggers van de open-sourcebeweging. Raymond tweette: the end of software secrecy is almost upon us. Het einde van de geheimhouding van software is nabij. De redenering: als agents elk programma kunnen nabouwen door enkel te kijken wat het doet, wat blijft er dan nog geheim? Volgens Raymond enkel software die op een server draait. Die kan je immers niet zelf uitvoeren en bekijken.

De vraag voor de volgende slide: hoe organiseer je een clean room met agents? En is het wel echt clean room?

## 1:54:05 – Slide 70: De muur van PhotoCraft, en de barsten erin

Hoe organiseert PhotoCraft die clean room? Met twee soorten agents. En één agent mag nooit beide rollen hebben.

Links de Observer, de waarnemer. Die bedient Photoshop en schrijft enkel een beschrijving van wat er gebeurt. De Observer kijkt alleen naar het venster, en leest niets uit de installatiemap: de map op de schijf waar Photoshop zijn bestanden heeft staan.

Rechts de Implementer, de bouwer. Die schrijft de code, maar mag Photoshop niet gebruiken. De Implementer werkt met de beschrijving en met publieke documentatie. En, als antwoord op de eerste vraag van daarnet: die agent mag geen onthouden kennis van het model gebruiken over hoe Photoshop vanbinnen werkt.

Linksonder het slimste stuk: de scheidsrechter. PSD is het bestandsformaat van Photoshop. Zo'n bestand bevat alle lagen, maar ook het eindbeeld, zoals Photoshop het zelf berekend heeft. Elke PSD is dus een gratis test. Je laat PhotoCraft de lagen samenstellen en vergelijkt het resultaat met het beeld van Photoshop. Dat is het oracle van daarnet. Op hun testbestanden klopt dat voor 145 van de 258.

Maar dan de barsten, in het midden onderaan. Uit hun eigen documenten blijkt dat ze, om hun voortgang te meten, bestanden uit de installatie van Photoshop gelezen hebben, zoals de lijst met sneltoetsen. Ze zeggen erbij dat dat enkel diende om te meten. Maar dat is net wat de Observer niet mag. Dat is de derde vraag: waar stopt observeren?

Rechtsonder: wat zegt de buitenwereld? Een adviesbureau, IQ Source, zocht het uit en schreef het eerlijkst. Ik vond de scheiding niet gedocumenteerd, maar ik vond ook geen bewijs dat ze geschonden werd.

Hun eigen regel, in het rood onderaan, vat het mooi samen: a statement that code is clean-room is not evidence. Zeggen dat code clean room is, is geen bewijs. Clean room is een proces dat je moet kunnen aantonen, geen badge in een README.

En dan nog een laatste vraag: waarom is dat allemaal in Rust?

## 1:56:12 – Slide 71: De ironie van "alles herschrijven in Rust"

Even iets luchtigers, maar wel met een les.

Links zie je een tweet die rondging: Go herschreven in Rust. Nul procent sneller, honderd procent meer Rust. Het is satire, maar volgens de tweet gingen er wel echt meer dan zeven miljard tokens naartoe.

Waarom is dat grappig? Kijk eens terug naar deze les. Ruffle: Rust. PhotoCraft: Rust. De klonen van software die gereverse-engineerd werd, zijn geschreven in de taal die, zoals we in deel drie zagen, zelf het moeilijkst te reverse engineeren is.

Daaronder twee rewrites die we in deel één al even zagen, nu met hun keerzijde. Bun is een JavaScript-runtime, een alternatief voor Node.js. In mei 2026 werd Bun door Claude omgezet van Zig, een andere systeemtaal, naar Rust: ongeveer een miljoen regels code. De kritiek: sommige oude tests werden aangepast tot de nieuwe versie ze haalde.

En Ubuntu, de bekende Linux-distributie, verving in versie 25.10 klassieke commando's door Rust-versies. Het nieuwe date-commando, dat de datum en het uur geeft, had een fout. Daardoor werkten automatische updates niet meer. Geheugenveilig is dus niet hetzelfde als correct. Rust beschermt je tegen geheugenfouten, niet tegen een fout in je logica.

De les staat in het rode kader, en ze past perfect bij deze trend. Elke rewrite is black-box reverse engineering van je eigen oude versie. Je moet al het gedrag nabouwen, ook de rare kantjes waar iemand op rekent. Je tests zijn je scheidsrechter. Pas je ze aan tot de nieuwe versie slaagt, dan gooi je je oracle weg, en heb je geen bewijs meer dat de nieuwe versie hetzelfde doet.

Blijft er nog één grote vraag over: wat mag er eigenlijk?

## 1:58:08 – Slide 72: Wat mag? De Europese regels

Dan de vraag die al de hele les terugkomt: wat mag er in Europa?

De regels staan in de Europese Softwarerichtlijn uit 2009. Een richtlijn is een Europese afspraak die elk land in zijn eigen wet moet omzetten. In België staat ze in boek elf van het Wetboek van economisch recht.

Laten we de tabel samen overlopen.

Een programma observeren en testen terwijl je het gebruikt, mag. Een licentie kan dat niet verbieden. Dat is de basis van black-box: Ruffle, Wine en PhotoCraft.

Decompileren om een fout te herstellen mag ook, voor wie het programma rechtmatig heeft, en voor zover het nodig is. Dat is de Belgische zaak van Selor die we eerder zagen.

Decompileren zodat een ander programma ermee kan samenwerken, mag eveneens, maar strikt. Denk aan je eigen programma dat de bestanden van een ander programma moet kunnen lezen. Het mag enkel als het onmisbaar is, en enkel voor de delen die je nodig hebt.

Wat niet mag, staat in de laatste rij: dat resultaat gebruiken om een kopie van het programma te maken.

Onderaan nog twee dingen om te onthouden. Links: altijd geldt de voorwaarde dat je het programma rechtmatig hebt. Je hebt het bijvoorbeeld gekocht, of je kreeg een licentie. Een gelekte versie, zoals bij GTA 6, valt erbuiten. Rechts: een beveiliging kraken, zoals DRM, de kopieerbeveiliging van bijvoorbeeld een game, is apart geregeld. Net als bedrijfsgeheimen, octrooien en inbreken in andermans systeem. Daar loop je het meeste risico.

Die vier gevallen moet je op het examen kunnen uitleggen.

Een disclaimer, onderaan de slide: dit is geen juridisch advies. Twijfel je, vraag het dan aan een jurist.

## 2:00:06 – Slide 73: Wat zeggen de rechters?

Wat zeggen de rechters? Vijf zaken.

De belangrijkste voor ons is Europees: SAS tegen World Programming, uit 2012. World Programming bouwde de statistische software van SAS na, door ze te observeren en te testen. Het Europees Hof oordeelde dat de functies van een programma en de bestandsformaten niet beschermd zijn door auteursrecht. Wat een programma doet, is dus vrij. De code zelf is beschermd. Dat is precies het model van PhotoCraft en Ruffle.

Google tegen Oracle, uit 2021. Google nam voor Android de namen en de structuur van de Java-API over, maar schreef de code zelf. Die API ken je: het zijn de klassen en methodes die je in Java oproept. Het Amerikaanse Hooggerechtshof vond dat toegelaten, als fair use. Fair use is een Amerikaanse uitzondering in het auteursrecht: beschermd werk gebruiken zonder toestemming, onder voorwaarden.

Blizzard tegen bnetd, uit 2005. Dat is de nagebouwde Battle.net-server die we eerder zagen. De makers verloren, omdat ze een licentie aanvaard hadden die reverse engineering verbood. In Europa kan een licentie dat niet verbieden. Dezelfde daad, maar een ander recht.

Dan twee dure zaken. Nintendo tegen Yuzu, uit 2024. Yuzu was een emulator: software die een Nintendo Switch nabootst, zodat Switch-games op een pc draaien. De emulator zelf was niet het probleem, wel dat Yuzu de sleutels van de console nodig had. Dat werd een schikking van 2,4 miljoen dollar, en het project stopte. En Activision kreeg 14,5 miljoen dollar van EngineOwning, dat cheats verkocht die de beveiliging omzeilden.

Zie je het patroon, in het rood onderaan? Bijna nooit gaat het om decompileren op zich. Het gaat om een beveiliging omzeilen, een contract dat het verbiedt, of code en bestanden verspreiden. Voor jou als ontwikkelaar betekent dat: je doel en wat je verspreidt bepalen het risico, niet de techniek.

## 2:02:26 – Slide 74: Vijf vragen voor je begint

Voor we afronden: vijf vragen die je jezelf stelt voor je aan reverse engineering begint.

Eén: heb ik het recht om dit bestand te onderzoeken? Dat is de voorwaarde die we net zagen: je moet het programma rechtmatig hebben.

Twee: wat is mijn doel, en heb ik er wel reverse engineering voor nodig? Soms is er gewoon documentatie, of kan je het de maker vragen. Dat is sneller, en je loopt geen enkel risico.

Drie: waar doe ik het? Onderzoek je malware, dan doe je dat enkel in een afgesloten virtuele machine, nooit op je eigen laptop. Een virtuele machine is een computer die als programma draait op je echte computer. Gaat er iets mis, dan gooi je ze gewoon weg.

Vier: wat doe ik met wat ik vind? Vind je een lek, dan meld je het gecoördineerd. Dat betekent: eerst aan de maker, zodat die tijd krijgt om het te herstellen, en pas daarna publiek.

Linksonder zie je dat België daar sinds 15 februari 2023 een wettelijk kader voor heeft. We zagen dat inbreken in andermans systeem apart geregeld is, en meestal verboden. Dit is de uitzondering. Vind je een lek in een systeem van iemand anders, dan kan je het melden bij het CCB, het Centrum voor Cybersecurity België, zonder dat je vervolgd wordt. Maar enkel onder strikte voorwaarden. Je gaat niet verder dan nodig om het lek aan te tonen. Je hebt geen kwaad opzet. Je verwittigt de organisatie. En je publiceert niets zonder toestemming van het CCB. Twijfel je, lees dan eerst de regels op de website van het CCB.

En vijf: wie krijgt mijn gegevens te zien? Rechtsonder staat een vraag die nieuw is door de trends uit deze les. Stuur je een programma of je eigen code naar een AI-dienst om het te laten analyseren, dan deel je die gegevens met de aanbieder. Mag dat volgens de licentie, van je werkgever, of van je klant?

## 2:04:36 – Slide 75: Begrippenlijst

Hier staan alle begrippen op een rij. Dit zijn de begrippen die je op het examen moet kunnen uitleggen, telkens met een voorbeeld uit de les.

Let vooral op de paren. Disassembler en decompiler: de ene zet machinecode om naar assembly, de andere maakt er leesbaardere code van. Statisch en dynamisch: zonder of met het programma uit te voeren. White-box en black-box: in de code kijken, of enkel naar het gedrag. Zorg dat je het verschil kan uitleggen.

En kijk naar de drie begrippen onderaan, van de laatste trend, want die horen samen. Black-box is hoe je kijkt. Het oracle is hoe je controleert. En clean room is hoe je bewijst dat je niets gekopieerd hebt.

Zet de video gerust even op pauze, en probeer bij elk begrip zelf een voorbeeld te bedenken.

## 2:05:30 – Slide 76: Wat neem je mee?

Wat neem je mee uit deze les? Vijf dingen, genummerd op het scherm.

Eén. Compileren gooit informatie weg, zoals namen en structuur, maar de logica blijft staan. Rust verbergt veel, maar niet alles.

Twee. Alles wat je levert, kan gelezen worden, of het nu een webapp, een mobiele app of een programma is. Zet dus geen geheimen in je app, en neem belangrijke beslissingen op de server.

Drie. Bescherming koopt tijd, geen veiligheid. Denk aan Denuvo.

Vier. AI-agents maken reverse engineering goedkoop. Maar begrijpen is niet hetzelfde als correct doen, en controleerbaar is niet hetzelfde als juist.

Vijf. Nabouwen zonder te kijken mag in Europa. Maar als je zegt dat het clean room is, moet je dat kunnen aantonen.

Wil je zelf oefenen? Kijk naar het groene kader. Het beste legale oefenterrein is je eigen project. Neem een programma dat je zelf geschreven hebt, bouw een release, en kijk wat je erin terugvindt: namen, paden, misschien zelfs sleutels. Je zal verrast zijn.

En onthoud bij elke bewering drie vragen, of die nu van een tool komt, van een agent, van een GitHub-project of van deze les. Wie zegt dit? Over welk bestand? En hoe controleer ik het?

## 2:06:56 – Slide 77: Vragen?

Tot slot een vraag om over na te denken.

Stel dat een AI-agent in een week een programma van je concurrent kan nabouwen, enkel door te kijken wat het doet. Mag dat? Denk daar even over na.

Denk daarbij aan het verschil tussen een idee en code, aan de zaak SAS tegen World Programming, en aan de clean room. En draai het dan om: wat betekent dat voor jouw eigen product? Wat blijft er dan nog geheim?

Neem je antwoord mee naar de volgende les, of zet het op het forum van het vak. Ook met al je andere vragen kan je daar terecht. De bronnen staan onderaan elke slide en in de cursustekst.

Bedankt om te kijken, en tot in de volgende les.
