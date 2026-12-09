"""Sovjetiske armeer 1941–1945: levetid, omdøping (garde), fronttilknytning, skjematiske spor og utvalgte sjefer.

Format (strenger for å holde tabellen lesbar):
  life   = "fra:til, fra:til"            perioder armeen fantes (hull = oppløst/ny formasjon)
  rename = "dato art nr; …"              f.eks. "1943-04-16 ga 8" (62. armé -> 8. gardearmé)
  fronts = "dato front; …"               gjelder til neste dato; «stavka» = Stavkas reserve / selvstendig armé
  track  = "dato sted status; …"         sted fra soviet.PLACES eller «lon,lat»; status a/d/r/e/x/R
  cmds   = "fra:til navn; …"             bare sjefer som er godt kjent; ellers tomt
Tilknytning og spor er avrundet til nærmeste kjente operasjon (±2–4 uker, ±30–80 km) og har middels sikkerhet.
"""

A = dict  # kort alias

ARMIES = [
    # ------------------------------------------------------------ kombinerte armeer, nummerert
    A(id="su-3a", kind="a", n=3, life="1941-06-22:1941-07-10, 1941-08-16:1945-05-09",
      fronts="1941-06-22 f-west; 1941-08-16 f-bry1; 1941-11-10 f-sw; 1941-12-24 f-bry; 1943-10-10 f-sw; 1944-09-20 f-2bf; 1945-02-10 f-west; 1945-04-08 f-sw",
      track="1941-06-22 Grodno d; 1941-06-30 Novogrudok e; 1941-07-10 26.6,53.7 x; 1941-08-16 Trubchevsk d; 1941-10-10 Trubchevsk e; "
            "1941-11-15 38.1,53.15 d; 1941-12-05 38.1,53.15 a; 1942-01-31 Novosil d; 1943-07-12 36.9,53.1 a; 1943-08-05 Orel a; "
            "1943-09-30 31.3,53.0 a; 1943-12-31 30.3,53.1 d; 1944-06-21 30.2,53.1 a; 1944-07-04 28.3,53.5 a; 1944-07-20 25.5,53.1 a; "
            "1944-08-31 22.0,53.0 d; 1944-12-31 Rozan d; 1945-02-15 20.4,54.1 a; 1945-03-29 Heiligenbeil a; 1945-04-15 14.3,52.2 a; 1945-05-08 13.6,52.1 d",
      cmds="1941-06-22:1941-07-10 Gen.ltn. V. I. Kuznetsov; 1943-06-27:1945-05-09 Gen.ltn./gen.oberst A. V. Gorbatov",
      fate=("Knust i Białystok–Minsk-lommen i juli 1941; gjenoppsatt i Brjanskfronten i august. Endte ved Halbe sør for Berlin.",
            "Destroyed in the Białystok–Minsk pocket in July 1941; re-formed in the Bryansk Front in August. Ended at Halbe south of Berlin.")),
    A(id="su-4a", kind="a", n=4, life="1941-06-22:1941-07-26, 1941-09-26:1944-01-15",
      fronts="1941-06-22 f-west; 1941-09-26 stavka; 1941-12-17 f-vol1; 1942-04-23 f-len; 1942-06-09 f-vol2",
      track="1941-06-22 Kobrin d; 1941-06-30 Slutsk r; 1941-07-10 30.6,53.2 d; 1941-09-26 32.3,59.3 d; 1941-11-15 33.4,59.55 d; "
            "1941-12-05 Tikhvin a; 1942-01-31 Kirishi d; 1943-12-31 31.9,59.4 d",
      cmds="1941-06-22:1941-07-08 Gen.major A. A. Korobkov",
      fate=("Slått ved Brest–Kobrin; staben dannet Sentralfronten 26.07.1941. Ny 4. armé ved Tikhvin og Volkhov fra september 1941; oppløst januar 1944.",
            "Defeated at Brest–Kobrin; the headquarters formed the Central Front on 26 July 1941. A new 4th Army at Tikhvin and the Volkhov from September 1941; disbanded January 1944.")),
    A(id="su-5a", kind="a", n=5, life="1941-06-22:1941-09-25, 1941-10-11:1945-05-09",
      fronts="1941-06-22 f-sw; 1941-10-11 f-west",
      track="1941-06-22 24.8,50.9 d; 1941-06-30 Dubno a; 1941-07-10 Korosten d; 1941-08-05 Korosten d; 1941-09-01 30.6,51.3 r; 1941-09-16 31.5,50.8 e; "
            "1941-10-11 Mozhaysk d; 1941-12-05 36.3,55.6 a; 1942-01-31 35.2,55.6 a; 1942-06-27 Gzhatsk d; 1943-03-25 Vyazma a; 1943-09-30 31.5,54.7 a; "
            "1943-12-31 31.0,54.7 d; 1944-06-21 30.8,54.75 a; 1944-07-04 Molodechno a; 1944-07-20 24.3,54.9 a; 1944-08-31 22.9,54.9 d; "
            "1944-12-31 22.5,54.8 d; 1945-02-15 20.9,54.65 a; 1945-04-15 Konigsberg a; 1945-05-08 20.1,54.85 d",
      cmds="1941-06-22:1941-09-20 Gen.major M. I. Potapov; 1941-10-18:1942-04-25 Gen.major L. A. Govorov; 1943-10-15:1945-05-09 Gen.ltn./gen.oberst N. I. Krylov",
      fate=("Holdt Korosten-avsnittet i 1941 og gikk under i Kiev-lommen; gjenoppsatt ved Mozjajsk i oktober 1941. Tok Königsberg 1945.",
            "Held the Korosten sector in 1941 and perished in the Kiev pocket; re-formed at Mozhaysk in October 1941. Took Königsberg in 1945.")),
    A(id="su-6a", kind="a", n=6, life="1941-06-22:1941-08-10, 1941-08-25:1942-05-28, 1942-07-09:1945-05-09",
      fronts="1941-06-22 f-sw; 1941-07-25 f-south; 1941-08-25 f-sw; 1942-07-09 f-vor; 1942-12-18 f-sw2; 1944-05-01 stavka; 1944-11-01 f-vor",
      track="1941-06-22 23.8,50.0 d; 1941-06-30 24.5,49.8 r; 1941-07-10 27.5,49.5 r; 1941-08-05 30.4,48.75 e; 1941-08-10 Uman x; "
            "1941-08-25 Dnepropetrovsk d; 1941-10-10 Krasnograd r; 1941-11-15 36.6,49.5 d; 1942-01-31 Barvenkovo a; 1942-05-12 35.6,49.3 a; "
            "1942-05-24 36.6,49.0 e; 1942-05-28 36.6,49.0 x; 1942-07-09 Pavlovsk d; 1942-11-18 40.3,50.0 d; 1942-12-16 40.5,49.7 a; "
            "1943-01-31 Kupyansk a; 1943-03-25 37.6,49.5 d; 1943-07-04 37.6,49.3 d; 1943-09-30 Zaporozhye a; 1943-12-31 34.6,47.7 d; "
            "1944-04-30 30.7,46.6 d; 1944-05-01 30.7,46.6 R; 1944-11-01 21.3,50.4 R; 1945-02-15 16.95,50.98 a; 1945-05-08 16.95,50.98 a",
      cmds="1941-06-22:1941-08-06 Gen.ltn. I. N. Muzytsjenko; 1941-08-25:1941-12-24 Gen.major R. J. Malinovskij; "
           "1942-01-20:1942-05-27 Gen.ltn. A. M. Gorodnjanskij; 1942-07-09:1943-05-26 Gen.ltn. F. M. Kharitonov",
      fate=("Gikk under ved Uman i august 1941 og ved Barvenkovo i mai 1942. Tredje formasjon beleiret Breslau til 6. mai 1945.",
            "Perished at Uman in August 1941 and at Barvenkovo in May 1942. The third formation besieged Breslau until 6 May 1945.")),
    A(id="su-7a", kind="a", n=7, life="1941-06-22:1944-12-31",
      fronts="1941-06-22 f-len; 1941-09-25 stavka; 1944-02-28 f-kar; 1944-11-15 stavka",
      track="1941-06-22 Suojarvi d; 1941-08-05 32.3,61.6 r; 1941-09-16 Olonets r; 1941-10-10 Svir d; 1944-06-21 Svir a; 1944-07-04 33.0,61.4 a; "
            "1944-07-20 Pitkyaranta a; 1944-08-31 31.2,61.75 d; 1944-11-15 31.2,61.75 R",
      fate=("Holdt Svir-linjen mot finnene 1941–1944 som selvstendig armé; staben ble 9. gardearmé i januar 1945.",
            "Held the Svir line against the Finns 1941–1944 as a separate army; the headquarters became 9th Guards Army in January 1945.")),
    A(id="su-8a", kind="a", n=8, life="1941-06-22:1945-05-09",
      fronts="1941-06-22 f-nw; 1941-07-14 f-len; 1942-06-09 f-vol2; 1944-02-15 f-len",
      track="1941-06-22 22.6,55.5 d; 1941-06-30 24.4,56.8 r; 1941-07-10 25.0,58.5 d; 1941-08-05 26.4,58.9 d; 1941-09-01 Oranienbaum r; "
            "1941-11-15 Oranienbaum d; 1942-06-09 31.4,59.8 d; 1942-08-25 31.3,59.83 a; 1943-01-31 31.35,59.8 d; 1944-02-15 31.3,59.8 d; "
            "1944-04-30 28.4,59.3 d; 1944-09-22 Tallinn a; 1944-10-15 Saaremaa a; 1944-12-31 22.2,58.05 d",
      cmds="1941-06-22:1941-07-03 Gen.major P. P. Sobennikov",
      fate=("Trakk seg gjennom Litauen, Latvia og Estland til Oranienbaum i 1941; tok Tallinn og Moonsund-øyene i 1944.",
            "Fell back through Lithuania, Latvia and Estonia to Oranienbaum in 1941; took Tallinn and the Moonsund islands in 1944.")),
    A(id="su-9a", kind="a", n=9, life="1941-06-22:1943-10-29",
      fronts="1941-06-22 stavka; 1941-06-25 f-south; 1942-07-28 f-nc1; 1942-09-03 f-tc; 1943-01-24 f-nc2",
      track="1941-06-22 Kishinev d; 1941-07-10 28.9,47.3 d; 1941-08-05 Nikolayev r; 1941-09-16 Melitopol d; 1941-10-10 37.0,47.3 r; "
            "1941-11-15 39.2,47.5 d; 1941-12-05 39.6,47.3 a; 1942-01-31 37.4,48.6 a; 1942-05-24 37.3,48.8 r; 1942-06-27 38.5,48.5 d; "
            "1942-08-25 Mozdok d; 1942-11-18 44.5,43.4 d; 1943-01-31 40.5,45.2 a; 1943-03-25 38.0,45.3 a; 1943-09-30 37.4,45.2 a",
      cmds="1941-06-22:1941-08-20 Gen.oberst J. T. Tsjerevitsjenko",
      fate=("Selvstendig armé i Bessarabia ved krigsutbruddet. Kjempet i Sør-Ukraina, ved Rostov og i Nord-Kaukasus; oppløst 29.10.1943.",
            "A separate army in Bessarabia at the outbreak. Fought in southern Ukraine, at Rostov and in the North Caucasus; disbanded 29 October 1943.")),
    A(id="su-10a", kind="a", n=10, life="1941-06-22:1941-07-05, 1941-10-20:1944-04-24",
      fronts="1941-06-22 f-west; 1941-10-20 stavka; 1941-12-01 f-west",
      track="1941-06-22 Bialystok d; 1941-06-30 24.5,53.3 e; 1941-07-05 25.0,53.4 x; 1941-10-20 Ryazan R; 1941-12-05 Mikhailov a; "
            "1942-01-31 Kirov a; 1942-06-27 34.5,54.1 d; 1943-03-25 34.2,54.2 d; 1943-09-30 32.0,54.0 a; 1943-12-31 31.2,53.9 d",
      cmds="1941-06-22:1941-07-05 Gen.major K. D. Golubev",
      fate=("Omringet i Białystok-lommen og oppløst 05.07.1941. Ny 10. armé i motoffensiven ved Moskva; staben ble 2. hviterussiske front i april 1944.",
            "Encircled in the Białystok pocket and disbanded 5 July 1941. A new 10th Army in the counteroffensive at Moscow; its headquarters became 2nd Belorussian Front in April 1944.")),
    A(id="su-11a", kind="a", n=11, life="1941-06-22:1943-12-18",
      fronts="1941-06-22 f-nw; 1943-04-15 stavka; 1943-07-12 f-west; 1943-07-30 f-bry; 1943-09-15 f-sw",
      track="1941-06-22 Kaunas d; 1941-06-30 Daugavpils r; 1941-07-10 Porkhov d; 1941-07-15 Soltsy a; 1941-08-05 Staraya Russa d; 1941-09-16 Lovat d; "
            "1942-01-31 Staraya Russa a; 1943-03-25 31.5,57.95 d; 1943-04-15 Kaluga R; 1943-07-12 35.6,53.75 a; 1943-08-05 35.0,53.45 a; "
            "1943-09-30 31.5,52.6 a; 1943-12-18 Gomel d",
      cmds="1941-06-22:1943-01-01 Gen.ltn. V. I. Morozov",
      fate=("Motangrep ved Soltsy i juli 1941; sto ved Staraja Russa til våren 1943. Med i Orjol-operasjonen og ved Gomel; oppløst desember 1943.",
            "Counterattacked at Soltsy in July 1941; stood at Staraya Russa until spring 1943. Took part in the Orel operation and at Gomel; disbanded December 1943.")),
    A(id="su-12a", kind="a", n=12, life="1941-06-22:1941-08-10, 1941-08-25:1942-09-03",
      fronts="1941-06-22 f-sw; 1941-07-25 f-south; 1942-07-28 f-nc1",
      track="1941-06-22 Stanislav d; 1941-07-10 27.5,49.0 r; 1941-08-05 30.4,48.6 e; 1941-08-10 Uman x; 1941-08-25 Zaporozhye d; "
            "1941-10-10 36.5,48.2 r; 1941-11-15 38.2,48.3 d; 1942-06-27 38.6,48.4 d; 1942-07-24 40.0,47.0 r; 1942-08-25 40.0,44.6 d",
      cmds="1941-06-22:1941-08-07 Gen.major P. G. Ponedelin",
      fate=("Gikk under ved Uman i august 1941 (Ponedelin tatt til fange). Ny 12. armé i Donbas og Kuban; oppløst september 1942.",
            "Perished at Uman in August 1941 (Ponedelin captured). A new 12th Army in the Donbas and the Kuban; disbanded September 1942.")),
    A(id="su-13a", kind="a", n=13, life="1941-06-22:1945-05-09",
      fronts="1941-06-22 f-west; 1941-07-26 f-cen1; 1941-08-25 f-bry1; 1941-11-10 f-sw; 1941-12-24 f-bry; 1943-03-12 f-sw; 1943-10-05 f-vor",
      track="1941-06-22 27.0,54.0 R; 1941-06-30 Minsk r; 1941-07-10 Mogilev d; 1941-08-05 Krichev r; 1941-09-16 33.8,52.5 d; 1941-10-10 34.5,52.4 e; "
            "1941-11-15 Yelets d; 1941-12-05 Yelets a; 1942-01-31 37.5,52.3 d; 1943-03-25 36.4,52.2 d; 1943-07-04 Ponyri d; 1943-08-05 35.8,52.6 a; "
            "1943-09-30 30.8,51.3 a; 1943-12-31 Korosten a; 1944-04-30 25.7,50.7 d; 1944-07-20 Rava-Ruska a; 1944-08-31 Sandomierz a; "
            "1945-02-15 Glogau a; 1945-04-15 14.8,51.6 a; 1945-05-08 12.9,51.8 a",
      cmds="1941-06-22:1941-07-08 Gen.ltn. P. M. Filatov; 1942-01-21:1945-05-09 Gen.ltn./gen.oberst N. P. Pukhov",
      fate=("Forsvarte nordsiden av Kursk-buen ved Ponyri i juli 1943. Nådde Elben i april 1945.",
            "Defended the northern face of the Kursk salient at Ponyri in July 1943. Reached the Elbe in April 1945.")),
    A(id="su-14a", kind="a", n=14, life="1941-06-22:1945-05-09",
      fronts="1941-06-22 f-len; 1941-09-01 f-kar; 1944-11-15 stavka",
      track="1941-06-22 Titovka d; 1941-07-10 32.1,69.4 d; 1944-10-07 32.1,69.4 a; 1944-10-15 Petsamo a; 1944-10-25 Kirkenes a; 1944-11-15 Kirkenes d",
      cmds="1941-06-22:1941-09-01 Gen.ltn. V. A. Frolov",
      fate=("Stanset det tyske angrepet mot Murmansk ved Zapadnaja Litsa i 1941; tok Petsamo og Kirkenes i oktober 1944.",
            "Stopped the German drive on Murmansk at the Zapadnaya Litsa in 1941; took Petsamo and Kirkenes in October 1944.")),
    A(id="su-16a", kind="a", n=16, life="1941-06-22:1945-05-09", rename="1943-04-16 ga 11",
      fronts="1941-06-22 stavka; 1941-07-01 f-west; 1943-07-30 f-bry; 1943-10-15 f-kal; 1944-05-01 f-west",
      track="1941-06-22 Shepetovka R; 1941-07-10 Smolensk d; 1941-07-20 32.2,54.9 e; 1941-08-05 Yartsevo d; 1941-09-16 33.0,55.1 d; 1941-10-10 34.6,55.3 r; "
            "1941-11-15 Istra d; 1941-12-05 37.1,56.0 a; 1942-01-31 Sukhinichi a; 1942-06-27 35.0,53.9 d; 1943-03-25 Zhizdra d; "
            "1943-07-12 35.3,53.9 a; 1943-08-05 35.2,53.5 a; 1943-10-15 Nevel a; 1943-12-31 Gorodok a; 1944-04-30 30.3,55.0 d; "
            "1944-06-21 Orsha a; 1944-07-04 27.8,54.1 a; 1944-07-20 25.0,54.6 a; 1944-08-31 22.9,54.6 d; 1944-12-31 22.4,54.6 d; "
            "1945-02-15 20.8,54.6 a; 1945-04-15 Konigsberg a; 1945-04-25 Pillau a; 1945-05-08 Pillau d",
      cmds="1941-06-22:1941-08-10 Gen.ltn. M. F. Lukin; 1941-08-11:1942-07-08 Gen.major/gen.ltn. K. K. Rokossovskij; "
           "1942-07-08:1943-11-16 Gen.ltn. I. Kh. Bagramjan; 1943-11-16:1945-05-09 Gen.ltn./gen.oberst K. N. Galitskij",
      fate=("Forsvarte Smolensk og Volokolamsk 1941; ble 11. gardearmé 16.04.1943. Tok Königsberg og Pillau i april 1945.",
            "Defended Smolensk and Volokolamsk in 1941; became 11th Guards Army on 16 April 1943. Took Königsberg and Pillau in April 1945.")),
    A(id="su-18a", kind="a", n=18, life="1941-06-25:1945-05-09",
      fronts="1941-06-25 f-south; 1942-07-28 f-nc1; 1942-09-03 f-tc; 1943-02-05 f-nc2; 1943-11-15 f-vor; 1944-08-05 f-4uf",
      track="1941-06-25 26.3,48.6 d; 1941-07-10 27.8,48.6 r; 1941-08-05 Pervomaysk r; 1941-09-16 35.0,47.2 d; 1941-10-10 36.0,46.9 e; "
            "1941-11-15 38.2,47.9 d; 1942-06-27 38.8,47.9 d; 1942-08-25 39.6,44.5 d; 1942-11-18 Tuapse d; 1943-01-31 38.9,44.6 a; "
            "1943-03-25 Novorossiysk d; 1943-09-30 Taman a; 1943-12-31 28.9,50.0 a; 1944-04-30 25.0,48.8 d; 1944-10-15 22.5,48.7 a; "
            "1944-12-31 21.5,48.7 a; 1945-02-15 21.0,49.0 a; 1945-04-15 19.5,49.2 a; 1945-05-08 18.5,49.3 a",
      cmds="1941-06-25:1941-10-08 Gen.ltn. A. K. Smirnov",
      fate=("Dannet av Kharkov-distriktets stab 25.06.1941. Forsvarte Tuapse og Novorossijsk 1942–43 (Malaja Zemlja), deretter Karpatene og Slovakia.",
            "Formed from the Kharkov district staff on 25 June 1941. Defended Tuapse and Novorossiysk 1942–43 (Malaya Zemlya), then the Carpathians and Slovakia.")),
    A(id="su-19a", kind="a", n=19, life="1941-06-22:1941-10-20, 1942-03-25:1945-05-09",
      fronts="1941-06-22 stavka; 1941-07-01 f-west; 1942-03-25 f-kar; 1944-11-15 stavka; 1945-02-10 f-2bf",
      track="1941-06-22 Cherkassy R; 1941-07-10 Vitebsk d; 1941-08-05 Yartsevo d; 1941-09-16 Dukhovshchina d; 1941-10-07 Vyazma e; 1941-10-20 Vyazma x; "
            "1942-03-25 31.3,66.9 d; 1944-08-31 31.3,66.9 d; 1944-11-15 Kandalaksha R; 1945-02-10 Czersk a; 1945-03-05 Koslin a; "
            "1945-03-28 Gdynia a; 1945-04-15 Kolberg d; 1945-05-08 Stralsund a",
      cmds="1941-06-22:1941-09-11 Gen.ltn. I. S. Konev; 1941-09-12:1941-10-14 Gen.ltn. M. F. Lukin",
      fate=("Fra Stavkas reserve til Vitebsk og Smolensk; omringet ved Vjazma i oktober 1941 (Lukin tatt til fange). Ny 19. armé i Karelen 1942–44 og i Pommern 1945.",
            "From the Stavka reserve to Vitebsk and Smolensk; encircled at Vyazma in October 1941 (Lukin captured). A new 19th Army in Karelia 1942–44 and in Pomerania in 1945.")),
    A(id="su-20a", kind="a", n=20, life="1941-06-22:1941-10-20, 1941-11-29:1944-04-21",
      fronts="1941-06-22 stavka; 1941-07-01 f-west; 1941-11-29 f-west; 1943-10-01 stavka; 1943-12-01 f-bry",
      track="1941-06-22 Orel R; 1941-07-10 Orsha d; 1941-08-05 32.3,54.7 e; 1941-09-16 33.2,54.9 d; 1941-10-10 34.4,55.0 e; 1941-10-20 Vyazma x; "
            "1941-11-29 Krasnaya Polyana R; 1941-12-05 37.0,56.1 a; 1942-01-31 35.6,56.0 a; 1942-08-25 Pogoreloye a; 1942-11-25 34.7,56.0 a; "
            "1943-03-25 34.0,55.6 a; 1943-09-30 32.5,55.0 d; 1943-12-31 29.7,56.3 d",
      cmds="1941-07-02:1941-08-07 Gen.ltn. P. A. Kurotsjkin; 1941-11-29:1942-03-06 Gen.major/gen.ltn. A. A. Vlasov",
      fate=("Omringet ved Smolensk og Vjazma i 1941. Ny 20. armé ved Moskva (Vlasov) og Rzjev; staben ble 3. baltiske front i april 1944.",
            "Encircled at Smolensk and Vyazma in 1941. A new 20th Army at Moscow (Vlasov) and Rzhev; its headquarters became 3rd Baltic Front in April 1944.")),
    A(id="su-21a", kind="a", n=21, life="1941-06-22:1945-05-09", rename="1943-04-16 ga 6",
      fronts="1941-06-22 stavka; 1941-07-02 f-west; 1941-07-26 f-cen1; 1941-08-25 f-bry1; 1941-09-06 f-sw; 1942-10-25 f-sw2; 1942-12-25 f-sw; "
             "1943-04-16 f-vor; 1943-09-01 stavka; 1943-11-10 f-kal; 1945-02-24 f-bry; 1945-04-01 f-len",
      track="1941-06-22 Chernigov R; 1941-07-10 Rogachev a; 1941-08-05 Gomel d; 1941-09-16 31.8,50.9 r; 1941-10-10 Sumy r; 1941-11-15 Belgorod d; "
            "1942-05-12 36.9,50.35 a; 1942-06-27 37.0,50.6 d; 1942-07-20 41.6,49.3 r; 1942-08-25 Serafimovich d; 1942-11-19 Kletskaya a; "
            "1942-11-23 Kalach a; 1943-01-31 44.25,48.78 a; 1943-03-25 Kursk R; 1943-07-04 36.2,50.95 d; 1943-08-05 36.0,50.5 a; "
            "1943-09-30 Akhtyrka R; 1943-12-31 Gorodok a; 1944-06-21 Polotsk a; 1944-07-20 Panevezys a; 1944-08-31 Siauliai d; "
            "1944-12-31 22.4,56.55 d",
      cmds="1942-10-15:1944-06-04 Gen.ltn. I. M. Tsjistjakov",
      fate=("Motangrep ved Rogatsjov–Zjlobin i juli 1941; nordlig tang i operasjon Uranus. Ble 6. gardearmé 16.04.1943; endte mot Kurland.",
            "Counterattacked at Rogachev–Zhlobin in July 1941; northern pincer in Operation Uranus. Became 6th Guards Army on 16 April 1943; ended facing Courland.")),
    A(id="su-22a", kind="a", n=22, life="1941-06-22:1945-05-09",
      fronts="1941-06-22 stavka; 1941-07-01 f-west; 1941-10-19 f-kal; 1942-12-15 f-nw; 1943-11-20 f-bry; 1945-04-01 f-len",
      track="1941-06-22 Velikiye Luki R; 1941-07-10 Polotsk d; 1941-08-05 Velikiye Luki d; 1941-09-16 Toropets r; 1941-10-10 Ostashkov d; "
            "1942-01-31 Nelidovo a; 1942-06-27 32.4,56.1 d; 1942-11-25 32.3,56.0 a; 1943-03-25 Staraya Russa d; 1943-12-31 29.6,56.6 d; "
            "1944-07-20 Rezekne a; 1944-08-31 Madona a; 1944-12-31 23.0,56.6 d",
      fate=("Fra Stavkas reserve til Polotsk og Velikije Luki i 1941; senere Rzjev, Demjansk og Latvia.",
            "From the Stavka reserve to Polotsk and Velikiye Luki in 1941; later Rzhev, Demyansk and Latvia.")),
    A(id="su-23a", kind="a", n=23, life="1941-06-22:1945-05-09",
      fronts="1941-06-22 f-len",
      track="1941-06-22 Vyborg d; 1941-08-31 Sestroretsk r; 1941-09-16 30.4,60.3 d; 1944-06-10 30.4,60.3 a; 1944-06-20 Vyborg a; "
            "1944-07-20 29.6,61.0 d; 1944-09-19 29.6,61.0 R",
      fate=("Karelske nes hele krigen: trakk seg til den gamle grensen i 1941 og tok Vyborg tilbake i juni 1944.",
            "The Karelian Isthmus throughout the war: fell back to the old border in 1941 and retook Vyborg in June 1944.")),
    A(id="su-24a", kind="a", n=24, life="1941-06-22:1941-10-20, 1942-08-27:1945-05-09", rename="1943-04-16 ga 4",
      fronts="1941-06-22 stavka; 1941-07-30 f-res; 1942-08-27 f-sw; 1943-02-15 stavka; 1943-08-10 f-vor; 1943-10-25 f-steppe; 1944-08-15 stavka; 1944-11-01 f-sw2",
      track="1941-06-22 Vyazma R; 1941-08-05 Yelnya a; 1941-09-06 Yelnya a; 1941-10-07 Vyazma e; 1941-10-20 Vyazma x; "
            "1942-08-27 44.2,48.95 a; 1942-11-23 44.1,49.0 a; 1943-01-31 44.3,48.8 a; 1943-03-25 38.0,51.5 R; 1943-08-20 Akhtyrka a; "
            "1943-09-30 Kremenchug a; 1943-12-31 Cherkassy a; 1944-02-15 Korsun a; 1944-04-30 28.0,47.4 d; 1944-08-15 28.0,47.4 R; "
            "1944-12-31 18.7,47.3 a; 1945-02-15 Szekesfehervar d; 1945-04-15 Vienna a; 1945-05-08 15.8,48.2 d",
      fate=("Tok Jelnja tilbake i september 1941 og gikk under ved Vjazma (Rakutin falt). Ny 24. armé ved Stalingrad; 4. gardearmé fra 16.04.1943, Budapest og Wien.",
            "Retook Yelnya in September 1941 and perished at Vyazma (Rakutin killed). A new 24th Army at Stalingrad; 4th Guards Army from 16 April 1943, Budapest and Vienna.")),
    A(id="su-26a", kind="a", n=26, life="1941-06-22:1941-09-25, 1942-03-25:1945-05-09",
      fronts="1941-06-22 f-sw; 1942-03-25 f-kar; 1944-11-15 stavka; 1945-01-15 f-sw2",
      track="1941-06-22 22.8,49.75 d; 1941-06-30 23.2,49.5 r; 1941-07-10 28.2,49.6 r; 1941-08-05 Kanev d; 1941-09-16 31.6,49.8 e; "
            "1942-03-25 32.0,65.0 d; 1944-11-15 32.0,65.0 R; 1945-02-15 18.3,46.95 d; 1945-03-06 18.0,46.95 d; 1945-04-15 16.5,47.3 a; 1945-05-08 15.6,47.1 a",
      cmds="1941-06-22:1941-09-25 Gen.ltn. F. J. Kostenko",
      fate=("Forsvarte San og Dnepr ved Kanev i 1941 og gikk under i Kiev-lommen. Ny 26. armé i Karelen 1942–44 og ved Balaton i 1945.",
            "Defended the San and the Dnieper at Kanev in 1941 and perished in the Kiev pocket. A new 26th Army in Karelia 1942–44 and at Lake Balaton in 1945.")),
    A(id="su-27a", kind="a", n=27, life="1941-06-22:1945-05-09", rename="1941-12-25 sh 4",
      fronts="1941-06-22 f-nw; 1942-01-22 f-kal; 1945-02-24 f-bry; 1945-04-01 f-len",
      track="1941-06-22 Riga R; 1941-06-30 26.5,56.0 d; 1941-07-10 Opochka d; 1941-08-05 Kholm d; 1941-09-16 32.0,57.2 d; 1941-12-05 Ostashkov d; "
            "1942-01-31 Toropets a; 1942-03-25 Velizh a; 1942-08-25 Velizh d; 1943-03-25 31.3,55.7 d; 1943-10-10 Nevel a; 1943-12-31 29.7,55.7 a; "
            "1944-06-21 28.9,55.6 a; 1944-07-20 Daugavpils a; 1944-08-31 25.0,56.2 d; 1944-12-31 22.6,56.4 d",
      cmds="1941-06-22:1941-12-25 Gen.major N. J. Berzarin",
      fate=("Dekket Latvia og Dvina i 1941; ble 4. sjokkarmé 25.12.1941 og angrep mot Toropets–Velizj. Senere Nevel, Polotsk og Kurland.",
            "Covered Latvia and the Dvina in 1941; became 4th Shock Army on 25 December 1941 and attacked towards Toropets–Velizh. Later Nevel, Polotsk and Courland.")),
    A(id="su-27a2", kind="a", n=27, life="1942-05-15:1945-05-09",
      fronts="1942-05-15 f-nw; 1943-04-15 stavka; 1943-08-01 f-vor; 1944-02-17 f-steppe; 1945-01-25 f-sw2",
      track="1942-05-15 32.8,57.5 d; 1943-03-25 32.0,57.8 d; 1943-04-15 39.0,51.0 R; 1943-08-20 Akhtyrka a; 1943-09-30 Bukrin a; 1943-12-31 30.8,49.5 a; "
            "1944-02-15 Korsun a; 1944-04-30 26.9,47.4 d; 1944-08-31 26.5,46.4 a; 1944-10-15 Cluj a; 1944-12-31 21.0,48.3 a; 1945-02-15 18.6,47.0 R; "
            "1945-03-06 18.3,46.9 d; 1945-04-15 16.4,46.9 a; 1945-05-08 Graz a",
      fate=("Ny 27. armé (2. formasjon): Demjansk, Akhtyrka, Korsun, Romania og Ungarn; endte i Steiermark.",
            "The new 27th Army (2nd formation): Demyansk, Akhtyrka, Korsun, Romania and Hungary; ended in Styria.")),
    A(id="su-28a", kind="a", n=28, life="1941-06-22:1941-08-10, 1942-04-10:1942-07-22, 1942-09-10:1945-05-09",
      fronts="1941-06-22 stavka; 1941-07-20 f-west; 1942-03-01 f-sw; 1942-08-07 f-se; 1944-04-25 stavka; 1944-06-15 f-sw; 1944-09-25 f-west; 1945-04-10 f-vor",
      track="1941-06-22 Bryansk R; 1941-07-20 Roslavl d; 1941-08-04 Roslavl e; 1941-08-10 32.6,53.9 x; 1942-04-10 37.0,50.2 d; 1942-05-12 36.8,50.2 a; "
            "1942-06-27 37.2,50.4 d; 1942-07-20 39.6,49.9 r; 1942-09-10 46.3,46.4 d; 1942-12-31 Elista a; 1943-01-31 41.5,47.1 a; 1943-03-25 Mius d; 1943-09-30 Melitopol a; "
            "1943-12-31 33.5,46.8 d; 1944-04-25 33.5,46.8 R; 1944-06-21 27.0,52.3 a; 1944-07-20 Brest a; 1944-08-31 22.0,52.6 d; "
            "1944-10-16 Gumbinnen a; 1944-12-31 22.3,54.55 d; 1945-02-15 21.0,54.5 a; 1945-04-15 14.7,51.8 a; 1945-05-08 13.6,52.3 a",
      cmds="1941-06-22:1941-08-04 Gen.ltn. V. J. Katsjalov",
      fate=("Gruppe Katsjalov ble omringet ved Roslavl i august 1941 (Katsjalov falt). Andre formasjon ved Kharkov våren 1942 (staben ble 4. stridsvognarmé 22.07.1942); tredje formasjon fra Astrakhan, Melitopol, i Bagration og ved Berlin.",
            "Group Kachalov was encircled at Roslavl in August 1941 (Kachalov killed). A second formation at Kharkov in spring 1942 (its headquarters became 4th Tank Army on 22 Jul 1942); a third formation from Astrakhan, at Melitopol, in Bagration and at Berlin.")),
    A(id="su-29a", kind="a", n=29, life="1941-07-15:1943-01-30",
      fronts="1941-07-15 f-west; 1941-10-19 f-kal; 1942-08-01 f-west",
      track="1941-07-15 Toropets d; 1941-08-05 31.4,55.9 d; 1941-10-10 Rzhev r; 1941-11-15 Kalinin d; 1941-12-05 Kalinin a; 1942-01-31 33.8,56.3 e; "
            "1942-06-27 34.6,56.2 d; 1942-08-25 34.3,56.2 a; 1943-01-30 34.3,56.2 d",
      fate=("Kalinin og Rzjev 1941–43; omringet vest for Rzjev i februar 1942. Staben ble 1. stridsvognarmé 30.01.1943.",
            "Kalinin and Rzhev 1941–43; encircled west of Rzhev in February 1942. The headquarters became the 1st Tank Army on 30 Jan 1943.")),
    A(id="su-30a", kind="a", n=30, life="1941-07-13:1945-05-09", rename="1943-04-16 ga 10",
      fronts="1941-07-13 f-west; 1941-10-19 f-kal; 1941-11-17 f-west; 1942-01-07 f-kal; 1943-04-16 f-west; 1943-11-15 f-bry; 1945-04-01 f-len",
      track="1941-07-13 Bely d; 1941-08-05 Dukhovshchina a; 1941-09-16 32.7,55.45 d; 1941-10-10 Rzhev r; 1941-11-15 Klin d; 1941-12-05 36.7,56.5 a; "
            "1942-01-31 34.1,56.4 a; 1942-08-25 34.35,56.3 a; 1943-03-25 Rzhev a; 1943-07-04 34.0,54.5 d; 1943-08-05 Spas-Demensk a; 1943-09-30 31.9,54.6 a; "
            "1943-12-31 30.1,56.35 a; 1944-04-30 29.4,56.6 d; 1944-07-20 27.4,56.5 a; 1944-08-31 Madona a; 1944-10-15 Riga a; 1944-12-31 22.9,56.6 d",
      cmds="1941-07-13:1941-11-17 Gen.major V. A. Khomenko",
      fate=("Forsvarte Klin i november 1941 og angrep Rzjev 1942–43. Ble 10. gardearmé 16.04.1943; Latvia og Kurland.",
            "Defended Klin in November 1941 and attacked Rzhev 1942–43. Became 10th Guards Army on 16 April 1943; Latvia and Courland.")),
    A(id="su-31a", kind="a", n=31, life="1941-07-15:1945-05-09",
      fronts="1941-07-15 stavka; 1941-07-30 f-res; 1941-10-12 f-west; 1941-10-19 f-kal; 1942-08-01 f-west; 1945-04-10 f-vor",
      track="1941-07-15 Rzhev R; 1941-09-16 33.6,56.6 d; 1941-10-10 33.8,56.4 r; 1941-11-15 Kalinin d; 1941-12-05 Kalinin a; 1942-01-31 34.9,56.4 a; "
            "1942-08-25 Pogoreloye a; 1943-03-25 34.4,55.9 a; 1943-09-30 Smolensk a; 1943-12-31 30.7,54.65 d; 1944-06-21 30.8,54.6 a; "
            "1944-07-04 Borisov a; 1944-07-20 Grodno a; 1944-08-31 22.9,54.2 d; 1944-12-31 22.4,54.3 d; 1945-02-15 20.6,54.3 a; "
            "1945-03-29 Heiligenbeil a; 1945-04-15 15.5,51.2 a; 1945-05-08 15.0,50.8 a",
      fate=("Kalinin og Rzjev 1941–42, Smolensk og Orsja 1943, Bagration og Øst-Preussen; endte i Sachsen/Böhmen.",
            "Kalinin and Rzhev 1941–42, Smolensk and Orsha 1943, Bagration and East Prussia; ended in Saxony/Bohemia.")),
    A(id="su-32a", kind="a", n=32, life="1941-07-15:1941-10-20, 1942-03-01:1944-11-15",
      fronts="1941-07-15 stavka; 1941-07-30 f-res; 1941-10-12 f-west; 1942-03-01 f-kar",
      track="1941-07-15 Vyazma R; 1941-09-16 33.8,55.0 d; 1941-10-07 Vyazma e; 1941-10-20 34.0,55.1 x; 1942-03-01 35.4,62.7 d; "
            "1944-06-21 35.4,62.7 a; 1944-07-20 32.0,62.5 a; 1944-08-31 31.8,62.4 d",
      fate=("Folkevernsdivisjoner fra Moskva; omringet ved Vjazma i oktober 1941. Ny 32. armé i Karelen (Maselga) 1942–44.",
            "Militia divisions from Moscow; encircled at Vyazma in October 1941. A new 32nd Army in Karelia (Maselga) 1942–44.")),
    A(id="su-33a", kind="a", n=33, life="1941-07-30:1945-05-09",
      fronts="1941-07-30 f-res; 1941-10-12 f-west; 1944-09-01 stavka; 1944-12-01 f-sw",
      track="1941-07-30 Vyazma R; 1941-09-16 Yelnya d; 1941-10-07 Vyazma e; 1941-10-20 Naro-Fominsk d; 1942-01-31 35.0,55.1 a; 1942-03-25 34.6,55.0 e; "
            "1942-04-20 35.3,54.9 d; 1943-03-25 Vyazma a; 1943-09-30 31.8,54.4 a; 1943-12-31 30.9,54.6 d; 1944-06-21 30.9,54.55 a; "
            "1944-07-20 24.5,54.1 a; 1944-08-31 22.9,54.4 d; 1944-09-01 22.9,54.4 R; 1944-12-31 21.6,51.5 R; 1945-02-15 Frankfurt a; "
            "1945-05-08 13.8,52.2 a",
      cmds="1941-10-25:1942-04-19 Gen.ltn. M. G. Jefremov",
      fate=("Forsvarte Naro-Fominsk 1941; hoveddelen ble omringet ved Vjazma i 1942 (Jefremov falt). Endte ved Frankfurt an der Oder og sør for Berlin.",
            "Defended Naro-Fominsk in 1941; the main body was encircled at Vyazma in 1942 (Yefremov killed). Ended at Frankfurt an der Oder and south of Berlin.")),
    A(id="su-34a", kind="a", n=34, life="1941-07-16:1944-01-15",
      fronts="1941-07-16 stavka; 1941-07-30 f-res; 1941-08-06 f-nw",
      track="1941-07-16 Mozhaysk R; 1941-08-06 Staraya Russa a; 1941-09-16 Lovat d; 1942-01-31 Demyansk a; 1943-03-25 Demyansk a; 1943-12-31 31.9,57.9 d",
      fate=("Motoffensiven ved Staraja Russa i august 1941; deretter Demjansk til 1943. Oppløst januar 1944.",
            "The counteroffensive at Staraya Russa in August 1941; then Demyansk until 1943. Disbanded January 1944.")),
    A(id="su-37a", kind="a", n=37, life="1941-08-10:1941-09-25, 1941-11-01:1945-05-09",
      fronts="1941-08-10 f-sw; 1941-11-01 f-south; 1942-07-28 f-nc1; 1942-09-03 f-tc; 1943-02-24 f-nc2; 1943-07-15 stavka; 1943-09-10 f-steppe; 1944-01-15 f-sw2",
      track="1941-08-10 Kiev d; 1941-09-16 Kiev e; 1941-11-15 38.9,47.9 d; 1941-12-05 39.6,47.4 a; 1942-06-27 38.6,48.3 d; 1942-08-25 Nalchik d; "
            "1943-01-31 41.5,45.3 a; 1943-03-25 38.5,45.2 d; 1943-09-30 Kremenchug a; 1943-12-31 Krivoy Rog a; 1944-04-30 Tiraspol d; "
            "1944-08-31 28.3,46.3 a; 1944-09-15 27.9,43.2 R",
      cmds="1941-08-10:1941-09-25 Gen.major A. A. Vlasov",
      fate=("Forsvarte Kiev 1941 og gikk under i lommen. Ny 37. armé ved Rostov, i Kaukasus og ved Dnepr; i Bulgaria fra september 1944.",
            "Defended Kiev in 1941 and perished in the pocket. A new 37th Army at Rostov, in the Caucasus and on the Dnieper; in Bulgaria from September 1944.")),
    A(id="su-38a", kind="a", n=38, life="1941-08-04:1945-05-09",
      fronts="1941-08-04 f-sw; 1942-07-15 f-vor; 1944-08-05 f-4uf",
      track="1941-08-05 Cherkassy d; 1941-09-16 Kremenchug d; 1941-10-10 Poltava r; 1941-11-15 36.8,50.1 d; 1942-05-12 36.6,50.1 a; 1942-06-27 37.0,50.5 d; "
            "1942-08-25 39.2,51.6 d; 1943-01-31 37.0,51.6 a; 1943-07-04 35.7,51.4 d; 1943-09-30 Lyutezh a; 1943-12-31 28.9,49.6 a; 1944-04-30 25.5,49.3 d; "
            "1944-07-20 Lvov a; 1944-08-31 Sanok a; 1944-10-01 Dukla a; 1944-12-31 21.5,49.2 d; 1945-02-15 20.0,49.6 a; 1945-04-15 Ostrava a; "
            "1945-05-08 Olomouc a",
      fate=("Dannet for å holde brohodet ved Tsjerkassy i 1941. Lyutezj-brohodet og Kiev 1943, Dukla-passet 1944 og Mähren 1945.",
            "Formed to hold the Cherkassy bridgehead in 1941. The Lyutezh bridgehead and Kiev 1943, the Dukla Pass 1944 and Moravia 1945.")),
    A(id="su-39a", kind="a", n=39, life="1941-12-15:1945-05-09",
      fronts="1941-12-15 f-kal; 1944-07-01 f-west",
      track="1941-12-15 Kalinin R; 1942-01-31 33.6,55.9 a; 1942-06-27 33.3,55.95 e; 1942-07-20 33.3,55.95 e; 1942-08-05 32.9,56.3 d; "
            "1943-03-25 32.6,55.9 a; 1943-09-30 Dukhovshchina a; 1943-12-31 30.6,55.15 a; 1944-06-21 30.5,55.25 a; 1944-07-20 24.5,55.2 a; "
            "1944-08-31 22.8,55.0 d; 1944-12-31 22.3,54.9 d; 1945-02-15 21.0,54.8 a; 1945-04-15 20.3,54.85 a",
      fate=("Brøt gjennom vest for Rzjev i januar 1942 og ble omringet ved Belyj i juli 1942. Senere Vitebsk og Øst-Preussen.",
            "Broke through west of Rzhev in January 1942 and was encircled near Bely in July 1942. Later Vitebsk and East Prussia.")),
    A(id="su-40a", kind="a", n=40, life="1941-08-25:1945-05-09",
      fronts="1941-08-25 f-sw; 1941-12-24 f-bry; 1942-07-09 f-vor; 1944-02-17 f-steppe",
      track="1941-08-25 33.3,51.3 d; 1941-09-16 33.7,51.2 e; 1941-10-10 34.8,51.2 r; 1941-11-15 36.4,51.6 d; 1942-06-27 37.6,51.6 d; 1942-08-25 Voronezh d; "
            "1943-01-31 37.6,51.0 a; 1943-07-04 35.9,50.9 d; 1943-09-30 Bukrin a; 1943-12-31 30.0,49.4 a; 1944-04-30 27.0,47.7 d; "
            "1944-08-31 26.3,46.7 a; 1944-12-31 21.6,48.4 a; 1945-02-15 19.8,48.4 a; 1945-04-15 18.0,48.9 a; 1945-05-08 Olomouc a",
      fate=("Konotop 1941, Voronesj 1942, Kursk-buens sørside 1943; senere Romania, Slovakia og Mähren.",
            "Konotop 1941, Voronezh 1942, the southern face of the Kursk salient 1943; later Romania, Slovakia and Moravia.")),
    A(id="su-41a", kind="a", n=41, life="1942-05-15:1943-04-06",
      fronts="1942-05-15 f-kal",
      track="1942-05-15 Bely d; 1942-11-25 Bely a; 1943-03-25 Bely a; 1943-04-06 Bely R",
      fate=("Ved Belyj i Rzjev-utspringet; angrep i operasjon Mars november 1942. Staben ble Reservefronten i april 1943.",
            "At Bely in the Rzhev salient; attacked in Operation Mars in November 1942. The headquarters became the Reserve Front in April 1943.")),
    A(id="su-42a", kind="a", n=42, life="1941-08-05:1945-05-09",
      fronts="1941-08-05 f-len; 1944-04-21 f-3baltic; 1944-10-16 f-bry; 1945-04-01 f-len",
      track="1941-08-05 Gatchina d; 1941-09-16 Pulkovo d; 1943-12-31 Pulkovo d; 1944-01-20 30.0,59.65 a; 1944-02-15 28.4,57.9 d; 1944-04-30 28.6,57.85 d; "
            "1944-07-20 Ostrov a; 1944-08-31 26.5,57.2 a; 1944-10-15 Riga a; 1944-12-31 22.7,56.6 d",
      fate=("Forsvarte Pulkovo-høydene sør for Leningrad under hele beleiringen; senere Pskov, Riga og Kurland.",
            "Defended the Pulkovo Heights south of Leningrad throughout the siege; later Pskov, Riga and Courland.")),
    A(id="su-43a", kind="a", n=43, life="1941-07-31:1945-05-09",
      fronts="1941-07-31 f-res; 1941-10-12 f-west; 1943-04-15 f-kal; 1945-02-24 f-west",
      track="1941-07-31 33.0,54.1 d; 1941-09-16 33.5,54.5 d; 1941-10-10 35.9,54.95 r; 1941-11-15 36.6,55.2 d; 1942-01-31 35.9,54.97 a; 1942-06-27 35.3,54.75 d; "
            "1943-03-25 34.0,55.2 a; 1943-09-30 32.2,55.5 a; 1943-12-31 30.6,55.35 a; 1944-06-21 30.1,55.45 a; 1944-07-20 25.0,55.7 a; "
            "1944-08-31 23.2,55.8 d; 1944-10-15 Memel a; 1944-12-31 21.4,55.5 d; 1945-02-15 21.0,54.85 a; 1945-04-15 Konigsberg a",
      fate=("Roslavl og Vjazma 1941, Malojaroslavets–Medyn ved Moskva; senere Vitebsk, Memel og Königsberg.",
            "Roslavl and Vyazma 1941, Maloyaroslavets–Medyn at Moscow; later Vitebsk, Memel and Königsberg.")),
    A(id="su-44a", kind="a", n=44, life="1941-12-30:1943-11-09",
      fronts="1941-12-30 f-crimea; 1942-05-20 f-nc1; 1942-09-03 f-tc; 1943-01-15 f-se",
      track="1941-12-30 Feodosia a; 1942-01-31 35.6,45.1 d; 1942-05-12 35.8,45.25 r; 1942-05-19 Kerch r; 1942-08-25 45.5,43.4 d; 1942-11-18 45.0,43.6 d; "
            "1943-01-31 41.5,46.6 a; 1943-03-25 Mius d; 1943-09-30 Melitopol a",
      fate=("Landsatt ved Feodosija i desember 1941 og slått på Kertsj-halvøya i mai 1942. Terek, Rostov, Mius og Melitopol; oppløst 09.11.1943.",
            "Landed at Feodosia in December 1941 and defeated on the Kerch peninsula in May 1942. The Terek, Rostov, the Mius and Melitopol; disbanded 9 November 1943.")),
    A(id="su-46a", kind="a", n=46, life="1942-08-01:1945-05-09",
      fronts="1942-08-01 f-tc; 1943-03-01 stavka; 1943-08-01 f-sw2; 1944-10-01 f-steppe",
      track="1942-08-25 41.3,43.4 d; 1942-11-18 41.3,43.4 d; 1943-01-31 Maykop a; 1943-03-01 40.0,44.6 R; 1943-08-20 Izyum a; 1943-09-30 Dnepropetrovsk a; "
            "1943-12-31 34.6,47.8 d; 1944-04-30 30.3,46.3 d; 1944-08-31 28.5,45.9 a; 1944-12-31 Budapest a; 1945-02-15 19.0,47.6 a; "
            "1945-04-15 17.0,48.0 a; 1945-05-08 16.0,48.4 a",
      fate=("Forsvarte overgangene over Kaukasus i 1942; senere Dnepr, Odessa, Budapest og Wien.",
            "Defended the Caucasus passes in 1942; later the Dnieper, Odessa, Budapest and Vienna.")),
    A(id="su-47a", kind="a", n=47, life="1942-01-28:1945-05-09",
      fronts="1942-01-28 f-crimea; 1942-05-20 f-nc1; 1942-09-03 f-tc; 1943-02-05 f-nc2; 1943-05-15 stavka; 1943-08-01 f-vor; 1944-01-15 stavka; "
             "1944-03-01 f-2bf1; 1944-04-05 f-sw",
      track="1942-01-31 35.9,45.25 d; 1942-05-12 36.2,45.3 r; 1942-08-25 Novorossiysk d; 1942-11-18 Novorossiysk d; 1943-03-25 38.0,45.1 d; "
            "1943-05-15 38.5,51.0 R; 1943-08-20 35.3,50.4 a; 1943-09-30 Bukrin a; 1943-12-31 Kanev d; 1944-04-30 Kovel d; 1944-07-20 22.3,52.2 a; "
            "1944-08-31 21.2,52.3 d; 1944-12-31 20.9,52.4 d; 1945-02-15 16.0,53.3 a; 1945-04-15 14.5,52.8 a; 1945-05-08 12.8,52.5 a",
      fate=("Kertsj og Novorossijsk 1942, Bukrin 1943, Kovel og Warszawa 1944; omringet Berlin fra nord og vest i april 1945.",
            "Kerch and Novorossiysk 1942, Bukrin 1943, Kovel and Warsaw 1944; encircled Berlin from the north and west in April 1945.")),
    A(id="su-48a", kind="a", n=48, life="1941-08-07:1941-09-25, 1942-04-20:1945-05-09",
      fronts="1941-08-07 f-nw; 1941-08-27 f-len; 1942-04-20 f-bry; 1943-02-15 f-sw; 1944-09-20 f-2bf; 1945-02-10 f-west",
      track="1941-08-07 Novgorod d; 1941-08-25 Chudovo r; 1941-09-16 31.3,59.6 d; 1942-04-20 Livny d; 1942-06-27 37.5,52.5 d; 1943-03-25 36.6,52.45 d; "
            "1943-07-04 36.7,52.4 d; 1943-08-05 36.0,52.8 a; 1943-09-30 30.4,52.4 a; 1943-12-31 30.0,52.2 a; 1944-06-21 29.8,53.1 a; "
            "1944-07-20 24.5,53.1 a; 1944-08-31 22.0,53.0 d; 1944-12-31 21.3,52.9 d; 1945-02-15 20.0,54.1 a; 1945-04-15 20.1,54.4 d",
      fate=("Novgorod-gruppen i 1941. Ny 48. armé ved Livny og Kursk, i Bobrujsk-lommen og i Øst-Preussen.",
            "The Novgorod group in 1941. A new 48th Army at Livny and Kursk, in the Bobruysk pocket and in East Prussia.")),
    A(id="su-49a", kind="a", n=49, life="1941-08-07:1945-05-09",
      fronts="1941-08-07 f-res; 1941-10-12 f-west; 1944-04-24 f-2bf",
      track="1941-08-07 Vyazma R; 1941-09-16 33.6,55.0 d; 1941-10-10 Kaluga r; 1941-11-15 Serpukhov d; 1941-12-05 Serpukhov d; 1942-01-31 35.8,54.8 a; "
            "1942-06-27 35.6,54.7 d; 1943-03-25 35.0,54.6 d; 1943-08-05 Spas-Demensk a; 1943-09-30 32.2,54.4 a; 1943-12-31 31.0,54.1 d; "
            "1944-06-21 30.9,53.95 a; 1944-07-20 24.8,53.6 a; 1944-08-31 23.0,53.4 d; 1944-12-31 21.9,53.1 d; 1945-02-15 Graudenz a; "
            "1945-03-28 Danzig a; 1945-04-15 14.4,53.2 a; 1945-05-08 12.5,53.6 a",
      fate=("Forsvarte Serpukhov sør for Moskva i 1941; Mogiljov i 1944, Danzig og Mecklenburg i 1945.",
            "Defended Serpukhov south of Moscow in 1941; Mogilev in 1944, Danzig and Mecklenburg in 1945.")),
    A(id="su-50a", kind="a", n=50, life="1941-08-16:1945-05-09",
      fronts="1941-08-16 f-bry1; 1941-11-10 f-west; 1943-07-30 f-bry; 1943-10-10 f-sw; 1944-04-24 f-2bf; 1945-02-10 f-west",
      track="1941-08-16 Bryansk d; 1941-09-16 33.8,53.3 d; 1941-10-10 Bryansk e; 1941-11-15 Tula d; 1941-12-05 Tula d; 1942-01-31 35.6,54.2 a; "
            "1942-06-27 35.0,54.1 d; 1943-03-25 35.0,54.0 d; 1943-07-12 35.0,54.0 a; 1943-08-05 34.6,53.6 a; 1943-09-30 Krichev a; 1943-12-31 31.2,53.4 d; "
            "1944-06-21 31.0,53.6 a; 1944-07-20 Grodno a; 1944-08-31 22.9,53.8 d; 1944-12-31 22.2,53.7 d; 1945-02-15 20.7,54.0 a; 1945-04-15 Konigsberg a",
      cmds="1941-08-16:1941-10-10 Gen.major M. P. Petrov",
      fate=("Omringet ved Brjansk i oktober 1941 (Petrov falt); forsvarte Tula i november–desember 1941. Endte ved Königsberg.",
            "Encircled at Bryansk in October 1941 (Petrov killed); defended Tula in November–December 1941. Ended at Königsberg.")),
    A(id="su-51a", kind="a", n=51, life="1941-08-20:1945-05-09",
      fronts="1941-08-20 stavka; 1941-12-30 f-crimea; 1942-05-20 f-nc1; 1942-07-20 f-sw; 1942-08-07 f-se; 1944-05-15 stavka; 1944-07-01 f-kal; "
             "1945-02-24 f-bry; 1945-04-01 f-len",
      track="1941-08-20 Simferopol d; 1941-09-30 Perekop d; 1941-10-20 34.2,45.8 r; 1941-11-15 Kerch r; 1941-12-30 Kerch a; 1942-01-31 35.6,45.25 d; "
            "1942-05-19 Kerch r; 1942-08-25 43.3,47.6 d; 1942-11-23 44.0,48.0 a; 1942-12-31 Kotelnikovo a; 1943-01-31 41.2,47.2 a; 1943-03-25 Mius d; "
            "1943-09-30 Melitopol a; 1943-12-31 Sivash a; 1944-04-30 Sevastopol a; 1944-07-20 Siauliai a; 1944-08-31 Jelgava d; 1944-10-15 23.2,56.9 d; "
            "1944-12-31 22.6,56.8 d",
      fate=("Forsvarte Krim i 1941, Kertsj 1942 og sørsiden ved Stalingrad; tok Sevastopol i mai 1944 og endte mot Kurland.",
            "Defended the Crimea in 1941, Kerch 1942 and the southern side at Stalingrad; took Sevastopol in May 1944 and ended facing Courland.")),
    A(id="su-52a", kind="a", n=52, life="1941-08-25:1945-05-09",
      fronts="1941-08-25 stavka; 1941-12-17 f-vol1; 1942-04-23 f-len; 1942-06-09 f-vol2; 1943-07-01 stavka; 1943-11-01 f-steppe; 1944-12-01 f-vor",
      track="1941-08-25 32.5,58.7 d; 1941-11-15 32.3,58.8 d; 1941-12-05 32.2,58.85 a; 1942-01-31 31.6,58.9 a; 1942-06-27 31.6,58.7 d; 1943-03-25 31.5,58.6 d; "
            "1943-07-01 32.5,59.0 R; 1943-12-31 Cherkassy a; 1944-02-15 Korsun a; 1944-04-30 27.4,47.3 d; 1944-08-31 27.6,46.5 a; 1944-12-01 21.8,50.6 R; "
            "1945-02-15 16.8,51.3 a; 1945-04-15 14.6,51.3 a; 1945-05-08 14.8,50.9 a",
      fate=("Tikhvin og Volkhov 1941–43, Tsjerkassy og Korsun 1944; Schlesien og Bautzen i 1945.",
            "Tikhvin and the Volkhov 1941–43, Cherkassy and Korsun 1944; Silesia and Bautzen in 1945.")),
    A(id="su-53a", kind="a", n=53, life="1942-05-01:1945-05-09",
      fronts="1942-05-01 f-nw; 1943-04-15 stavka; 1943-07-09 f-steppe",
      track="1942-05-01 32.9,57.4 d; 1943-03-25 32.6,57.7 a; 1943-04-15 38.5,51.5 R; 1943-08-05 Belgorod a; 1943-09-30 34.0,49.2 a; 1943-12-31 Kirovograd a; "
            "1944-02-15 31.6,48.9 a; 1944-04-30 28.5,47.4 d; 1944-08-31 27.0,45.8 a; 1944-10-15 21.4,46.6 a; 1944-12-31 19.3,47.9 a; "
            "1945-02-15 18.6,48.0 d; 1945-04-15 Bratislava a; 1945-05-08 Brno a",
      fate=("Demjansk 1942–43, Belgorod og Kharkov 1943, Kirovograd og Iasi 1944; Ungarn og Mähren 1945.",
            "Demyansk 1942–43, Belgorod and Kharkov 1943, Kirovograd and Iași 1944; Hungary and Moravia 1945.")),
    A(id="su-54a", kind="a", n=54, life="1941-09-05:1944-12-31",
      fronts="1941-09-05 stavka; 1941-09-26 f-len; 1942-06-09 f-vol2; 1944-02-15 f-len; 1944-04-21 f-3baltic; 1944-10-16 stavka",
      track="1941-09-05 Mga d; 1941-09-30 Sinyavino a; 1941-11-15 Volkhov d; 1941-12-05 32.0,59.5 a; 1942-01-31 31.6,59.45 a; 1942-06-27 31.7,59.4 d; "
            "1944-01-31 Lyuban a; 1944-02-15 29.5,58.5 a; 1944-04-30 28.8,57.6 d; 1944-07-20 Ostrov a; 1944-08-31 Valga a; 1944-10-15 Riga a",
      cmds="1941-09-05:1941-09-26 Marsjalk G. I. Kulik",
      fate=("Prøvde å bryte blokaden ved Sinjavino i 1941; Pogostje 1942. Oppløst desember 1944.",
            "Tried to break the blockade at Sinyavino in 1941; Pogostye 1942. Disbanded December 1944.")),
    A(id="su-55a", kind="a", n=55, life="1941-09-01:1943-12-25",
      fronts="1941-09-01 f-len",
      track="1941-09-01 Kolpino d; 1943-02-10 Kolpino a; 1943-12-25 Kolpino d",
      fate=("Forsvarte Kolpino sørøst for Leningrad; Krasnyj Bor i februar 1943. Slått sammen med 67. armé i desember 1943.",
            "Defended Kolpino south-east of Leningrad; Krasny Bor in February 1943. Merged into 67th Army in December 1943.")),
    A(id="su-56a", kind="a", n=56, life="1941-10-17:1945-05-09", rename="1943-11-20 scoast 0",
      fronts="1941-10-17 stavka; 1941-11-05 f-south; 1942-07-28 f-nc1; 1942-09-03 f-tc; 1943-02-05 f-nc2; 1943-11-20 stavka; 1944-04-08 f-se; 1944-05-15 stavka",
      track="1941-10-17 Rostov d; 1941-11-21 39.9,47.2 r; 1941-12-05 39.7,47.3 a; 1942-06-27 38.9,47.3 d; 1942-07-24 Rostov r; 1942-08-25 38.9,44.8 d; "
            "1942-11-18 38.8,44.75 d; 1943-03-25 38.3,45.0 a; 1943-09-30 Taman a; 1943-11-20 36.6,45.4 a; 1944-04-15 Feodosia a; 1944-04-30 Sevastopol a; "
            "1944-05-15 Simferopol R",
      fate=("Rostov 1941–42, Krasnodar og Kuban 1942–43, Kertsj 1943. Ble Den selvstendige kystarmeen 20.11.1943 og tok Krim i april–mai 1944.",
            "Rostov 1941–42, Krasnodar and the Kuban 1942–43, Kerch 1943. Became the Separate Coastal Army on 20 November 1943 and took the Crimea in April–May 1944.")),
    A(id="su-57a", kind="a", n=57, life="1941-12-10:1942-05-28, 1942-07-25:1943-02-01, 1943-03-01:1945-05-09",
      fronts="1941-12-10 f-south; 1942-07-25 f-sw; 1942-08-07 f-se; 1943-01-01 f-sw; 1943-03-01 f-sw2; 1943-08-01 f-steppe; 1944-04-01 f-sw2",
      track="1942-01-31 Barvenkovo a; 1942-05-12 36.8,48.8 d; 1942-05-24 Barvenkovo e; 1942-05-28 37.0,48.95 x; 1942-07-25 44.4,48.4 d; 1942-11-23 44.0,48.3 a; "
            "1943-01-31 44.4,48.65 a; 1943-03-25 37.5,49.6 d; 1943-08-05 36.8,50.0 a; 1943-09-30 34.3,48.65 a; 1943-12-31 33.6,48.1 a; 1944-04-30 29.6,46.8 d; "
            "1944-08-31 28.3,46.5 a; 1944-10-15 Belgrade a; 1944-12-31 18.8,45.9 a; 1945-02-15 18.2,46.3 d; 1945-03-06 17.8,46.4 d; "
            "1945-04-15 16.6,46.8 a; 1945-05-08 15.6,46.7 a",
      fate=("Gikk under i Barvenkovo-lommen i mai 1942. Ny 57. armé i sørtangen ved Stalingrad; senere Kharkov, Dnepr, Beograd og Ungarn.",
            "Perished in the Barvenkovo pocket in May 1942. A new 57th Army in the southern pincer at Stalingrad; later Kharkov, the Dnieper, Belgrade and Hungary.")),
    A(id="su-59a", kind="a", n=59, life="1941-12-18:1945-05-09",
      fronts="1941-12-18 f-vol1; 1942-04-23 f-len; 1942-06-09 f-vol2; 1944-02-15 f-len; 1944-11-01 stavka; 1944-12-15 f-vor",
      track="1941-12-31 32.1,58.9 a; 1942-01-31 Myasnoy Bor a; 1942-06-27 Myasnoy Bor d; 1943-03-25 31.9,58.7 d; 1944-01-20 Novgorod a; 1944-02-15 30.0,58.4 a; "
            "1944-04-30 30.0,60.3 R; 1944-07-04 28.5,60.6 a; 1944-08-31 30.0,60.3 R; 1944-12-31 Sandomierz R; 1945-02-15 Oppeln a; 1945-04-15 Ratibor a; "
            "1945-05-08 18.5,49.8 a",
      fate=("Volkhov og Novgorod 1941–44, øyene i Vyborgbukta 1944; Krakow og Schlesien 1945.",
            "The Volkhov and Novgorod 1941–44, the Vyborg Bay islands 1944; Kraków and Silesia 1945.")),
    A(id="su-60a", kind="a", n=60, life="1942-07-07:1945-05-09",
      fronts="1942-07-07 f-bry; 1942-07-09 f-vor; 1943-03-12 f-sw; 1943-10-05 f-vor",
      track="1942-07-07 Voronezh d; 1942-11-18 39.1,51.7 d; 1943-01-31 37.5,51.6 a; 1943-03-25 35.4,51.7 d; 1943-07-04 35.4,51.7 d; 1943-08-05 35.0,51.6 a; "
            "1943-09-30 30.5,51.1 a; 1943-12-31 28.3,50.5 a; 1944-04-30 25.6,49.6 d; 1944-07-20 Lvov a; 1944-08-31 21.3,50.3 a; 1944-12-31 21.4,50.1 d; "
            "1945-02-15 19.0,50.1 a; 1945-04-15 Ostrava a; 1945-05-08 Olomouc a",
      fate=("Voronesj og Kursk 1942–43, Kiev 1943, Lvov 1944; frigjorde Auschwitz 27.01.1945.",
            "Voronezh and Kursk 1942–43, Kiev 1943, Lvov 1944; liberated Auschwitz on 27 January 1945.")),
    A(id="su-61a", kind="a", n=61, life="1941-12-09:1945-05-09",
      fronts="1941-12-09 f-west; 1943-07-01 f-bry; 1943-09-15 f-sw; 1944-08-15 f-3baltic; 1944-10-16 f-sw",
      track="1941-12-09 Ryazan R; 1941-12-31 36.1,53.8 a; 1942-01-31 36.0,53.7 a; 1942-06-27 36.1,53.6 d; 1943-03-25 36.1,53.5 d; 1943-07-12 36.0,53.6 a; "
            "1943-08-05 35.8,53.3 a; 1943-09-30 30.6,51.7 a; 1943-12-31 29.5,52.2 a; 1944-06-21 27.0,52.0 d; 1944-07-20 Pinsk a; 1944-08-31 Brest R; "
            "1944-10-15 Riga a; 1944-12-31 21.4,51.9 R; 1945-02-15 15.4,53.2 a; 1945-04-15 14.2,52.9 a; 1945-05-08 12.6,53.0 a",
      fate=("Belev og Bolkhov 1942–43, Polesje og Pinsk 1944, Riga; nådde Elben i mai 1945.",
            "Belev and Bolkhov 1942–43, Polesie and Pinsk 1944, Riga; reached the Elbe in May 1945.")),
    A(id="su-62a", kind="a", n=62, life="1942-07-10:1945-05-09", rename="1943-04-16 ga 8",
      fronts="1942-07-12 f-sw; 1942-08-30 f-se; 1943-01-01 f-sw; 1943-02-15 stavka; 1943-04-20 f-sw2; 1944-06-05 f-sw",
      track="1942-07-12 43.2,48.9 d; 1942-08-25 43.6,48.7 r; 1942-09-13 44.53,48.72 d; 1942-11-18 44.55,48.73 d; 1943-02-02 44.5,48.72 a; "
            "1943-03-25 37.8,49.6 R; 1943-07-17 Izyum a; 1943-09-30 Zaporozhye a; 1943-12-31 34.5,47.7 a; 1944-04-30 30.4,46.6 d; 1944-06-21 Kovel d; "
            "1944-07-20 Lublin a; 1944-08-31 Magnuszew d; 1944-12-31 Magnuszew d; 1945-02-15 Poznan a; 1945-04-15 Seelow a; 1945-05-02 Berlin a; "
            "1945-05-08 Berlin d",
      cmds="1942-09-12:1945-05-09 Gen.ltn./gen.oberst V. I. Tsjujkov",
      fate=("Forsvarte selve Stalingrad høsten 1942; ble 8. gardearmé 16.04.1943. Odessa, Magnuszew, Poznań, Seelow og Berlin, der Weidling kapitulerte til Tsjujkov.",
            "Defended Stalingrad itself in autumn 1942; became 8th Guards Army on 16 April 1943. Odessa, Magnuszew, Poznań, Seelow and Berlin, where Weidling surrendered to Chuikov.")),
    A(id="su-63a", kind="a", n=63, life="1942-07-12:1945-05-09", rename="1942-11-05 ga 1; 1942-12-08 ga 3",
      fronts="1942-07-12 f-sw; 1942-11-05 f-sw2; 1943-11-01 f-se; 1944-05-15 stavka; 1944-06-15 f-vor",
      track="1942-07-12 41.0,49.9 d; 1942-08-25 Serafimovich d; 1942-11-18 41.8,49.8 d; 1942-12-16 41.5,49.0 a; 1943-01-31 Voroshilovgrad a; "
            "1943-03-25 38.8,48.9 d; 1943-09-30 Zaporozhye a; 1943-12-31 34.4,47.65 a; 1944-02-15 Nikopol a; "
            "1944-05-15 34.4,47.6 R; 1944-07-20 24.6,50.4 a; 1944-08-31 Sandomierz d; 1944-12-31 Sandomierz d; 1945-02-15 16.3,51.6 a; 1945-04-15 Cottbus a; "
            "1945-05-08 13.9,52.0 a",
      cmds="1942-07-12:1942-12-08 Gen.ltn. V. I. Kuznetsov; 1942-12-08:1943-10-20 Gen.ltn. D. D. Leljusjenko",
      fate=("63. armé på Don sommeren 1942; 1. gardearmé 5.11.1942 og 3. gardearmé 8.12.1942. Lille Saturn, Donbas, Zaporozje og Nikopol; Sandomierz, Schlesien og Cottbus.",
            "63rd Army on the Don in summer 1942; 1st Guards Army on 5 Nov 1942 and 3rd Guards Army on 8 Dec 1942. Little Saturn, the Donbas, Zaporozhye and Nikopol; Sandomierz, Silesia and Cottbus.")),
    A(id="su-64a", kind="a", n=64, life="1942-07-10:1945-05-09", rename="1943-04-16 ga 7",
      fronts="1942-07-12 f-sw; 1942-08-07 f-se; 1943-01-01 f-sw; 1943-02-15 stavka; 1943-04-20 f-vor; 1943-07-18 f-steppe",
      track="1942-07-12 43.2,48.3 d; 1942-08-25 44.2,48.4 d; 1942-09-15 44.55,48.6 d; 1942-11-18 44.5,48.55 d; 1943-01-31 44.45,48.68 a; "
            "1943-03-25 37.0,50.5 d; 1943-07-04 36.8,50.5 d; 1943-08-05 36.6,50.4 a; 1943-09-30 Kremenchug a; 1943-12-31 Kirovograd a; "
            "1944-04-30 27.2,47.3 d; 1944-08-31 26.5,46.3 a; 1944-12-31 19.4,47.7 a; 1945-02-15 18.5,47.9 d; 1945-04-15 17.3,48.6 a; 1945-05-08 Brno a",
      cmds="1942-08-04:1945-05-09 Gen.major/gen.oberst M. S. Sjumilov",
      fate=("Holdt Beketovka sør for Stalingrad; tok imot Paulus' kapitulasjon 31.01.1943. Ble 7. gardearmé; Belgorod, Budapest og Mähren.",
            "Held Beketovka south of Stalingrad; received Paulus's surrender on 31 January 1943. Became 7th Guards Army; Belgorod, Budapest and Moravia.")),
    A(id="su-65a", kind="ta", n=4, life="1942-07-22:1945-05-09", rename="1942-10-22 a 65",
      fronts="1942-07-22 f-sw; 1944-09-20 f-2bf",
      track="1942-07-22 43.0,49.2 a; 1942-08-25 43.3,49.2 d; 1942-11-19 Kletskaya a; 1943-01-31 44.2,48.75 a; 1943-03-25 35.3,52.0 d; 1943-07-04 35.6,52.1 d; "
            "1943-08-05 Sevsk a; 1943-09-30 31.5,52.3 a; 1943-12-31 30.2,52.4 a; 1944-06-21 29.6,52.75 a; 1944-07-04 Bobruysk a; 1944-08-31 Serock a; "
            "1944-12-31 Serock d; 1945-02-15 Graudenz a; 1945-03-28 Danzig a; 1945-04-15 Stettin a; 1945-05-08 13.2,54.0 a",
      cmds="1942-10-22:1945-05-09 Gen.ltn./gen.oberst P. I. Batov",
      fate=("4. stridsvognarmé i Don-bøyen sommeren 1942; ble 65. armé i oktober. Kletskaja, Kursk, Bobrujsk, Narew, Danzig og Stettin.",
            "4th Tank Army in the Don bend in summer 1942; became 65th Army in October. Kletskaya, Kursk, Bobruysk, the Narew, Danzig and Stettin.")),
    A(id="su-66a", kind="a", n=66, life="1942-08-27:1945-05-09", rename="1943-04-16 ga 5",
      fronts="1942-08-27 f-sw; 1943-02-15 stavka; 1943-07-08 f-vor; 1943-09-05 f-steppe; 1944-06-15 f-vor",
      track="1942-08-27 44.4,48.95 a; 1942-11-18 44.5,49.0 d; 1943-01-31 44.5,48.8 a; 1943-03-25 39.0,51.5 R; 1943-07-12 Prokhorovka a; 1943-08-05 36.4,50.6 a; "
            "1943-09-30 Kremenchug a; 1943-12-31 Kirovograd a; 1944-04-30 28.0,47.6 d; 1944-07-20 24.8,50.0 R; 1944-08-31 Sandomierz d; 1944-12-31 Sandomierz d; "
            "1945-02-15 17.6,50.8 a; 1945-04-15 14.8,51.4 a; 1945-05-08 Dresden a",
      cmds="1942-10-14:1945-05-09 Gen.ltn./gen.oberst A. S. Zjadov",
      fate=("Angrep nord for Stalingrad i 1942; som 5. gardearmé ved Prokhorovka i juli 1943, Sandomierz og Schlesien; møtte amerikanerne ved Torgau.",
            "Attacked north of Stalingrad in 1942; as 5th Guards Army at Prokhorovka in July 1943, Sandomierz and Silesia; met the Americans at Torgau.")),
    A(id="su-67a", kind="a", n=67, life="1942-10-10:1945-05-09",
      fronts="1942-10-10 f-len; 1944-04-21 f-3baltic; 1944-10-16 f-bry; 1945-04-01 f-len",
      track="1942-10-10 Neva d; 1943-01-18 Shlisselburg a; 1943-03-25 31.0,59.8 d; 1943-12-31 Kolpino d; 1944-01-20 Gatchina a; 1944-02-15 29.7,58.6 a; "
            "1944-04-30 28.4,57.75 d; 1944-08-31 Tartu a; 1944-10-15 24.5,57.2 a; 1944-12-31 22.9,56.75 d",
      fate=("Brøt blokaden ved Sjlisselburg i januar 1943 (operasjon Iskra); senere Pskov, Tartu, Riga og Kurland.",
            "Broke the blockade at Shlisselburg in January 1943 (Operation Iskra); later Pskov, Tartu, Riga and Courland.")),
    A(id="su-68a", kind="a", n=68, life="1943-02-01:1943-11-05",
      fronts="1943-02-01 f-nw; 1943-04-15 stavka; 1943-07-15 f-west",
      track="1943-02-01 31.8,57.7 a; 1943-03-25 31.6,57.8 a; 1943-04-15 34.5,55.5 R; 1943-08-05 33.0,54.8 a; 1943-09-30 31.6,54.5 a",
      fate=("Dannet av 57. armés stab for operasjon Polarstjerne ved Demjansk; Smolensk 1943; oppløst november 1943.",
            "Formed from 57th Army's staff for Operation Polar Star at Demyansk; Smolensk 1943; disbanded November 1943.")),
    A(id="su-69a", kind="a", n=69, life="1943-02-05:1945-05-09",
      fronts="1943-02-05 f-vor; 1943-07-18 f-steppe; 1943-09-15 stavka; 1944-04-15 f-sw",
      track="1943-02-05 37.6,50.6 a; 1943-03-25 36.9,50.55 d; 1943-07-04 36.9,50.45 d; 1943-08-05 36.6,50.2 a; 1943-09-15 36.0,50.5 R; 1944-04-30 24.9,51.1 d; "
            "1944-07-20 Pulawy a; 1944-08-31 Pulawy d; 1944-12-31 Pulawy d; 1945-02-15 15.4,52.3 a; 1945-04-15 Frankfurt a; 1945-05-08 13.6,52.2 a",
      fate=("Kharkov februar 1943, Belgorod ved Kursk; Puławy-brohodet 1944 og Frankfurt an der Oder 1945.",
            "Kharkov in February 1943, Belgorod at Kursk; the Puławy bridgehead 1944 and Frankfurt an der Oder 1945.")),
    A(id="su-70a", kind="a", n=70, life="1943-02-05:1945-05-09",
      fronts="1943-02-01 f-sw; 1944-11-15 f-2bf",
      track="1943-03-25 35.5,52.2 a; 1943-07-04 36.0,52.2 d; 1943-08-05 35.6,52.5 a; 1943-12-31 29.5,52.1 a; 1944-04-30 Kovel d; 1944-07-20 Brest a; "
            "1944-08-31 21.6,52.4 d; 1944-12-31 21.0,52.6 d; 1945-02-15 18.4,53.3 a; 1945-03-28 Danzig a; 1945-04-15 Stettin a; 1945-05-08 Stralsund a",
      fate=("Dannet av NKVDs grensetropper; Kursk-buens nordside 1943, Brest 1944, Pommern og Stettin 1945.",
            "Formed from NKVD border troops; the northern face of the Kursk salient 1943, Brest 1944, Pomerania and Stettin 1945.")),
    # ------------------------------------------------------------ sjokk- og gardearmeer (egne linjer)
    A(id="su-1sh", kind="sh", n=1, life="1941-11-25:1945-05-09",
      fronts="1941-11-25 f-west; 1942-02-15 f-nw; 1943-11-20 f-bry; 1944-04-21 f-3baltic; 1944-10-16 f-bry; 1945-04-01 f-len",
      track="1941-11-25 Yakhroma d; 1941-12-05 Yakhroma a; 1942-01-31 35.9,56.0 a; 1942-03-25 32.0,57.7 a; 1942-06-27 32.1,57.7 d; 1943-03-25 31.6,57.9 a; "
            "1943-12-31 29.8,57.6 d; 1944-04-30 28.6,57.5 d; 1944-07-20 27.0,57.7 a; 1944-08-31 Valga a; 1944-10-15 Riga a; 1944-12-31 22.8,56.55 d",
      fate=("Dannet for motoffensiven ved Moskva (Jakhroma, Klin); Demjansk 1942–43, Pskov, Riga og Kurland.",
            "Formed for the Moscow counteroffensive (Yakhroma, Klin); Demyansk 1942–43, Pskov, Riga and Courland.")),
    A(id="su-2sh", kind="sh", n=2, life="1941-12-25:1945-05-09",
      fronts="1941-12-25 f-vol1; 1942-04-23 f-len; 1942-06-09 f-vol2; 1943-12-10 f-len; 1944-12-15 f-2bf",
      track="1941-12-31 32.0,59.0 R; 1942-01-31 Myasnoy Bor a; 1942-03-25 31.3,59.0 a; 1942-06-25 31.3,58.95 e; 1942-07-15 32.3,59.9 R; 1942-09-15 Sinyavino a; "
            "1942-10-01 31.25,59.82 e; 1942-11-18 31.4,59.85 d; 1943-01-18 31.15,59.9 a; 1943-03-25 31.2,59.85 d; 1943-12-31 Oranienbaum R; "
            "1944-01-20 29.7,59.75 a; 1944-02-15 Narva a; 1944-08-31 Narva d; 1944-09-22 25.8,59.2 a; 1944-10-15 Tartu R; 1944-12-31 Rozan R; "
            "1945-02-15 Elbing a; 1945-03-28 18.5,54.3 a; 1945-04-15 14.7,53.6 a; 1945-05-08 Stralsund a",
      cmds="1942-04-16:1942-07-12 Gen.ltn. A. A. Vlasov",
      fate=("Omringet ved Mjasnoj Bor i juni 1942 (Vlasov tatt til fange) og på nytt ved Sinjavino i september. Brøt blokaden i 1943, Narva og Tallinn 1944, Pommern 1945.",
            "Encircled at Myasnoy Bor in June 1942 (Vlasov captured) and again at Sinyavino in September. Broke the blockade in 1943, Narva and Tallinn 1944, Pomerania 1945.")),
    A(id="su-3sh", kind="sh", n=3, life="1941-12-25:1945-05-09",
      fronts="1941-12-25 f-nw; 1942-01-22 f-kal; 1943-10-20 f-bry; 1944-12-01 stavka; 1945-01-15 f-sw",
      track="1941-12-31 Ostashkov R; 1942-01-31 31.5,57.0 a; 1942-03-25 30.9,56.4 d; 1942-11-25 Velikiye Luki a; 1943-01-17 Velikiye Luki a; "
            "1943-03-25 30.5,56.2 d; 1943-10-10 Nevel a; 1943-12-31 29.6,56.3 a; 1944-04-30 29.0,56.3 d; 1944-07-20 Rezekne a; 1944-08-31 26.0,56.8 a; "
            "1944-10-15 Riga a; 1944-12-01 21.0,52.3 R; 1945-02-15 16.0,53.4 a; 1945-04-15 14.4,52.7 a; 1945-05-02 13.38,52.52 a; 1945-05-08 Berlin d",
      fate=("Toropets–Kholm og Velikije Luki 1942–43, Nevel; heiste flagget på Riksdagen i Berlin 30.04.1945.",
            "Toropets–Kholm and Velikiye Luki 1942–43, Nevel; raised the flag on the Reichstag in Berlin on 30 April 1945.")),
    A(id="su-5sh", kind="sh", n=5, life="1942-12-09:1945-05-09",
      fronts="1942-12-09 f-se; 1944-02-15 f-sw2; 1944-09-01 stavka; 1944-10-15 f-sw",
      track="1942-12-09 43.0,48.35 a; 1942-12-31 42.6,48.2 a; 1943-01-31 41.0,47.5 a; 1943-03-25 Mius d; 1943-07-17 Mius a; 1943-09-30 36.0,47.3 a; "
            "1943-12-31 34.0,47.4 a; 1944-04-30 29.7,46.9 d; 1944-08-31 Kishinev a; 1944-10-15 22.0,51.0 R; 1944-12-31 Magnuszew d; "
            "1945-02-15 Kustrin a; 1945-04-15 Kustrin a; 1945-05-02 Berlin a; 1945-05-08 Berlin d",
      cmds="1944-09-15:1945-05-09 Gen.oberst N. J. Berzarin",
      fate=("Chir ved Stalingrad i desember 1942, Mius, Nikopol og Odessa; Küstrin-brohodet og Berlin (Berzarin ble byens første kommandant).",
            "The Chir at Stalingrad in December 1942, the Mius, Nikopol and Odessa; the Küstrin bridgehead and Berlin (Berzarin became the city's first commandant).")),
    A(id="su-2ga", kind="ga", n=2, life="1942-10-23:1945-05-09",
      fronts="1942-10-23 stavka; 1942-12-10 f-se; 1944-05-15 stavka; 1944-07-15 f-kal; 1945-02-24 f-west",
      track="1942-10-23 41.0,52.7 R; 1942-12-20 43.6,47.9 d; 1942-12-31 Kotelnikovo a; 1943-01-31 40.0,47.4 a; 1943-03-25 Mius d; 1943-08-20 Mius a; "
            "1943-09-30 Melitopol a; 1943-12-31 Perekop d; 1944-04-30 Sevastopol a; 1944-07-20 23.5,55.6 a; 1944-08-31 23.2,55.6 d; 1944-12-31 21.8,55.0 d; "
            "1945-02-15 21.0,54.9 a; 1945-04-15 20.3,54.9 a",
      cmds="1942-10-23:1943-02-02 Gen.ltn. R. J. Malinovskij",
      fate=("Stanset Mansteins undsetningsforsøk ved Mysjkova i desember 1942; Rostov, Mius, Krim, Litauen og Samland.",
            "Stopped Manstein's relief attempt on the Myshkova in December 1942; Rostov, the Mius, the Crimea, Lithuania and Samland.")),
    A(id="su-1ga", kind="ga", n=1, life="1942-12-08:1945-05-09",
      fronts="1942-12-08 f-sw2; 1943-11-15 f-vor; 1944-08-05 f-4uf",
      track="1942-12-16 41.0,49.9 a; 1943-01-31 Starobelsk a; 1943-03-25 38.0,49.0 d; "
            "1943-09-30 Dnepropetrovsk a; 1943-11-20 29.5,50.0 d; 1943-12-31 Berdichev a; 1944-04-30 25.0,48.6 d; 1944-08-31 Stryi a; 1944-10-15 Uzhgorod a; "
            "1944-12-31 21.2,49.2 d; 1945-02-15 19.6,49.6 a; 1945-04-15 Ostrava a; 1945-05-08 Olomouc a",
      fate=("Ny 1. gardearmé, dannet 8.12.1942 av 4. reservearmé: Lille Saturn, Donbas, Kiev-buen og Karpatene.",
            "A new 1st Guards Army, formed on 8 Dec 1942 from the 4th Reserve Army: Little Saturn, the Donbas, the Kiev bulge and the Carpathians.")),
    A(id="su-9ga", kind="ga", n=9, life="1945-03-01:1945-05-09",
      fronts="1945-03-01 f-sw2; 1945-04-20 f-steppe",
      track="1945-03-06 18.5,47.3 R; 1945-03-16 Szekesfehervar a; 1945-04-15 Vienna a; 1945-05-08 15.4,48.4 a",
      fate=("Dannet av 7. armés stab og luftbårne divisjoner; motangrepet ved Balaton i mars 1945 og Wien.",
            "Formed from 7th Army's staff and airborne divisions; the counterattack at Lake Balaton in March 1945 and Vienna.")),
    # ------------------------------------------------------------ stridsvognarmeer
    A(id="su-5ta", kind="ta", n=5, life="1942-06-05:1942-07-15, 1942-09-03:1943-11-10", rename="1943-04-20 a 12",
      fronts="1942-06-05 f-bry; 1942-08-15 stavka; 1942-10-25 f-sw2",
      track="1942-07-06 38.6,52.0 a; 1942-07-15 38.7,51.9 d; 1942-09-03 41.0,51.0 R; 1942-11-19 Serafimovich a; 1942-12-16 Chir a; 1943-01-31 40.5,48.6 a; "
            "1943-03-25 39.5,48.5 d; 1943-04-20 37.3,49.0 d; 1943-09-30 Zaporozhye a; 1943-11-10 Zaporozhye d",
      fate=("Motangrep vest for Voronesj i juli 1942 og oppløst 15.07.1942; ny 5. stridsvognarmé fra september 1942 brøt gjennom ved Serafimovitsj i operasjon Uranus. Ble 12. armé i april 1943; oppløst november 1943.",
            "Counterattacked west of Voronezh in July 1942 and disbanded on 15 Jul 1942; a new 5th Tank Army from September 1942 broke through at Serafimovich in Operation Uranus. Became 12th Army in April 1943; disbanded November 1943.")),
    A(id="su-3ta", kind="ta", n=3, life="1942-05-25:1945-05-09", rename="1943-05-14 gta 3",
      fronts="1942-05-25 stavka; 1942-08-20 f-west; 1942-10-01 stavka; 1943-01-10 f-vor; 1943-03-20 stavka; 1943-07-14 f-bry; 1943-08-10 stavka; 1943-09-20 f-vor",
      track="1942-05-25 Tula R; 1942-08-22 35.6,54.0 a; 1942-10-01 Tula R; 1943-01-14 Rossosh a; 1943-01-31 Valuyki a; 1943-02-16 Kharkov a; 1943-03-05 36.4,49.5 e; "
            "1943-03-20 39.0,52.5 R; 1943-07-19 36.7,53.0 a; 1943-08-10 36.0,52.9 R; 1943-09-22 Bukrin a; 1943-11-03 Lyutezh a; 1943-11-06 Kiev a; "
            "1943-12-31 Fastov a; 1944-03-31 26.9,49.2 a; 1944-04-30 25.6,49.5 R; 1944-07-20 Lvov a; 1944-08-31 Sandomierz d; 1944-12-31 Sandomierz R; "
            "1945-02-15 15.6,51.3 a; 1945-04-20 Cottbus a; 1945-04-25 13.25,52.43 a; 1945-05-08 Prague a",
      fate=("Rossosj og Kharkov vinteren 1943, deretter 3. gardestridsvognarmé: Orjol, Kiev, Lvov, Schlesien, Berlin og Praha.",
            "Rossosh and Kharkov in winter 1943, then 3rd Guards Tank Army: Orel, Kiev, Lvov, Silesia, Berlin and Prague.")),
    A(id="su-1ta", kind="ta", n=1, life="1943-02-01:1945-05-09", rename="1944-04-25 gta 1",
      fronts="1943-02-01 f-nw; 1943-04-01 f-vor; 1944-10-15 stavka; 1944-11-15 f-sw",
      track="1943-02-01 Ostashkov R; 1943-04-01 Oboyan R; 1943-07-06 36.3,51.05 d; 1943-08-05 36.0,50.6 a; 1943-09-30 35.5,50.4 R; 1943-12-31 Kazatin a; "
            "1944-03-31 Chernovtsy a; 1944-04-30 Kolomyya d; 1944-07-20 24.6,50.3 a; 1944-08-31 Sandomierz d; 1944-12-31 Magnuszew R; 1945-02-15 15.0,52.8 a; "
            "1945-03-05 Kolberg a; 1945-04-15 Seelow a; 1945-05-02 Berlin a; 1945-05-08 Berlin d",
      cmds="1943-02-01:1945-05-09 Gen.ltn./gen.oberst M. J. Katukov",
      fate=("Forsvarte Oboja-veien ved Kursk; 1. gardestridsvognarmé fra april 1944. Lvov, Weichsel–Oder, Kolberg, Seelow og Berlin.",
            "Defended the Oboyan road at Kursk; 1st Guards Tank Army from April 1944. Lvov, Vistula–Oder, Kolberg, Seelow and Berlin.")),
    A(id="su-2ta", kind="ta", n=2, life="1943-01-15:1945-05-09", rename="1944-11-20 gta 2",
      fronts="1943-01-15 f-bry; 1943-02-15 f-sw; 1943-11-01 stavka; 1944-01-15 f-vor; 1944-02-17 f-steppe; 1944-07-01 f-sw",
      track="1943-01-15 Livny R; 1943-03-01 Sevsk a; 1943-03-25 35.8,52.2 d; 1943-07-06 36.1,52.15 d; 1943-08-05 35.9,52.5 a; 1943-11-01 35.5,52.3 R; "
            "1944-01-31 30.2,49.0 a; 1944-03-31 27.5,48.0 a; 1944-04-30 27.0,47.5 d; 1944-07-20 Lublin a; 1944-08-01 21.3,52.35 a; 1944-08-31 21.9,52.0 R; "
            "1944-12-31 Magnuszew R; 1945-02-15 15.2,53.0 a; 1945-03-05 15.2,53.6 a; 1945-04-15 14.3,52.8 a; 1945-05-02 Berlin a; 1945-05-08 Berlin d",
      fate=("Kursk-buens nordside, Korsun og Uman; Lublin og slaget ved Radzymin i 1944. 2. gardestridsvognarmé fra november 1944; Pommern og Berlin.",
            "The northern face of the Kursk salient, Korsun and Uman; Lublin and the battle of Radzymin in 1944. 2nd Guards Tank Army from November 1944; Pomerania and Berlin.")),
    A(id="su-4ta", kind="ta", n=4, life="1943-07-15:1945-05-09", rename="1945-03-17 gta 4",
      fronts="1943-07-15 f-west; 1943-07-30 f-bry; 1943-08-20 stavka; 1944-02-15 f-vor",
      track="1943-07-26 36.0,53.45 a; 1943-08-20 36.5,53.5 R; 1944-03-15 Proskurov a; 1944-03-31 Kamenets a; 1944-04-30 25.5,49.2 d; 1944-07-20 Lvov a; "
            "1944-08-31 Sandomierz d; 1944-12-31 Sandomierz R; 1945-02-15 Glogau a; 1945-04-15 15.0,51.5 a; 1945-04-25 13.0,52.4 a; 1945-05-08 Prague a",
      fate=("Bolkhov under Orjol-operasjonen; Kamenets-Podolskij og Lvov 1944. 4. gardestridsvognarmé fra mars 1945; lukket ringen rundt Berlin ved Ketzin og nådde Praha.",
            "Bolkhov during the Orel operation; Kamenets-Podolsky and Lvov 1944. 4th Guards Tank Army from March 1945; closed the ring round Berlin at Ketzin and reached Prague.")),
    A(id="su-5gta", kind="gta", n=5, life="1943-02-25:1945-05-09",
      fronts="1943-02-25 stavka; 1943-07-09 f-steppe; 1943-07-11 f-vor; 1943-08-10 f-steppe; 1944-05-01 stavka; 1944-06-15 f-west; 1944-09-01 f-kal; 1944-12-15 f-2bf",
      track="1943-02-25 39.0,51.0 R; 1943-07-12 Prokhorovka a; 1943-08-05 36.4,50.4 a; 1943-08-23 Kharkov a; 1943-09-30 33.5,49.1 a; 1943-12-31 Kirovograd a; "
            "1944-02-15 Zvenigorodka a; 1944-03-31 Balta a; 1944-04-30 28.5,47.5 R; 1944-06-21 30.9,54.6 R; 1944-07-04 Minsk a; 1944-07-20 Vilnius a; "
            "1944-08-31 23.5,55.9 d; 1944-12-31 21.3,53.1 R; 1945-02-15 Elbing a; 1945-04-15 19.6,54.2 d",
      cmds="1943-02-25:1944-08-08 Gen.ltn./marsjalk av panservåpenet P. A. Rotmistrov",
      fate=("Prokhorovka 12. juli 1943, Kharkov, Korsun; Minsk og Vilnius i Bagration; Elbing i Øst-Preussen 1945.",
            "Prokhorovka on 12 July 1943, Kharkov, Korsun; Minsk and Vilnius in Bagration; Elbing in East Prussia 1945.")),
    A(id="su-6ta", kind="ta", n=6, life="1944-01-20:1945-05-09", rename="1944-09-12 gta 6",
      fronts="1944-01-20 f-vor; 1944-02-17 f-steppe; 1945-03-15 f-sw2; 1945-04-20 f-steppe",
      track="1944-01-28 Zvenigorodka a; 1944-02-15 Korsun a; 1944-03-31 29.0,47.6 a; 1944-04-30 27.3,47.4 d; 1944-08-31 Bucharest a; 1944-10-15 Debrecen a; "
            "1944-12-31 19.5,47.8 a; 1945-02-15 18.6,47.9 d; 1945-04-15 Vienna a; 1945-05-08 15.5,49.0 a",
      cmds="1944-01-20:1945-05-09 Gen.ltn./gen.oberst A. G. Kravtsjenko",
      fate=("Lukket ringen ved Zvenigorodka i Korsun-operasjonen; Iasi–Kisjinjov og Bucuresti, 6. gardestridsvognarmé fra september 1944; Debrecen, Budapest og Wien.",
            "Closed the ring at Zvenigorodka in the Korsun operation; Iași–Kishinev and Bucharest, 6th Guards Tank Army from September 1944; Debrecen, Budapest and Vienna.")),
    # ------------------------------------------------------------ kystarmeen
    A(id="su-coast", kind="coast", n=0, life="1941-07-18:1942-07-04",
      fronts="1941-07-18 f-south; 1941-08-19 stavka; 1942-01-28 f-crimea; 1942-05-20 f-nc1",
      track="1941-07-18 30.4,46.6 d; 1941-08-19 30.55,46.55 d; 1941-10-16 30.55,46.55 r; 1941-10-31 34.0,45.0 r; 1941-11-10 Sevastopol d; 1942-06-07 Sevastopol d; "
            "1942-07-01 Sevastopol e; 1942-07-04 Sevastopol x",
      cmds="1941-10-05:1942-07-04 Gen.major I. J. Petrov",
      fate=("Forsvarte Odessa august–oktober 1941 og Sevastopol fra november 1941 til juli 1942, da byen falt.",
            "Defended Odessa August–October 1941 and Sevastopol from November 1941 until July 1942, when the city fell.")),
]

# ------------------------------------------------------------ luftarmeer (VVS): plassert ved fronten de var underlagt
AIR_ARMIES = [
    A(id="su-1va", kind="va", n=1, life="1942-05-05:1945-05-09", fronts="1942-05-05 f-west"),
    A(id="su-2va", kind="va", n=2, life="1942-05-05:1945-05-09", fronts="1942-05-05 f-bry; 1942-07-09 f-vor"),
    A(id="su-3va", kind="va", n=3, life="1942-05-05:1945-05-09", fronts="1942-05-05 f-kal; 1945-02-24 f-west"),
    A(id="su-4va", kind="va", n=4, life="1942-05-22:1945-05-09", fronts="1942-05-22 f-south; 1942-07-28 f-nc1; 1942-09-03 f-tc; 1943-02-05 f-nc2; 1943-11-20 stavka; 1944-04-24 f-2bf"),
    A(id="su-5va", kind="va", n=5, life="1942-06-10:1945-05-09", fronts="1942-06-10 f-nc1; 1942-09-03 f-tc; 1943-02-05 f-nc2; 1943-07-09 f-steppe"),
    A(id="su-6va", kind="va", n=6, life="1942-06-14:1945-05-09", fronts="1942-06-14 f-nw; 1943-11-20 stavka; 1944-02-24 f-2bf1; 1944-04-05 f-sw"),
    A(id="su-7va", kind="va", n=7, life="1942-11-10:1944-11-15", fronts="1942-11-10 f-kar"),
    A(id="su-8va", kind="va", n=8, life="1942-06-09:1945-05-09", fronts="1942-06-09 f-sw; 1942-08-07 f-se; 1944-05-15 stavka; 1944-08-05 f-4uf"),
    A(id="su-13va", kind="va", n=13, life="1942-11-25:1945-05-09", fronts="1942-11-25 f-len"),
    A(id="su-14va", kind="va", n=14, life="1942-07-27:1945-05-09", fronts="1942-07-27 f-vol2; 1944-02-15 f-len; 1944-04-21 f-3baltic; 1944-10-16 f-bry; 1945-04-01 f-len"),
    A(id="su-15va", kind="va", n=15, life="1942-07-10:1945-05-09", fronts="1942-07-10 f-bry; 1945-04-01 f-len"),
    A(id="su-16va", kind="va", n=16, life="1942-08-05:1945-05-09", fronts="1942-08-05 f-sw", cmds="1942-09-28:1945-05-09 Gen.major/gen.oberst S. I. Rudenko"),
    A(id="su-17va", kind="va", n=17, life="1942-11-15:1945-05-09", fronts="1942-11-15 f-sw2"),
]
