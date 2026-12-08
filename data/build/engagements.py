"""Trefninger (engagements) under de store slagene, og hierarkiet operasjon → slag → trefning.

Alle tekster er tospråklige: (norsk, engelsk). Datoer og hovedtrekk er kontrollert mot kildene i SOURCES nedenfor
(desember 2026). Der kildene spriker, står det i teksten.
"""


def W(sid, title, url, note=None, note_en=None):
    return dict(id=sid, kind="web", role="used", title=title, archive=None, signature=None, url=url, note=note, note_en=note_en)


WIKI_NOTE = ("Engelsk Wikipedia. Tall fra infoboksen er bare brukt med den forfatteren artikkelen oppgir. Der infoboksen ikke "
             "har kilde, står det i teksten.",
             "English Wikipedia. Infobox figures are only used with the author the article gives. Where the infobox has no source, "
             "the text says so.")

SOURCES = [
    W("wiki-bialystok-minsk", "Wikipedia: Battle of Białystok–Minsk", "https://en.wikipedia.org/wiki/Battle_of_Bia%C5%82ystok%E2%80%93Minsk", *WIKI_NOTE),
    W("wiki-smolensk-1941", "Wikipedia: Battle of Smolensk (1941)", "https://en.wikipedia.org/wiki/Battle_of_Smolensk_(1941)", *WIKI_NOTE),
    W("wiki-kiev-1941", "Wikipedia: Battle of Kiev (1941)", "https://en.wikipedia.org/wiki/Battle_of_Kiev_(1941)", *WIKI_NOTE),
    W("wiki-leningrad", "Wikipedia: Siege of Leningrad", "https://en.wikipedia.org/wiki/Siege_of_Leningrad", *WIKI_NOTE),
    W("wiki-moscow", "Wikipedia: Battle of Moscow", "https://en.wikipedia.org/wiki/Battle_of_Moscow", *WIKI_NOTE),
    W("wiki-kharkov-2", "Wikipedia: Second Battle of Kharkov", "https://en.wikipedia.org/wiki/Second_Battle_of_Kharkov", *WIKI_NOTE),
    W("wiki-stalingrad", "Wikipedia: Battle of Stalingrad", "https://en.wikipedia.org/wiki/Battle_of_Stalingrad", *WIKI_NOTE),
    W("wiki-kharkov-3", "Wikipedia: Third Battle of Kharkov", "https://en.wikipedia.org/wiki/Third_Battle_of_Kharkov", *WIKI_NOTE),
    W("wiki-citadel", "Wikipedia: Operation Citadel", "https://en.wikipedia.org/wiki/Operation_Citadel", *WIKI_NOTE),
    W("wiki-dnieper", "Wikipedia: Battle of the Dnieper", "https://en.wikipedia.org/wiki/Battle_of_the_Dnieper", *WIKI_NOTE),
    W("wiki-korsun", "Wikipedia: Battle of Korsun–Cherkassy", "https://en.wikipedia.org/wiki/Battle_of_Korsun%E2%80%93Cherkassy", *WIKI_NOTE),
    W("wiki-bagration", "Wikipedia: Operation Bagration", "https://en.wikipedia.org/wiki/Operation_Bagration", *WIKI_NOTE),
    W("wiki-jassy-kishinev", "Wikipedia: Second Jassy–Kishinev offensive", "https://en.wikipedia.org/wiki/Second_Jassy%E2%80%93Kishinev_offensive", *WIKI_NOTE),
    W("wiki-budapest", "Wikipedia: Siege of Budapest", "https://en.wikipedia.org/wiki/Siege_of_Budapest", *WIKI_NOTE),
    W("wiki-vistula-oder", "Wikipedia: Vistula–Oder offensive", "https://en.wikipedia.org/wiki/Vistula%E2%80%93Oder_offensive", *WIKI_NOTE),
    W("wiki-east-prussia", "Wikipedia: East Prussian offensive", "https://en.wikipedia.org/wiki/East_Prussian_offensive", *WIKI_NOTE),
    W("wiki-seelow", "Wikipedia: Battle of the Seelow Heights", "https://en.wikipedia.org/wiki/Battle_of_the_Seelow_Heights", *WIKI_NOTE),
    W("wiki-berlin", "Wikipedia: Battle of Berlin", "https://en.wikipedia.org/wiki/Battle_of_Berlin", *WIKI_NOTE),
    W("wiki-mogilev-1941", "Wikipedia: Siege of Mogilev", "https://en.wikipedia.org/wiki/Siege_of_Mogilev"),
    W("wiki-yelnya", "Wikipedia: Yelnya offensive", "https://en.wikipedia.org/wiki/Yelnya_offensive"),
    W("wiki-borodino-1941", "Wikipedia: Battle at Borodino Field", "https://en.wikipedia.org/wiki/Battle_at_Borodino_Field"),
    W("wiki-katukov", "Wikipedia: Mikhail Katukov", "https://en.wikipedia.org/wiki/Mikhail_Katukov"),
    W("wiki-caucasus", "Wikipedia: Battle of the Caucasus", "https://en.wikipedia.org/wiki/Battle_of_the_Caucasus"),
    W("wiki-winter-storm", "Wikipedia: Operation Winter Storm", "https://en.wikipedia.org/wiki/Operation_Winter_Storm"),
    W("wiki-tatsinskaya", "Wikipedia: Raid on Tatsinskaya", "https://en.wikipedia.org/wiki/Raid_on_Tatsinskaya"),
    W("wiki-prokhorovka", "Wikipedia: Battle of Prokhorovka", "https://en.wikipedia.org/wiki/Battle_of_Prokhorovka"),
    W("wiki-kiev-1943", "Wikipedia: Battle of Kiev (1943)", "https://en.wikipedia.org/wiki/Battle_of_Kiev_(1943)"),
    W("wiki-bobruysk", "Wikipedia: Bobruysk offensive", "https://en.wikipedia.org/wiki/Bobruysk_offensive"),
    W("wiki-poznan-1945", "Wikipedia: Battle of Poznań (1945)", "https://en.wikipedia.org/wiki/Battle_of_Pozna%C5%84_(1945)"),
    W("wiki-heiligenbeil", "Wikipedia: Heiligenbeil Pocket", "https://en.wikipedia.org/wiki/Heiligenbeil_Pocket"),
    W("wiki-koenigsberg", "Wikipedia: Battle of Königsberg", "https://en.wikipedia.org/wiki/Battle_of_K%C3%B6nigsberg"),
    W("askey-smolensk", "N. Askey, operationbarbarossa.net: The Battle of Smolensk (Lepel Offensive Operation)",
      "https://www.operationbarbarossa.net/the-battle-of-smolensk/"),
    W("askey-soltsy", "N. Askey, operationbarbarossa.net: The Sol'tsy–Dno Offensive Operation",
      "https://www.operationbarbarossa.net/the-soltsy-dno-offensive-operation/"),
    dict(id="vle-alytus", kind="reference", role="used", title="Visuotinė lietuvių enciklopedija: Alytaus mūšis", archive=None, signature=None,
         url="https://www.vle.lt/straipsnis/alytaus-musis/", note=None, note_en=None),
    W("lmht-daugavpils", "Military Heritage Tourism (Latvia): The capture of the Daugavpils Unity Bridge on June 26, 1941",
      "https://militaryheritagetourism.info/en/military/stories/view/451",
      "Gjengir skissen over aksjonen fra Bundesarchiv RH 19 III/811.", "Reproduces the sketch of the action from Bundesarchiv RH 19 III/811."),
    W("prlib-tula", "Prezidentskaja biblioteka: The defense of the Hero City Tula began (24 October 1941)", "https://prlib.ru/en/node/619660"),
    W("tankmuseum-prokhorovka", "The Tank Museum, Bovington: Prokhorovka and the Myth of the Largest Tank Battle", "https://tankmuseum.org/?p=12801"),
    dict(id="glantz-airborne", kind="book", role="used", title="D. M. Glantz: The Soviet Airborne Experience (Combat Studies Institute, 1984)",
         archive=None, signature=None, url="https://www.govinfo.gov/content/pkg/GOVPUB-D110-PURL-LPS58743/pdf/GOVPUB-D110-PURL-LPS58743.pdf",
         note=None, note_en=None),
    dict(id="enc-ukraine-brody", kind="reference", role="used", title="Encyclopedia of Ukraine: Brody, Battle of", archive=None, signature=None,
         url="https://www.encyclopediaofukraine.com/pages%5CB%5CR%5CBrodyBattleof.htm", note=None, note_en=None),
    dict(id="ziemke-decision", kind="book", role="used", title="E. F. Ziemke & M. E. Bauer: Moscow to Stalingrad – Decision in the East (US Army CMH, 1987)",
         archive=None, signature=None, url="https://www.ibiblio.org/hyperwar/USA/USA-EF-Decision/USA-EF-Decision-22.html", note=None, note_en=None),
    dict(id="le-tissier-kustrin", kind="book", role="reference", title="T. Le Tissier: The Siege of Küstrin 1945 – Gateway to Berlin (Pen & Sword, 2009)",
         archive=None, signature=None, url=None, note=None, note_en=None),
    dict(id="krivosheev-1997", kind="book", role="reference",
         title="G. F. Krivosheev (red.): Soviet Casualties and Combat Losses in the Twentieth Century (London 1997)",
         title_en="G. F. Krivosheev (ed.): Soviet Casualties and Combat Losses in the Twentieth Century (London 1997)",
         archive=None, signature=None, url=None,
         note="Offisielle sovjetiske tapstall. Sitert her via artiklene som oppgir dem.",
         note_en="Official Soviet casualty figures. Cited here via the articles that give them."),
]

# Eksisterende hendelser som legges under et overordnet slag
PARENTS = {
    "brest-festung": "bialystok-minsk",
    "vyazma-bryansk": "moskva-1941",
    "tikhvin": "leningrad-siege",
    "iskra": "leningrad-siege",
    "uranus": "stalingrad",
    "wintergewitter": "stalingrad",
    "little-saturn": "stalingrad",
    "seelow": "berlin",
    "halbe": "berlin",
}


def E(id, parent, theatre, name, name_de, name_ru, start, end, lon, lat, german, opponent, summary, description, outcome,
      sources, losses=None, kind="engagement", importance=3):
    return dict(id=id, parent=parent, kind=kind, importance=importance, theatre=theatre, name=name, name_de=name_de, name_ru=name_ru,
                start=start, end=end, lon=lon, lat=lat, german=german, opponent=opponent, summary=summary, description=description,
                outcome=outcome, losses=losses, sources=sources)


ENGAGEMENTS = [
    # ----------------------------------------------------------------- 1941
    E("alytus-1941", "bialystok-minsk", "Mitte",
      ("Panserslaget ved Alytus", "Tank battle of Alytus"), "Panzergefecht bei Olita", "Бой под Алитусом",
      "1941-06-22", "1941-06-23", 24.05, 54.40, ["pd-7", "pd-20", "k-xxxix"],
      ("5. stridsvogndivisjon (3. mekaniserte korps)", "5th Tank Division (3rd Mechanized Corps)"),
      ("7. panserdivisjon tok broene over Njemen ved Alytus første krigsdag. Den sovjetiske 5. stridsvogndivisjonen gikk straks til motangrep mot brohodene.",
       "The 7th Panzer Division seized the Neman bridges at Alytus on the first day of the war. The Soviet 5th Tank Division immediately counter-attacked the bridgeheads."),
      ("Alytus lå rundt 60 km fra grensen og var dagsmålet for 7. PD i Panzergruppe 3. De sovjetiske motangrepene stanset utvidelsen av brohodene i flere timer. "
       "Etter tapene trakk 5. stridsvogndivisjon seg mot nordøst om natten, og veien mot Vilnius lå åpen. "
       "Litauisk leksikon oppgir rundt 500 tyske og 268 sovjetiske stridsvogner i området.",
       "Alytus lay about 60 km from the border and was the first day's objective of the 7th Panzer Division in Panzergruppe 3. The Soviet counter-attacks "
       "held up the expansion of the bridgeheads for several hours. After its losses the 5th Tank Division withdrew north-east during the night, "
       "and the road to Vilnius lay open. The Lithuanian encyclopedia gives about 500 German and 268 Soviet tanks in the area."),
      ("Tysk seier; brohodene holdt.", "German victory; the bridgeheads held."), ["vle-alytus", "glantz-house"]),
    E("grodno-1941", "bialystok-minsk", "Mitte",
      ("Motangrepet ved Grodno (Boldin-gruppen)", "Grodno counter-attack (Boldin group)"), "Gegenangriff bei Grodno", "Контрудар под Гродно",
      "1941-06-24", "1941-06-25", 23.83, 53.68, ["aok9", "k-viii", "k-xx"],
      ("Kavalerimekanisert gruppe Boldin: 6. og 11. mekaniserte korps og 6. kavalerikorps", "Cavalry-mechanized group Boldin: 6th and 11th Mechanized Corps and 6th Cavalry Corps"),
      ("General Pavlov satte inn sine sterkeste mekaniserte styrker mot den tyske 9. armé ved Grodno. Angrepet mislyktes med store tap.",
       "General Pavlov committed his strongest mechanized forces against the German 9th Army at Grodno. The attack failed with heavy losses."),
      ("Gruppen under generalløytnant Boldin skulle slå mot nordflanken av fremstøtet mot Minsk. Korpsene kom inn i kampen stykkevis, uten luftstøtte og med for lite "
       "drivstoff, og ble slått tilbake av infanteriet i VIII. og XX. AK med støtte fra Luftwaffe. Om kvelden 25. juni brøt XXXXVII. panserkorps gjennom mellom Slonim "
       "og Vawkavysk, og Pavlov måtte beordre tilbaketrekning bak Sjtsjara.",
       "The group under Lieutenant General Boldin was to strike the northern flank of the thrust towards Minsk. The corps entered the battle piecemeal, without air "
       "support and short of fuel, and were beaten back by the infantry of VIII. and XX. AK with Luftwaffe support. On the evening of 25 June XXXXVII. Panzerkorps "
       "broke through between Slonim and Vawkavysk, and Pavlov had to order a withdrawal behind the Shchara."),
      ("Sovjetisk nederlag; Vestfronten mistet sine viktigste stridsvogner.", "Soviet defeat; the Western Front lost its most important tanks."),
      ["wiki-bialystok-minsk", "glantz-house"]),
    E("daugavpils-1941", None, "Nord",
      ("Kuppet ved Daugavpils", "Coup de main at Daugavpils"), "Handstreich auf Dünaburg", "Бои за Даугавпилс",
      "1941-06-26", "1941-06-28", 26.53, 55.87, ["k-lvi", "pd-8", "idmot-3"],
      ("27. armé og 21. mekaniserte korps (Leljusjenko)", "27th Army and 21st Mechanized Corps (Lelyushenko)"),
      ("Brandenburg-soldater i sovjetiske uniformer tok broene over Daugava ved daggry 26. juni, foran 8. panserdivisjon. Manstein sto da 300 km inne i Sovjetunionen etter fire dager.",
       "Brandenburg soldiers in Soviet uniforms seized the Daugava bridges at dawn on 26 June, ahead of the 8th Panzer Division. Manstein was then 300 km inside the Soviet Union after four days."),
      ("LVI. AK (mot.) under Manstein hadde rykket fram uten å vente på naboene. En halv kompani fra 8. kompani av Brandenburg-regimentet under Oberleutnant Knaak kjørte i "
       "erobrede lastebiler inn til broene. Veibroen ble tatt nesten uskadd, og panserdivisjonen opprettet et brohode samme dag. Sovjetiske styrker, blant dem 21. mekaniserte "
       "korps, angrep brohodet i dagene etter og trengte inn i forstedene. Byen ble likevel holdt.",
       "LVI. AK (mot.) under Manstein had advanced without waiting for its neighbours. A half-company of the 8th Company of the Brandenburg Regiment under Oberleutnant "
       "Knaak drove up to the bridges in captured trucks. The road bridge was taken almost intact, and the panzer division set up a bridgehead the same day. Soviet "
       "forces, among them the 21st Mechanized Corps, attacked the bridgehead over the following days and broke into the suburbs. The town was nevertheless held."),
      ("Tysk seier; brohode over Daugava.", "German victory; bridgehead across the Daugava."), ["lmht-daugavpils", "drzw"]),
    E("lepel-1941", "smolensk-1941", "Mitte",
      ("Lepel-motstøtet (Senno)", "Lepel counterstroke (Senno)"), "Panzerschlacht bei Senno und Lepel", "Лепельский контрудар",
      "1941-07-06", "1941-07-10", 29.3, 54.85, ["k-xxxix", "k-xxxxvii", "pd-7", "pd-12", "pd-17", "pd-18"],
      ("20. armé: 5. og 7. mekaniserte korps", "20th Army: 5th and 7th Mechanized Corps"),
      ("To sovjetiske mekaniserte korps angrep Panzergruppe 3 mellom Vitebsk og Lepel. Angrepet ble knust av panservernet og Luftwaffe.",
       "Two Soviet mechanized corps attacked Panzergruppe 3 between Vitebsk and Lepel. The attack was crushed by anti-tank defences and the Luftwaffe."),
      ("5. og 7. mekaniserte korps var de sterkeste i Stavkas reserve, med over 1500 stridsvogner på papiret. Mange falt ut på marsjen, og kildene anslår at langt færre kom i kamp. "
       "Korpsene møtte 7. PD ved Senno og 17. PD ved Lepel og ble nesten tilintetgjort på fem dager. Stalins sønn Jakov Dzjugasjvili ble tatt til fange under kampene. "
       "9. juli brøt 7. og 18. PD gjennom mellom 20. og 22. armé og tok Vitebsk.",
       "The 5th and 7th Mechanized Corps were the strongest in the Stavka reserve, with more than 1,500 tanks on paper. Many broke down on the march, and the sources "
       "estimate that far fewer reached the battle. The corps met the 7th Panzer Division at Senno and the 17th at Lepel and were almost annihilated in five days. "
       "Stalin's son Yakov Dzhugashvili was captured during the fighting. On 9 July the 7th and 18th Panzer Divisions broke through between the 20th and 22nd Armies and took Vitebsk."),
      ("Tysk seier; to mekaniserte korps tapt.", "German victory; two mechanized corps lost."), ["wiki-smolensk-1941", "askey-smolensk"]),
    E("soltsy-1941", None, "Nord",
      ("Motangrepet ved Soltsy", "Soltsy counterstroke"), "Gegenangriff bei Solzy", "Контрудар под Сольцами",
      "1941-07-14", "1941-07-18", 30.32, 58.12, ["k-lvi", "pd-8", "idmot-3"],
      ("11. armé (Nordvestfronten)", "11th Army (North-Western Front)"),
      ("Den sovjetiske 11. armé slo mot flanken på Mansteins korps ved Soltsy og omringet 8. panserdivisjon. Divisjonen brøt ut, men mistet rundt 70 av sine 150 stridsvogner.",
       "The Soviet 11th Army struck the flank of Manstein's corps at Soltsy and encircled the 8th Panzer Division. The division broke out but lost about 70 of its 150 tanks destroyed or damaged."),
      ("8. PD hadde nådd Soltsy og Mshaga-elva på vei mot Novgorod med åpne flanker. Den sovjetiske motoffensiven (Soltsy–Dno-operasjonen, 14.–22. juli) kom fra nord og øst. "
       "Divisjonen ble forsynt fra luften og slo seg ut mot vest, og situasjonen var stabilisert rundt 18. juli. Det var den første merkbare sovjetiske suksessen på veien mot Leningrad.",
       "The 8th Panzer Division had reached Soltsy and the Mshaga river on its way to Novgorod with open flanks. The Soviet counter-offensive (the Soltsy–Dno operation, 14–22 July) "
       "came from the north and east. The division was supplied from the air and fought its way out to the west, and the situation was stabilised around 18 July. "
       "It was the first noticeable Soviet success on the road to Leningrad."),
      ("Sovjetisk lokal suksess; fremrykningen mot Leningrad forsinket.", "Soviet local success; the advance on Leningrad delayed."), ["askey-soltsy", "glantz-house"],
      losses=("8. PD: rundt 70 av 150 stridsvogner ødelagt eller skadet (Askey).", "8th Panzer Division: about 70 of 150 tanks destroyed or damaged (Askey).")),
    E("mogilev-1941", "smolensk-1941", "Mitte",
      ("Beleiringen av Mogiljov", "Siege of Mogilev"), "Kessel von Mogilew", "Оборона Могилёва",
      "1941-07-03", "1941-07-26", 30.35, 53.92, ["k-vii", "id-7", "id-23"],
      ("61. geværkorps (Bakunin) og 20. mekaniserte korps", "61st Rifle Corps (Bakunin) and 20th Mechanized Corps"),
      ("Panservåpenet gikk forbi Mogiljov 13. juli. Byen holdt ut bak de tyske linjene i nesten to uker til før VII. AK tok den 26. juli.",
       "The armour bypassed Mogilev on 13 July. The city held out behind the German lines for almost two more weeks before VII. AK took it on 26 July."),
      ("Mogiljov ble forsvart av 61. geværkorps, med 172. geværdivisjon under Mikhail Romanov som kjerne, og restene av 20. mekaniserte korps. Forsvaret bandt tysk "
       "infanteri som trengtes ved Smolensk. Bare en del av forsvarerne slapp ut da byen falt.",
       "Mogilev was defended by the 61st Rifle Corps, with Mikhail Romanov's 172nd Rifle Division at its core, and the remnants of the 20th Mechanized Corps. "
       "The defence tied down German infantry needed at Smolensk. Only part of the defenders escaped when the city fell."),
      ("Tysk seier; byen tatt etter over tre uker.", "German victory; the city taken after more than three weeks."), ["wiki-mogilev-1941"]),
    E("yelnya-1941", "smolensk-1941", "Mitte",
      ("Jelnja-offensiven", "Yelnya offensive"), "Abwehrschlacht im Jelnja-Bogen", "Ельнинская наступательная операция",
      "1941-08-30", "1941-09-08", 33.17, 54.57, ["k-xxxxvi", "pd-10", "ss-reich", "k-xx"],
      ("24. armé (Rakutin) og 43. armé, Reservefronten (Zjukov)", "24th Army (Rakutin) and 43rd Army, Reserve Front (Zhukov)"),
      ("Den første store sovjetiske offensivseieren: Den tyske 4. armé måtte rømme Jelnja-buen øst for Smolensk.",
       "The first major Soviet offensive success: the German 4th Army had to evacuate the Yelnya salient east of Smolensk."),
      ("Buen var et utgangspunkt for et senere angrep mot Vjazma og Moskva. XXXXVI. panserkorps holdt den først, deretter infanteriet i XX. AK. Etter angrep gjennom hele "
       "august gikk 24. armé til ny offensiv 30. august. Hitler tillot rømning av buen, som var fullført 8. september. Tapene var store på begge sider.",
       "The salient was a springboard for a later attack on Vyazma and Moscow. XXXXVI. Panzerkorps held it first, then the infantry of XX. AK. After attacks throughout "
       "August the 24th Army went over to a new offensive on 30 August. Hitler permitted the evacuation of the salient, which was completed on 8 September. "
       "Losses were heavy on both sides."),
      ("Sovjetisk seier; buen rømt.", "Soviet victory; the salient evacuated."), ["wiki-yelnya", "glantz-house"],
      losses=("Tysk: ca. 23 000 i XX. AK 8. august–8. september. Sovjetisk: ca. 31 850 30. august–8. september (begge ifølge Wikipedia).",
              "German: about 23,000 in XX. AK, 8 August–8 September. Soviet: about 31,850, 30 August–8 September (both according to Wikipedia).")),
    E("mtsensk-1941", "moskva-1941", "Mitte",
      ("Trefningene ved Mtsensk", "Battle of Mtsensk"), "Kämpfe bei Mzensk", "Бои под Мценском",
      "1941-10-04", "1941-10-11", 36.57, 53.28, ["pzgr2", "k-xxiv", "pd-4"],
      ("4. stridsvognbrigade (Katukov) i 1. gardegeværkorps (Leljusjenko)", "4th Tank Brigade (Katukov) in the 1st Guards Rifle Corps (Lelyushenko)"),
      ("Katukovs T-34-brigade la bakhold for 4. panserdivisjon på veien fra Orjol mot Tula. Guderian beskrev selv dagene som vanskelige.",
       "Katukov's T-34 brigade ambushed the 4th Panzer Division on the road from Oryol towards Tula. Guderian himself described the days as difficult."),
      ("Etter at Orjol falt 3. oktober, sendte Stavka et improvisert korps for å sperre veien mot Tula. Katukov brukte bakholdsangrep og hyppige stillingsskifter. "
       "4. PD mistet mange stridsvogner og ble forsinket i en uke. Brigaden ble 11. november den første stridsvognbrigaden med gardebetegnelse (1. gardestridsvognbrigade). "
       "Erfaringen med T-34 påvirket tysk panserutvikling.",
       "After Oryol fell on 3 October, the Stavka sent an improvised corps to block the road to Tula. Katukov used ambushes and frequent changes of position. "
       "The 4th Panzer Division lost many tanks and was delayed for a week. On 11 November the brigade became the first tank brigade to receive the Guards title "
       "(1st Guards Tank Brigade). The experience with the T-34 influenced German tank development."),
      ("Sovjetisk forsinkelsesseier.", "Soviet delaying success."), ["wiki-katukov", "wiki-moscow"]),
    E("borodino-1941", "moskva-1941", "Mitte",
      ("Borodino-feltet 1941", "Borodino Field 1941"), "Kämpfe auf dem Schlachtfeld von Borodino", "Бои на Бородинском поле",
      "1941-10-13", "1941-10-18", 35.82, 55.51, ["ss-reich", "pd-10"],
      ("32. geværdivisjon (Polosukhin) med stridsvognbrigader, Mozjajsk-linjen", "32nd Rifle Division (Polosukhin) with tank brigades, Mozhaisk line"),
      ("Ved slagmarken fra 1812 møtte SS-divisjonen Reich og 10. PD den sibirske 32. geværdivisjon på Mozjajsk-linjen. Feltet falt etter harde kamper, og Mozjajsk ble tatt 18. oktober.",
       "At the battlefield of 1812 the SS Division Reich and the 10th Panzer Division met the Siberian 32nd Rifle Division on the Mozhaisk line. The field fell after hard fighting, and Mozhaisk was taken on 18 October."),
      ("32. geværdivisjon var kommet fra Fjerne Østen. De første flyangrepene kom 13. oktober, og 16. oktober ble det harde kamper midt på feltet. Ett regiment i SS-divisjonen "
       "Reich fikk så store tap at det måtte oppløses. Spaso-Borodinskij-klosteret brant. Feltet ble tatt tilbake av 82. geværdivisjon i januar 1942.",
       "The 32nd Rifle Division had come from the Far East. The first air attacks came on 13 October, and on 16 October there was hard fighting in the middle of the field. "
       "One regiment of the SS Division Reich suffered such heavy losses that it had to be disbanded. The Spaso-Borodinsky monastery burned. "
       "The field was retaken by the 82nd Rifle Division in January 1942."),
      ("Tysk seier i oktober; Mozjajsk-linjen brutt.", "German victory in October; the Mozhaisk line broken."), ["wiki-borodino-1941", "wiki-moscow"]),
    E("tula-1941", "moskva-1941", "Mitte",
      ("Forsvaret av Tula", "Defence of Tula"), "Kämpfe um Tula", "Тульская оборонительная операция",
      "1941-10-24", "1941-12-05", 37.62, 54.19, ["pzgr2", "k-xxiv", "pd-3", "pd-4"],
      ("50. armé (Jermakov, senere Boldin) og Tula arbeiderregiment", "50th Army (Yermakov, later Boldin) and the Tula Workers' Regiment"),
      ("Guderians 2. panserarmé nådde Tula i slutten av oktober, men byen holdt. Tyske styrker gikk rundt den mot Kasjira, men ble slått tilbake i begynnelsen av desember.",
       "Guderian's 2nd Panzer Army reached Tula at the end of October, but the city held. German forces swung around it towards Kashira but were thrown back in early December."),
      ("Det første angrepet på byen ble slått tilbake 29. oktober av 50. armé og frivillige. 24. november nådde tyske fortropper Kasjira, dypt øst for Tula, men ble slått "
       "tilbake etter tre dager. 3. desember ble vei- og jernbaneforbindelsen Serpukhov–Tula kuttet. 5. desember stanset 2. panserarmé angrepet. Tula var sørhjørnet i "
       "forsvaret av Moskva og utgangspunkt for motoffensiven.",
       "The first attack on the city was beaten off on 29 October by the 50th Army and volunteers. On 24 November German advance units reached Kashira, deep east of Tula, "
       "but were thrown back after three days. On 3 December the road and rail link Serpukhov–Tula was cut. On 5 December the 2nd Panzer Army halted the attack. "
       "Tula was the southern corner of the defence of Moscow and a starting point for the counter-offensive."),
      ("Sovjetisk forsvarsseier.", "Soviet defensive victory."), ["prlib-tula", "wiki-moscow"]),
    E("klin-solnechnogorsk-1941", "moskva-1941", "Mitte",
      ("Klin–Solnetsjnogorsk – nærmest Moskva", "Klin–Solnechnogorsk – closest to Moscow"), "Vorstoß auf Klin und Solnetschnogorsk",
      "Клинско-Солнечногорская оборонительная операция",
      "1941-11-15", "1941-12-05", 37.1, 56.25, ["pzgr3", "pzgr4", "k-lvi", "pd-6", "pd-7"],
      ("16. og 30. armé, 1. sjokkarmé", "16th and 30th Armies, 1st Shock Army"),
      ("Panzergruppe 3 og 4 tok Klin, Solnetsjnogorsk og Istra og nådde Moskva–Volga-kanalen. Her kom tyske styrker nærmest Kreml.",
       "Panzergruppen 3 and 4 took Klin, Solnechnogorsk and Istra and reached the Moscow–Volga Canal. This is where German forces came closest to the Kremlin."),
      ("Angrepet startet 15. november. Klin falt 23. november og Solnetsjnogorsk 24. november. 27. november nådde 7. PD kanalen ved Jakhroma, men ble kastet tilbake av "
       "1. sjokkarmé. Ved Krasnaja Poljana var tyske tropper rundt 30 km fra Kreml. Motoffensiven fra 5.–6. desember tok Klin tilbake 15. desember.",
       "The attack began on 15 November. Klin fell on 23 November and Solnechnogorsk on 24 November. On 27 November the 7th Panzer Division reached the canal at Yakhroma "
       "but was thrown back by the 1st Shock Army. At Krasnaya Polyana German troops were about 30 km from the Kremlin. The counter-offensive from 5–6 December "
       "retook Klin on 15 December."),
      ("Tysk fremgang, stanset; byene tatt tilbake i desember.", "German advance halted; the towns retaken in December."), ["wiki-moscow"]),
    # ----------------------------------------------------------------- 1942
    E("novorossiysk-1942", "kaukasus", "Sør",
      ("Kampene om Novorossijsk", "Battle of Novorossiysk"), "Kämpfe um Noworossijsk", "Новороссийская оборонительная операция",
      "1942-08-19", "1942-09-26", 37.77, 44.72, ["aok17"],
      ("47. armé og Svartehavsflåten", "47th Army and the Black Sea Fleet"),
      ("Den 17. armé og rumenske styrker tok det meste av havnebyen Novorossijsk i september 1942, men kom ikke forbi sementfabrikkene på østsiden av bukta.",
       "The 17th Army and Romanian forces took most of the port of Novorossiysk in September 1942 but did not get past the cement works on the east side of the bay."),
      ("Kampene begynte 19. august. Byen var stort sett i tyske og rumenske hender 10.–11. september. Den sovjetiske 47. armé holdt linjen øst for Tsemes-bukta, slik at "
       "flåtebasen ikke kunne brukes. I februar 1943 landsatte sovjetiske marinesoldater et brohode ved Mysjkhako («Malaja zemlja»), og byen ble befridd i september 1943.",
       "The fighting began on 19 August. The town was largely in German and Romanian hands on 10–11 September. The Soviet 47th Army held the line east of Tsemes Bay, "
       "so the naval base could not be used. In February 1943 Soviet naval infantry landed a bridgehead at Myskhako ('Malaya Zemlya'), and the city was liberated in September 1943."),
      ("Byen tatt, men havnen kunne ikke brukes.", "The town taken, but the port could not be used."), ["wiki-caucasus"]),
    E("ordzhonikidze-1942", "kaukasus", "Sør",
      ("Fremstøtet mot Ordzjonikidze", "Drive on Ordzhonikidze"), "Vorstoß auf Ordschonikidse", "Нальчикско-Орджоникидзевская оборонительная операция",
      "1942-10-25", "1942-11-12", 44.6, 43.03, ["pzgr1", "k-iii", "pd-13", "ss-wiking"],
      ("Nordgruppen av Transkaukasusfronten (37. og 9. armé)", "Northern Group of the Transcaucasus Front (37th and 9th Armies)"),
      ("III. panserkorps tok Naltsjik og nådde nesten Ordzjonikidze ved inngangen til Den georgiske militærveien. Det var det lengste tyske fremstøtet i Kaukasus.",
       "III. Panzerkorps took Nalchik and almost reached Ordzhonikidze at the entrance to the Georgian Military Road. It was the deepest German advance in the Caucasus."),
      ("13. PD og 23. PD angrep fra Baksan 25. oktober. Alagir falt 1. november, og 13. PD var rundt 3. november bare få kilometer fra byen. Et sovjetisk motangrep 6. november "
       "omringet divisjonen ved Gisel. Den brøt ut med hjelp fra SS-divisjonen Wiking 9.–11. november, men med store tap.",
       "The 13th and 23rd Panzer Divisions attacked from the Baksan on 25 October. Alagir fell on 1 November, and around 3 November the 13th Panzer Division was only a "
       "few kilometres from the city. A Soviet counter-attack on 6 November encircled the division at Gizel. It broke out with help from the SS Division Wiking on "
       "9–11 November, but with heavy losses."),
      ("Sovjetisk forsvarsseier; høydepunktet for det tyske fremstøtet.", "Soviet defensive victory; the high-water mark of the German advance."), ["wiki-caucasus"]),
    E("mamayev-kurgan", "stalingrad", "Sør",
      ("Mamajev kurgan", "Mamayev Kurgan"), "Kämpfe um den Mamajew-Hügel (Höhe 102,0)", "Бои за Мамаев курган",
      "1942-09-13", "1943-01-26", 44.535, 48.742, ["aok6", "id-295", "id-71"],
      ("62. armé (Tsjujkov), blant annet 13. gardegeværdivisjon (Rodimtsev) og 284. geværdivisjon",
       "62nd Army (Chuikov), among them the 13th Guards Rifle Division (Rodimtsev) and the 284th Rifle Division"),
      ("Høyde 102 midt i Stalingrad skiftet eier gang på gang fra september 1942. Den var ofte delt mellom partene i flere måneder.",
       "Height 102 in the middle of Stalingrad changed hands again and again from September 1942. It was often divided between the two sides for months."),
      ("Fra høyden kunne man se og skyte over Volga-overgangene. Den tyske 295. og 71. infanteridivisjon angrep 13.–14. september, samtidig som 13. gardegeværdivisjon "
       "ble ført over Volga. Kampene fortsatte hele høsten. 26. januar 1943 møttes den sovjetiske 21. og 62. armé ved kurganen og delte lommen i to.",
       "From the height one could observe and fire on the Volga crossings. The German 295th and 71st Infantry Divisions attacked on 13–14 September, at the same time as "
       "the 13th Guards Rifle Division was ferried across the Volga. The fighting continued all autumn. On 26 January 1943 the Soviet 21st and 62nd Armies met at the kurgan "
       "and split the pocket in two."),
      ("Sovjetisk; høyden aldri helt i tyske hender.", "Soviet; the height never fully in German hands."), ["wiki-stalingrad"]),
    E("stalingrad-factories", "stalingrad", "Sør",
      ("Fabrikkdistriktet i Stalingrad", "Stalingrad's factory district"), "Kämpfe um die Fabriken (Traktorenwerk, Barrikady, Roter Oktober)",
      "Бои за заводы Сталинграда",
      "1942-10-14", "1942-11-19", 44.57, 48.79, ["aok6", "pd-14"],
      ("62. armé: blant annet 37. gardegeværdivisjon, 308. og 138. geværdivisjon (Ljudnikov)",
       "62nd Army: among them the 37th Guards Rifle Division, the 308th and the 138th Rifle Division (Lyudnikov)"),
      ("Det største angrepet i byen begynte 14. oktober mot traktorfabrikken. Siste forsøk, Unternehmen Hubertus 11. november, stoppet få hundre meter fra Volga.",
       "The largest attack in the city began on 14 October against the tractor factory. The last attempt, Unternehmen Hubertus on 11 November, stopped a few hundred metres from the Volga."),
      ("14. PD og 305. ID tok traktorfabrikken 14.–15. oktober og halve våpenfabrikken Barrikady 16. oktober. Kampene om Barrikady og Krasnyj Oktjabr fortsatte i flere uker. "
       "11. november angrep pionerbataljoner og deler av fem infanteridivisjoner. 138. geværdivisjon holdt «Ljudnikovs øy», en stripe bak Barrikady ved elvebredden. "
       "Uranus 19. november gjorde slutt på angrepene.",
       "The 14th Panzer and 305th Infantry Divisions took the tractor factory on 14–15 October and half of the Barrikady gun factory on 16 October. The fighting for "
       "Barrikady and Krasny Oktyabr went on for weeks. On 11 November pioneer battalions and parts of five infantry divisions attacked. The 138th Rifle Division held "
       "'Lyudnikov's island', a strip behind Barrikady along the riverbank. Uranus on 19 November ended the attacks."),
      ("Tyske gevinster, men Volga-bredden ble holdt.", "German gains, but the Volga bank was held."), ["wiki-stalingrad", "ziemke-decision"]),
    E("koltso-1943", "stalingrad", "Sør",
      ("Operasjon Koltso (Ringen)", "Operation Koltso (Ring)"), "Zerschlagung des Kessels von Stalingrad", "Операция «Кольцо»",
      "1943-01-10", "1943-02-02", 44.2, 48.65, ["aok6", "id-71", "id-295"],
      ("Donfronten (Rokossovskij)", "Don Front (Rokossovsky)"),
      ("Donfronten knuste lommen i Stalingrad. Flyplassene Pitomnik og Gumrak gikk tapt, og 6. armé kapitulerte 31. januar og 2. februar.",
       "The Don Front crushed the Stalingrad pocket. The airfields of Pitomnik and Gumrak were lost, and the 6th Army surrendered on 31 January and 2 February."),
      ("Operasjonen åpnet 10. januar med nesten 7000 kanoner, raketter og bombekastere. Pitomnik falt 16. januar og Gumrak 21.–22. januar, og etter det kunne ingen fly lande. "
       "26. januar ble lommen delt ved Mamajev kurgan. Paulus, forfremmet til generalfeltmarskalk 30. januar, ga seg i sørlommen 31. januar. Strecker overga nordlommen 2. februar. "
       "Rundt 91 000 mann gikk i fangenskap, blant dem 22 generaler.",
       "The operation opened on 10 January with almost 7,000 guns, rocket launchers and mortars. Pitomnik fell on 16 January and Gumrak on 21–22 January, after which no "
       "aircraft could land. On 26 January the pocket was split at Mamayev Kurgan. Paulus, promoted to field marshal on 30 January, gave up in the southern pocket on "
       "31 January. Strecker surrendered the northern pocket on 2 February. About 91,000 men went into captivity, among them 22 generals."),
      ("6. armé tilintetgjort.", "6th Army annihilated."), ["wiki-stalingrad"],
      losses=("Ca. 91 000 fanger, blant dem 22 generaler (Wikipedia).", "About 91,000 prisoners, including 22 generals (Wikipedia).")),
    E("verkhne-kumsky-1942", "wintergewitter", "Sør",
      ("Panserslaget ved Verkhne-Kumskij", "Tank battle of Verkhne-Kumsky"), "Panzerschlacht bei Werchne-Kumski", "Бои у Верхне-Кумского",
      "1942-12-13", "1942-12-19", 43.6, 48.0, ["k-lvii", "pd-6", "pd-17"],
      ("4. mekaniserte korps (Volskij), 13. stridsvognkorps og 51. armé", "4th Mechanized Corps (Volsky), 13th Tank Corps and 51st Army"),
      ("6. PD under Raus krysset Aksaj og kjempet i en uke om landsbyen Verkhne-Kumskij. Først 19. desember nådde avlastningsstyrken Mysjkova.",
       "Raus's 6th Panzer Division crossed the Aksai and fought for a week over the village of Verkhne-Kumsky. Only on 19 December did the relief force reach the Myshkova."),
      ("Divisjonen kom fra Frankrike med full styrke. 13. desember nådde den Aksaj. Landsbyen skiftet eier flere ganger, og sovjetiske tankkorps ble satt inn etter hvert som "
       "de kom fram. 17. PD sluttet seg til. Tidstapet ga Stavka tid til å flytte 2. gardearmé fra Saturn-planen til Mysjkova.",
       "The division came from France at full strength. On 13 December it reached the Aksai. The village changed hands several times, and Soviet tank corps were committed "
       "as they arrived. The 17th Panzer Division joined. The time lost gave the Stavka time to shift the 2nd Guards Army from the Saturn plan to the Myshkova."),
      ("Tysk taktisk seier, men avgjørende forsinkelse.", "German tactical victory, but a decisive delay."), ["wiki-winter-storm"]),
    E("tatsinskaya-1942", "little-saturn", "Sør",
      ("Raidet mot Tatsinskaja", "Raid on Tatsinskaya"), "Kämpfe um Tazinskaja", "Тацинский рейд",
      "1942-12-24", "1942-12-28", 41.27, 48.20, ["k-xxxxviii", "pd-6", "pd-11"],
      ("24. stridsvognkorps (Badanov)", "24th Tank Corps (Badanov)"),
      ("Badanovs stridsvognkorps tok julaften flyplassen i Tatsinskaja, hovedbasen for luftbroen til Stalingrad. Korpset ble deretter omringet og nesten tilintetgjort.",
       "Badanov's tank corps took the airfield at Tatsinskaya, the main base of the Stalingrad airlift, on Christmas Eve. The corps was then encircled and almost annihilated."),
      ("Korpset rykket ut 17. desember og angrep fra tre kanter om morgenen 24. desember. Rundt 125 transportfly kom seg av gårde, men minst 72 fly ble ødelagt etter tyske "
       "anslag. Sovjetiske rapporter oppga over 300. 6. og 11. PD stengte ringen fra 26. desember, og restene av korpset brøt ut 28. desember. Det ble omdøpt til "
       "2. gardestridsvognkorps «Tatsinskij».",
       "The corps set off on 17 December and attacked from three sides on the morning of 24 December. About 125 transport aircraft got away, but at least 72 aircraft "
       "were destroyed according to German estimates. Soviet reports claimed over 300. The 6th and 11th Panzer Divisions closed the ring from 26 December, and the remnants "
       "of the corps broke out on 28 December. It was renamed the 2nd Guards Tank Corps 'Tatsinsky'."),
      ("Sovjetisk operativ suksess; luftbroen svekket.", "Soviet operational success; the airlift weakened."), ["wiki-tatsinskaya"],
      losses=("Luftwaffe: minst 72 fly ødelagt (tysk anslag); sovjetisk påstand over 300. Det meste av 24. stridsvognkorps gikk tapt.",
              "Luftwaffe: at least 72 aircraft destroyed (German estimate); Soviet claim over 300. Most of the 24th Tank Corps was lost.")),
    # ----------------------------------------------------------------- 1943
    E("ponyri-1943", "kursk", "Mitte",
      ("Ponyri og Olkhovatka", "Ponyri and Olkhovatka"), "Kämpfe um Ponyri und Olchowatka", "Бои за Поныри и Ольховатку",
      "1943-07-05", "1943-07-12", 36.30, 52.30, ["aok9", "k-xxxxi", "k-xxxxvii", "pd-4", "pd-9", "pd-18", "pd-20", "id-292"],
      ("13. armé, 2. stridsvognarmé og 16. og 19. stridsvognkorps (Sentralfronten)", "13th Army, 2nd Tank Army and 16th and 19th Tank Corps (Central Front)"),
      ("På nordsiden av Kursk-buen sto 9. armé fast ved jernbanestasjonen Ponyri og høydene ved Olkhovatka. Fremrykningen var bare 10–12 km.",
       "On the northern face of the Kursk salient the 9th Army got stuck at Ponyri railway station and the heights at Olkhovatka. The advance was only 10–12 km."),
      ("292. ID tok den nordlige delen av Ponyri første dag. Skolen, traktorstasjonen og høyde 253,5 skiftet eier flere ganger, og stedet ble kalt «Kursks Stalingrad». "
       "6. juli gikk 16. stridsvognkorps til motangrep. 10. juli angrep 2., 4. og 20. PD Olkhovatka med rundt 300 stridsvogner og stormkanoner uten å komme gjennom. "
       "12. juli startet den sovjetiske Kutuzov-offensiven mot Orjol-buen, og Model måtte flytte styrker nordover.",
       "The 292nd Infantry Division took the northern part of Ponyri on the first day. The school, the tractor station and Hill 253.5 changed hands several times, and the "
       "place was called 'the Stalingrad of Kursk'. On 6 July the 16th Tank Corps counter-attacked. On 10 July the 2nd, 4th and 20th Panzer Divisions attacked Olkhovatka with "
       "about 300 tanks and assault guns without breaking through. On 12 July the Soviet Kutuzov offensive against the Oryol salient began, and Model had to shift forces north."),
      ("Sovjetisk forsvarsseier.", "Soviet defensive victory."), ["wiki-citadel"]),
    E("prokhorovka-1943", "kursk", "Mitte/Sør",
      ("Panserslaget ved Prokhorovka", "Battle of Prokhorovka"), "Panzerschlacht bei Prochorowka", "Сражение под Прохоровкой",
      "1943-07-12", "1943-07-12", 36.73, 51.04, ["pzgr4", "ss-lah", "ss-reich", "ss-totenkopf"],
      ("5. gardestridsvognarmé (Rotmistrov) og 5. gardearmé", "5th Guards Tank Army (Rotmistrov) and 5th Guards Army"),
      ("5. gardestridsvognarmé angrep II. SS-panserkorps sørvest for Prokhorovka. Armeen led svært store tap, men hindret gjennombruddet.",
       "The 5th Guards Tank Army attacked II. SS-Panzerkorps south-west of Prokhorovka. The army suffered very heavy losses but prevented the breakthrough."),
      ("II. SS-PzK var 11. juli bare 3 km fra Prokhorovka. Om morgenen 12. juli gikk Rotmistrovs armé til frontalangrep over et smalt område mellom Psel og jernbanen. "
       "Leibstandarte tok hovedstøtet. Sovjetiske påstander om 700–800 stridsvogner på hver side og over 400 tyske tap er tilbakevist. Moderne forskning viser 294 tyske "
       "stridsvogner og stormkanoner mot 616 sovjetiske, og langt større sovjetiske tap. Slaget er likevel en sovjetisk operativ seier, fordi det tyske fremstøtet stoppet.",
       "On 11 July II. SS-Panzerkorps was only 3 km from Prokhorovka. On the morning of 12 July Rotmistrov's army made a frontal attack across a narrow area between the "
       "Psel and the railway. The Leibstandarte took the main blow. Soviet claims of 700–800 tanks on each side and more than 400 German losses have been refuted. Modern "
       "research shows 294 German tanks and assault guns against 616 Soviet, and far greater Soviet losses. The battle is nevertheless a Soviet operational victory, "
       "because the German drive stopped."),
      ("Begge sider nådde ikke målet; tysk fremstøt stanset.", "Neither side achieved its objective; the German drive halted."),
      ["wiki-prokhorovka", "tankmuseum-prokhorovka"],
      losses=("5. gardestridsvognarmé: 2240 falne og 1157 savnet 12.–16. juli (Tank Museum).",
              "5th Guards Tank Army: 2,240 killed and 1,157 missing, 12–16 July (Tank Museum).")),
    E("roland-1943", "kursk", "Mitte/Sør",
      ("Operasjon Roland", "Operation Roland"), "Unternehmen Roland", None,
      "1943-07-14", "1943-07-17", 36.6, 50.93, ["pzgr4", "ss-reich", "ss-totenkopf", "k-iii", "pd-6", "pd-7", "pd-19"],
      ("69. armé og 5. gardestridsvognarmé", "69th Army and 5th Guards Tank Army"),
      ("Etter at Zitadelle var avbrutt, prøvde II. SS- og III. panserkorps å omringe sovjetiske styrker sør for Prokhorovka. 17. juli ble angrepet avsluttet og SS-korpset trukket ut.",
       "After Zitadelle had been called off, II. SS and III. Panzerkorps tried to encircle Soviet forces south of Prokhorovka. On 17 July the attack ended and the SS corps was withdrawn."),
      ("Hitler kalte Kluge og Manstein til Wolfsschanze 13. juli og avbrøt Zitadelle. Manstein fikk likevel lov til et begrenset angrep for å svekke sovjetiske reserver. "
       "Roland førte til at deler av 69. armé ble presset sammen, men ingen stor omringning. SS-korpset ble sendt sørover til Mius.",
       "Hitler summoned Kluge and Manstein to the Wolfsschanze on 13 July and called off Zitadelle. Manstein was nevertheless allowed a limited attack to weaken Soviet "
       "reserves. Roland squeezed parts of the 69th Army, but no large encirclement followed. The SS corps was sent south to the Mius."),
      ("Begrenset tysk gevinst; deretter tilbaketrekning.", "Limited German gain; then withdrawal."), ["wiki-citadel"]),
    E("bukrin-1943", "dnepr-1943", "Sør",
      ("Luftlandsettingen ved Dnepr (Bukrin)", "Dnieper airborne operation (Bukrin)"), "Sowjetische Luftlandung am Dnjepr", "Днепровская воздушно-десантная операция",
      "1943-09-24", "1943-10-13", 31.25, 49.72, ["k-xxiv", "pd-19"],
      ("1., 3. og 5. gardeluftlandebrigade (Voronesjfronten)", "1st, 3rd and 5th Guards Airborne Brigades (Voronezh Front)"),
      ("Den største sovjetiske luftlandsettingen i krigen skulle sikre Bukrin-brohodet. Fallskjermjegerne ble spredt, mange landet rett på 19. PD, og operasjonen mislyktes.",
       "The largest Soviet airborne operation of the war was to secure the Bukrin bridgehead. The paratroopers were scattered, many landed right on the 19th Panzer Division, and the operation failed."),
      ("Slippet skjedde natten til 24. september, med dårlig navigasjon og uten god etterretning. Fallskjermjegerne havnet spredt over et stort område, noen i Dnepr. "
       "Grupper kjempet videre som partisaner i flere uker. Etter dette satte ikke Den røde armé inn store luftbårne styrker igjen. Bukrin-brohodet ble aldri utgangspunkt for gjennombruddet; "
       "det kom fra Ljutizj nord for Kyiv.",
       "The drop took place on the night of 24 September, with poor navigation and without good intelligence. The paratroopers ended up spread over a large area, some in "
       "the Dnieper. Groups fought on as partisans for weeks. After this the Red Army did not commit large airborne forces again. The Bukrin bridgehead never became the "
       "starting point of the breakthrough; that came from Liutizh north of Kyiv."),
      ("Sovjetisk nederlag.", "Soviet defeat."), ["glantz-airborne", "wiki-dnieper"]),
    E("kiev-1943", "dnepr-1943", "Sør",
      ("Frigjøringen av Kyiv", "Liberation of Kyiv"), "Verlust von Kiew", "Киевская наступательная операция",
      "1943-11-03", "1943-11-13", 30.52, 50.45, ["pzgr4", "k-vii", "k-xiii"],
      ("1. ukrainske front: 38. armé og 3. gardestridsvognarmé", "1st Ukrainian Front: 38th Army and 3rd Guards Tank Army"),
      ("Fra Ljutizj-brohodet nord for byen brøt 1. ukrainske front gjennom og frigjorde Kyiv 6. november.",
       "From the Liutizh bridgehead north of the city the 1st Ukrainian Front broke through and liberated Kyiv on 6 November."),
      ("3. gardestridsvognarmé ble i all hemmelighet flyttet fra Bukrin-buen til Ljutizj. Angrepet startet 3. november, og byen var frigjort 6. november. "
       "Fremrykningen fortsatte mot Fastiv og Zjytomyr. Den tyske 4. panserarmé gikk til motangrep fra 13. november, og frontlinjen vest for Kyiv ble ikke stabil før i desember.",
       "The 3rd Guards Tank Army was secretly moved from the Bukrin bend to Liutizh. The attack began on 3 November, and the city was liberated on 6 November. "
       "The advance continued towards Fastiv and Zhytomyr. The German 4th Panzer Army counter-attacked from 13 November, and the front west of Kyiv did not settle until December."),
      ("Sovjetisk seier.", "Soviet victory."), ["wiki-kiev-1943", "wiki-dnieper"]),
    # ----------------------------------------------------------------- 1944
    E("lysianka-1944", "korsun", "Sør",
      ("Lysjanka – utbruddet fra Korsun-lommen", "Lysianka – the break-out from the Korsun pocket"), "Ausbruch bei Lyssjanka", "Бои у Лысянки",
      "1944-02-11", "1944-02-17", 30.82, 49.25, ["k-iii", "pd-1", "pd-16", "pd-17", "k-xi", "k-xxxxii", "ss-wiking"],
      ("5. gardestridsvognarmé, 27. armé og 5. gardekavalerikorps", "5th Guards Tank Army, 27th Army and 5th Guards Cavalry Corps"),
      ("III. panserkorps nådde Lysjanka 11. februar, men kom ikke lenger. Natten til 17. februar brøt de omringede ut over Hnylyj Tikytsj i snøstorm.",
       "III. Panzerkorps reached Lysianka on 11 February but got no further. On the night of 17 February the encircled forces broke out across the Hnyly Tikych in a snowstorm."),
      ("Avlastningen (Unternehmen Wahrheit) startet 4. februar i dyp gjørme. Gruppe Stemmermann flyttet lommen sørvestover mot Sjanderivka. Utbruddet gikk i tre kolonner om natten. "
       "Sovjetiske stridsvogner og kosakker angrep kolonnene i åpent lende. Elva måtte krysses uten bro. Stemmermann falt. Alt tungt materiell gikk tapt.",
       "The relief (Unternehmen Wahrheit) began on 4 February in deep mud. Group Stemmermann moved the pocket south-west towards Shanderivka. The break-out went in three "
       "columns at night. Soviet tanks and Cossacks attacked the columns in open country. The river had to be crossed without a bridge. Stemmermann was killed. "
       "All heavy equipment was lost."),
      ("Deler av styrken reddet, med svært store tap.", "Part of the force saved, at very heavy cost."), ["wiki-korsun"]),
    E("vitebsk-1944", "bagration", "Mitte",
      ("Vitebsk-lommen", "Vitebsk pocket"), "Kessel von Witebsk", "Витебско-Оршанская операция",
      "1944-06-23", "1944-06-28", 30.20, 55.19, ["pzgr3", "id-206"],
      ("1. baltiske og 3. hviterussiske front", "1st Baltic and 3rd Belorussian Fronts"),
      ("Vitebsk var erklært «fast plass». LIII. AK under Gollwitzer ble omringet etter to dager og tilintetgjort. Rundt 28 000 mann gikk tapt.",
       "Vitebsk had been declared a 'fortified place'. LIII. AK under Gollwitzer was encircled after two days and annihilated. About 28,000 men were lost."),
      ("De to frontene gikk rundt byen fra nord og sør og møttes 25. juni. Gollwitzer brøt ut 26. juni mot ordre, men kolonnene ble stanset og nedkjempet. "
       "Byen falt 27. juni. Tapet åpnet nordflanken av Heeresgruppe Mitte.",
       "The two fronts went round the city from the north and south and met on 25 June. Gollwitzer broke out on 26 June against orders, but the columns were halted "
       "and destroyed. The city fell on 27 June. The loss opened the northern flank of Army Group Centre."),
      ("Sovjetisk seier; LIII. AK tilintetgjort.", "Soviet victory; LIII. AK annihilated."), ["wiki-bagration"]),
    E("bobruisk-1944", "bagration", "Mitte",
      ("Bobrujsk-lommen", "Bobruisk pocket"), "Kessel von Bobruisk", "Бобруйская наступательная операция",
      "1944-06-24", "1944-06-29", 29.22, 53.14, ["aok9", "k-xxxxi", "pd-20", "id-6", "id-45", "id-134"],
      ("1. hviterussiske front (Rokossovskij): 3., 48. og 65. armé", "1st Belorussian Front (Rokossovsky): 3rd, 48th and 65th Armies"),
      ("Rokossovskij slo gjennom 9. armé på to steder. 27. juni var XXXV. AK og XXXXI. panserkorps omringet øst for Bobrujsk, og 9. armé var i praksis borte.",
       "Rokossovsky broke through the 9th Army in two places. By 27 June XXXV. AK and XXXXI. Panzerkorps were encircled east of Bobruisk, and the 9th Army was in effect gone."),
      ("3. armé brøt gjennom i nord og 65. armé i sør. Lommen lå langs østbredden av Berezina under konstant luftangrep. Byen ble tatt etter gatekamper 29. juni. "
       "Opptil 70 000 tyske soldater falt eller ble tatt til fange, og rundt 12 000 slapp ut, mange uten våpen.",
       "The 3rd Army broke through in the north and the 65th Army in the south. The pocket lay along the east bank of the Berezina under constant air attack. The city "
       "was taken after street fighting on 29 June. Up to 70,000 German soldiers were killed or captured, and about 12,000 escaped, many without weapons."),
      ("Sovjetisk seier; 9. armé knust.", "Soviet victory; 9th Army smashed."), ["wiki-bobruysk", "wiki-bagration"],
      losses=("Tysk: opptil 70 000 falne og fanger; ca. 12 000 slapp ut (Wikipedia).", "German: up to 70,000 killed and captured; about 12,000 escaped (Wikipedia).")),
    E("minsk-pocket-1944", "bagration", "Mitte",
      ("Minsk-lommen", "Minsk pocket"), "Kessel östlich von Minsk", "Минский котёл",
      "1944-07-03", "1944-07-11", 28.3, 53.85, ["aok4", "k-xii", "k-xxxix", "id-12", "id-31", "id-57", "id-78"],
      ("1. og 3. hviterussiske front, 5. gardestridsvognarmé", "1st and 3rd Belorussian Fronts, 5th Guards Tank Army"),
      ("Da Minsk ble frigjort 3. juli, var 4. armé fanget øst for byen. Av rundt 100 000 mann kom bare en liten del tilbake til egne linjer.",
       "When Minsk was liberated on 3 July, the 4th Army was trapped east of the city. Of about 100,000 men only a small part made it back to German lines."),
      ("4. armé hadde fått ordre om å holde Dnepr-linjen for lenge. Den trakk seg over Berezina mot Minsk, men tankarmeene kom først. "
       "Gruppene i lommen prøvde å bryte ut mot vest, og de siste ble nedkjempet rundt 11. juli. I Moskva ble 57 000 tyske fanger ført gjennom gatene 17. juli.",
       "The 4th Army had been ordered to hold the Dnieper line for too long. It withdrew across the Berezina towards Minsk, but the tank armies got there first. "
       "The groups in the pocket tried to break out to the west, and the last were defeated around 11 July. In Moscow 57,000 German prisoners were marched through the streets on 17 July."),
      ("4. armé tilintetgjort.", "4th Army annihilated."), ["wiki-bagration"]),
    E("brody-1944", "lvov-sandomierz", "Sør",
      ("Brody-lommen", "Brody pocket"), "Kessel von Brody", "Бродовский котёл",
      "1944-07-13", "1944-07-22", 25.15, 50.08, ["k-xiii", "pd-8"],
      ("1. ukrainske front (Konev): 13., 60. og 38. armé, 3. garde- og 4. stridsvognarmé", "1st Ukrainian Front (Konev): 13th, 60th and 38th Armies, 3rd Guards and 4th Tank Armies"),
      ("XIII. AK med åtte divisjoner, blant dem den ukrainske 14. Waffen-Grenadier-Division der SS «Galizien», ble omringet ved Brody 18. juli og tilintetgjort.",
       "XIII. AK with eight divisions, among them the Ukrainian 14th Waffen-Grenadier-Division der SS 'Galizien', was encircled at Brody on 18 July and annihilated."),
      ("Konev brøt gjennom nord og sør for korpset 13.–14. juli. Motangrep med 1. og 8. PD mislyktes, blant annet fordi 8. PD kom ut av kurs. "
       "Utbruddet 21.–22. juli reddet bare en del av styrken. Av «Galizien»-divisjonens rundt 11 000 mann kom omtrent 3000 tilbake.",
       "Konev broke through north and south of the corps on 13–14 July. Counter-attacks by the 1st and 8th Panzer Divisions failed, partly because the 8th lost its way. "
       "The break-out on 21–22 July saved only part of the force. Of the 'Galizien' division's roughly 11,000 men about 3,000 came back."),
      ("Sovjetisk seier; XIII. AK tilintetgjort.", "Soviet victory; XIII. AK annihilated."), ["enc-ukraine-brody"]),
    # ----------------------------------------------------------------- 1945
    E("konrad-1945", "budapest", "Sør",
      ("Operasjon Konrad I–III", "Operation Konrad I–III"), "Unternehmen Konrad", None,
      "1945-01-01", "1945-01-28", 18.64, 47.49, ["aok6b", "ss-totenkopf", "ss-wiking"],
      ("3. ukrainske front (Tolbukhin)", "3rd Ukrainian Front (Tolbukhin)"),
      ("Tre forsøk fra IV. SS-panserkorps på å nå Budapest. Konrad III kom 25 km fra ringen før det ble avbrutt.",
       "Three attempts by IV. SS-Panzerkorps to reach Budapest. Konrad III came within 25 km of the ring before it was called off."),
      ("Konrad I gikk fra Tata 1. januar og ble stanset ved Bicske. Konrad II angrep fra Esztergom 7. januar mot flyplassen i Budapest. Konrad III fra 18. januar nådde Donau ved "
       "Dunapentele og kom rundt 25 km fra ringen 26. januar, men måtte trekke seg tilbake 28. januar. Hitler forbød samtidig de omringede å bryte ut.",
       "Konrad I set off from Tata on 1 January and was halted at Bicske. Konrad II attacked from Esztergom on 7 January towards the Budapest airfield. Konrad III from "
       "18 January reached the Danube at Dunapentele and came about 25 km from the ring on 26 January, but had to withdraw on 28 January. At the same time Hitler forbade "
       "the encircled forces to break out."),
      ("Mislyktes.", "Failed."), ["wiki-budapest"]),
    E("budapest-breakout-1945", "budapest", "Sør",
      ("Utbruddsforsøket fra Buda", "Break-out attempt from Buda"), "Ausbruch aus Budapest", None,
      "1945-02-11", "1945-02-13", 19.03, 47.50, ["hgr-a"],
      ("2. ukrainske front (Malinovskij)", "2nd Ukrainian Front (Malinovsky)"),
      ("Rundt 28 000 tyske og ungarske soldater prøvde å bryte ut fra Borgåsen i Buda. Bare 600–700 nådde de tyske linjene.",
       "About 28,000 German and Hungarian soldiers tried to break out from Castle Hill in Buda. Only 600–700 reached the German lines."),
      ("Gellért-høyden falt 11. februar. Samme kveld gikk utbruddet mot vest gjennom gatene ved Széll Kálmán tér, rett inn i sovjetiske stillinger. "
       "Pfeffer-Wildenbruch og Hindy ble tatt til fange, og byen kapitulerte 13. februar.",
       "Gellért Hill fell on 11 February. The same evening the break-out went west through the streets at Széll Kálmán tér, straight into Soviet positions. "
       "Pfeffer-Wildenbruch and Hindy were captured, and the city capitulated on 13 February."),
      ("Katastrofe for forsvarerne.", "Disaster for the defenders."), ["wiki-budapest"]),
    E("poznan-1945", "vistula-oder", "Mitte",
      ("Festung Posen", "Battle of Poznań"), "Festung Posen", "Штурм Познани",
      "1945-01-24", "1945-02-23", 16.93, 52.41, [],
      ("8. gardearmé (Tsjujkov) og 69. armé", "8th Guards Army (Chuikov) and 69th Army"),
      ("Posen ble erklært festning og holdt ut i en måned bak fronten. Sitadellet falt 23. februar.",
       "Posen was declared a fortress and held out for a month behind the front. The citadel fell on 23 February."),
      ("Garnisonen på 15 000–20 000 mann brukte de prøyssiske fortene fra 1800-tallet. Byen var omringet rundt 25. januar, og gatekampene varte til midten av februar. "
       "Sitadellet (Fort Winiary) ble stormet 18.–23. februar. Kommandanten Gonell tok sitt eget liv, og rundt 17 000 mann gikk i fangenskap. Over halve byen ble ødelagt.",
       "The garrison of 15,000–20,000 men used the Prussian forts of the 19th century. The city was encircled around 25 January, and the street fighting lasted until "
       "mid-February. The citadel (Fort Winiary) was stormed on 18–23 February. The commandant Gonell took his own life, and about 17,000 men went into captivity. "
       "More than half the city was destroyed."),
      ("Sovjetisk seier.", "Soviet victory."), ["wiki-poznan-1945"],
      losses=("Tysk: ca. 17 150 fanger; sovjetisk og polsk: 4887–6000 falne og 700 polske falne (Wikipedia).",
              "German: about 17,150 prisoners; Soviet and Polish: 4,887–6,000 killed and 700 Polish killed (Wikipedia).")),
    E("kustrin-1945", None, "Mitte",
      ("Festung Küstrin", "Siege of Küstrin"), "Festung Küstrin", "Бои за Кюстрин",
      "1945-01-31", "1945-03-30", 14.64, 52.57, ["aok9"],
      ("5. sjokkarmé og 8. gardearmé", "5th Shock Army and 8th Guards Army"),
      ("Küstrin sperret broene over Oder på veien til Berlin. Festningen holdt i to måneder. Natt til 30. mars brøt kommandanten og rundt 1000 mann ut mot ordre.",
       "Küstrin blocked the Oder bridges on the road to Berlin. The fortress held for two months. On the night of 30 March the commandant and about 1,000 men broke out against orders."),
      ("Sovjetiske stridsvogner nådde byen 31. januar, samme dag som 5. sjokkarmé tok brohodet ved Kienitz. Korridoren til festningen ble kuttet 22.–23. mars. "
       "Tyske motangrep for å åpne den igjen mislyktes. SS-general Reinefarth ledet forsvaret. Rundt 5000 tyskere falt, ifølge Le Tissier.",
       "Soviet tanks reached the town on 31 January, the same day the 5th Shock Army took the bridgehead at Kienitz. The corridor to the fortress was cut on 22–23 March. "
       "German counter-attacks to reopen it failed. SS general Reinefarth led the defence. About 5,000 Germans were killed, according to Le Tissier."),
      ("Sovjetisk seier; veien til Seelow åpnet.", "Soviet victory; the road to Seelow opened."), ["le-tissier-kustrin", "wiki-vistula-oder"]),
    E("heiligenbeil-1945", "east-prussia", "Nord",
      ("Heiligenbeil-lommen", "Heiligenbeil pocket"), "Kessel von Heiligenbeil", "Хайлигенбайльский котёл",
      "1945-03-13", "1945-03-29", 19.97, 54.46, ["aok4"],
      ("3. hviterussiske front (Vasilevskij)", "3rd Belorussian Front (Vasilevsky)"),
      ("Den 4. armé ble presset ned mot Frisches Haff og tilintetgjort i Braunsberg-operasjonen. Lommen falt 29. mars.",
       "The 4th Army was pressed down against the Frisches Haff and annihilated in the Braunsberg operation. The pocket fell on 29 March."),
      ("Lommen hadde eksistert siden slutten av januar. Den sovjetiske sluttoffensiven begynte 13. mars. Braunsberg falt 20. mars, og Heiligenbeil ble bombet 22. mars og "
       "stormet 25. mars. De siste holdt til 29. mars ved Balga for å dekke evakueringen over Haffet til Frische Nehrung.",
       "The pocket had existed since the end of January. The Soviet final offensive began on 13 March. Braunsberg fell on 20 March, and Heiligenbeil was bombed on 22 March "
       "and stormed on 25 March. The last defenders held out until 29 March at Balga to cover the evacuation across the Haff to the Frische Nehrung."),
      ("4. armé tilintetgjort.", "4th Army annihilated."), ["wiki-heiligenbeil", "wiki-east-prussia"]),
    E("koenigsberg-1945", "east-prussia", "Nord",
      ("Stormen på Königsberg", "Storming of Königsberg"), "Kampf um Festung Königsberg", "Штурм Кёнигсберга",
      "1945-04-06", "1945-04-09", 20.51, 54.71, ["pzgr3"],
      ("3. hviterussiske front (Vasilevskij): 11. garde-, 39., 43. og 50. armé", "3rd Belorussian Front (Vasilevsky): 11th Guards, 39th, 43rd and 50th Armies"),
      ("Etter fire dagers stormangrep kapitulerte general Lasch 9. april mot Hitlers ordre. Sovjetiske kilder oppga 42 000 tyske falne og 92 000 fanger.",
       "After a four-day assault General Lasch capitulated on 9 April against Hitler's orders. Soviet sources gave 42,000 German dead and 92,000 prisoners."),
      ("Byen hadde vært omringet siden januar, og i februar ble en korridor til Pillau åpnet en tid. Angrepet 6. april kom etter flere dagers artilleriforberedelse. "
       "Fortene og sentrum falt etter harde kamper. Lasch ble dømt til døden i fravær av Hitler, og familien hans ble arrestert. Han satt i sovjetisk fangenskap til 1955.",
       "The city had been encircled since January, and in February a corridor to Pillau was opened for a time. The assault on 6 April came after several days of artillery "
       "preparation. The forts and the centre fell after hard fighting. Lasch was sentenced to death in absentia by Hitler, and his family was arrested. "
       "He remained in Soviet captivity until 1955."),
      ("Sovjetisk seier.", "Soviet victory."), ["wiki-koenigsberg"],
      losses=("Tysk: ca. 42 000 falne og 92 000 fanger ifølge sovjetiske oppgaver.", "German: about 42,000 dead and 92,000 prisoners according to Soviet figures.")),
    E("reichstag-1945", "berlin", "Mitte",
      ("Stormen på Riksdagsbygningen", "Storming of the Reichstag"), "Kampf um den Reichstag", "Штурм Рейхстага",
      "1945-04-30", "1945-05-02", 13.376, 52.519, [],
      ("3. sjokkarmé: 79. geværkorps med 150. og 171. geværdivisjon", "3rd Shock Army: 79th Rifle Corps with the 150th and 171st Rifle Divisions"),
      ("Etter at Moltke-broen var krysset 29. april, stormet 3. sjokkarmé riksdagsbygningen 30. april. De siste forsvarerne i kjelleren ga seg 2. mai.",
       "After crossing the Moltke Bridge on 29 April, the 3rd Shock Army stormed the Reichstag building on 30 April. The last defenders in the cellars gave up on 2 May."),
      ("Angrepet begynte kl. 06 30. april over Königsplatz. Soldatene kom inn om kvelden, og et rødt flagg ble heist på taket. Det berømte bildet ble tatt 2. mai. "
       "Forsvarerne var blandede enheter med SS, marinesoldater og Volkssturm. Samme ettermiddag tok Hitler sitt eget liv i bunkeren under rikskanselliet.",
       "The attack began at 06:00 on 30 April across the Königsplatz. The soldiers got in during the evening, and a red flag was raised on the roof. The famous "
       "photograph was taken on 2 May. The defenders were mixed units of SS, naval infantry and Volkssturm. The same afternoon Hitler took his own life in the bunker "
       "beneath the Reich Chancellery."),
      ("Sovjetisk seier.", "Soviet victory."), ["wiki-berlin"]),
]
