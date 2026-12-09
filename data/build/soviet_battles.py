"""Sovjetiske avdelinger i slag og trefninger (v0.8): side «soviet» i event_participant.

Utvalget følger motpartsteksten («opponent») som allerede står i events.py og engagements.py (Glantz/House, DRZW og
de enkelte slagenes standardlitteratur), og legger til fronter, armeer og stridsvogn-/mekaniserte korps som etter
samme litteratur bar hovedtyngden. Bare enheter som finnes i datamodellen er med; listen er ikke en full slagorden.
Armeer som skiftet navn står med linje-id-en (f.eks. su-62a = 62. armé / 8. gardearmé); appen viser navnet på slagets
startdato.
"""

S = lambda s: s.split()  # noqa: E731

SOVIET = {
    # ---------------------------------------------------------------- 1941
    "barbarossa-start": S("f-nw f-west f-sw"),
    "brest-festung": S("su-rd-6 su-rd-42"),
    "raseiniai": S("su-mc-3 su-mc-12 su-td-2"),
    "bialystok-minsk": S("f-west su-3a su-4a su-10a su-13a su-mc-6 su-mc-11"),
    "dubno-brody": S("f-sw su-mc-8 su-mc-9 su-mc-15 su-mc-19 su-mc-22"),
    "muenchen-bessarabia": S("f-south su-9a su-18a"),
    "smolensk-1941": S("f-west f-res f-cen1 su-16a su-19a su-20a su-21a su-13a su-24a"),
    "uman": S("f-south f-sw su-6a su-12a"),
    "odessa": S("su-coast"),
    "kiev-1941": S("f-sw su-5a su-21a su-26a su-37a su-38a"),
    "leningrad-siege": S("f-len f-vol1 f-vol2 su-42a su-55a su-67a su-23a su-8a su-2sh su-54a"),
    "krim-1941": S("su-51a su-coast f-crimea su-44a su-47a"),
    "vyazma-bryansk": S("f-west f-res f-bry1 su-16a su-19a su-20a su-24a su-32a su-3a su-13a su-50a"),
    "moskva-1941": S("f-west f-kal su-5a su-16a su-20a su-30a su-33a su-43a su-49a su-50a su-1sh su-10a su-29a su-31a"),
    "rostov-1941": S("f-south su-37a su-9a su-56a"),
    "tikhvin": S("su-4a su-52a su-54a f-vol1"),
    # ---------------------------------------------------------------- 1942
    "demyansk": S("f-nw su-11a su-34a su-1sh"),
    "kholm": S("su-3sh"),
    "rzhev": S("f-kal f-west su-22a su-29a su-30a su-31a su-39a su-41a su-20a su-mk-1 su-tk-6"),
    "kharkov-2": S("f-sw f-south su-6a su-9a su-57a su-28a su-38a su-21a su-tk-21 su-tk-23"),
    "fall-blau": S("f-bry f-sw f-south su-40a su-13a su-21a su-28a su-38a su-9a su-5ta"),
    "kaukasus": S("f-nc1 f-tc su-37a su-9a su-44a su-46a su-47a su-18a su-56a su-12a"),
    "stalingrad": S("f-sw f-se su-62a su-64a su-57a su-51a su-66a su-24a su-21a su-65a su-63a"),
    "uranus": S("f-sw2 f-sw f-se su-5ta su-63a su-21a su-65a su-51a su-57a su-64a su-tk-26 su-tk-4 su-tk-13 su-tk-28"),
    "wintergewitter": S("su-51a su-2ga su-tk-28 su-tk-13"),
    "little-saturn": S("f-sw2 f-vor su-1ga su-63a su-6a su-5ta su-tk-24 su-tk-25 su-tk-17 su-tk-18 su-gmk-1"),
    # ---------------------------------------------------------------- 1943
    "iskra": S("f-len f-vol2 su-67a su-2sh su-8a"),
    "ostrogozhsk-rossosh": S("f-vor f-bry su-40a su-3ta su-60a su-38a su-13a"),
    "kharkov-3": S("f-sw2 f-vor su-6a su-1ga su-3ta su-69a su-40a"),
    "kuban": S("f-nc2 su-56a su-18a su-37a su-9a su-47a"),
    "kursk": S("f-sw f-vor f-steppe su-13a su-70a su-48a su-65a su-60a su-2ta su-21a su-64a su-38a su-40a su-69a su-1ta su-5gta su-66a"),
    "kutuzov-rumyantsev": S("f-west f-bry f-sw f-vor f-steppe su-16a su-61a su-3a su-48a su-13a su-70a su-3ta su-4ta su-1ta su-5gta "
                            "su-66a su-21a su-64a su-27a2 su-40a su-53a su-69a"),
    "dnepr-1943": S("f-sw f-vor f-steppe f-sw2 f-se su-13a su-60a su-38a su-40a su-27a2 su-3ta su-47a su-52a su-37a su-64a "
                    "su-57a su-46a su-62a su-6a su-63a su-5sh su-2ga su-51a su-28a"),
    # ---------------------------------------------------------------- 1944
    "leningrad-novgorod": S("f-len f-vol2 f-bry su-2sh su-42a su-67a su-59a su-8a su-54a"),
    "korsun": S("f-vor f-steppe su-27a2 su-40a su-6ta su-5gta su-52a su-24a su-53a"),
    "kamenets-podolsky": S("f-vor f-steppe su-1ta su-4ta su-3ta su-38a su-40a su-60a su-1ga su-18a"),
    "krim-1944": S("f-se su-56a su-51a su-2ga su-tk-19"),
    "narva-1944": S("f-len su-2sh su-8a su-59a"),
    "bagration": S("f-kal f-west f-2bf f-sw su-21a su-43a su-39a su-5a su-16a su-31a su-5gta su-33a su-49a su-50a "
                   "su-3a su-48a su-65a su-28a su-61a"),
    "lvov-sandomierz": S("f-vor su-1ta su-3ta su-4ta su-13a su-60a su-38a su-63a su-1ga su-18a"),
    "jassy-kishinev": S("f-steppe f-sw2 su-27a2 su-52a su-6ta su-53a su-64a su-24a su-37a su-46a su-57a su-5sh su-tk-18"),
    "baltic-1944": S("f-len f-bry f-3baltic f-kal su-5gta su-21a su-27a su-51a su-2ga su-43a"),
    "kurland": S("f-kal f-bry f-len su-21a su-30a su-22a su-42a su-1sh su-27a su-51a su-67a"),
    "petsamo-kirkenes": S("f-kar su-14a"),
    "debrecen": S("f-steppe su-46a su-53a su-27a2 su-6ta su-40a su-64a"),
    "budapest": S("f-steppe f-sw2 su-46a su-64a su-6ta su-53a su-24a su-57a su-26a su-gmk-2"),
    # ---------------------------------------------------------------- 1945
    "vistula-oder": S("f-sw f-vor su-1ta su-2ta su-62a su-5sh su-33a su-69a su-61a su-47a su-3ta su-4ta su-13a su-66a su-52a su-60a su-59a"),
    "east-prussia": S("f-2bf f-west su-16a su-39a su-43a su-5a su-28a su-2ga su-31a su-50a su-48a su-65a su-70a su-5gta su-49a su-3a"),
    "pomerania": S("f-sw f-2bf su-1ta su-2ta su-3sh su-61a su-47a su-70a su-49a su-65a su-19a su-2sh"),
    "breslau": S("su-6a"),
    "fruehlingserwachen": S("f-sw2 su-26a su-57a su-24a su-27a2"),
    "vienna": S("f-steppe f-sw2 su-6ta su-9ga su-46a su-24a"),
    "seelow": S("f-sw su-62a su-1ta su-5sh su-69a"),
    "berlin": S("f-sw f-2bf f-vor su-62a su-1ta su-2ta su-3sh su-5sh su-47a su-61a su-33a su-69a su-3a su-3ta su-4ta su-13a "
                "su-66a su-52a su-28a su-63a su-65a su-70a su-49a"),
    "halbe": S("f-sw f-vor su-3a su-33a su-69a su-28a su-63a"),
    "prague": S("f-vor f-steppe f-4uf su-3ta su-4ta su-63a su-13a su-66a su-52a su-59a su-28a su-31a su-6ta su-64a su-53a su-46a "
                "su-60a su-38a su-1ga su-18a"),
    # ---------------------------------------------------------------- trefninger
    "alytus-1941": S("su-mc-3 su-td-5"),
    "grodno-1941": S("su-mc-6 su-mc-11 su-cc-6"),
    "daugavpils-1941": S("su-27a"),
    "lepel-1941": S("su-20a su-mc-5 su-mc-7"),
    "soltsy-1941": S("su-11a"),
    "mogilev-1941": S("su-rc-61 su-mc-20"),
    "yelnya-1941": S("f-res su-24a su-43a"),
    "borodino-1941": S("su-5a"),
    "tula-1941": S("su-50a"),
    "klin-solnechnogorsk-1941": S("su-16a su-30a su-1sh"),
    "novorossiysk-1942": S("su-47a"),
    "ordzhonikidze-1942": S("f-tc su-37a su-9a"),
    "mamayev-kurgan": S("su-62a"),
    "stalingrad-factories": S("su-62a"),
    "koltso-1943": S("f-sw su-21a su-24a su-65a su-57a su-62a su-64a su-66a"),
    "verkhne-kumsky-1942": S("su-tk-28 su-tk-13 su-51a"),
    "tatsinskaya-1942": S("su-tk-24"),
    "ponyri-1943": S("su-13a su-2ta su-tk-16 su-tk-19"),
    "prokhorovka-1943": S("su-5gta su-66a su-tk-29 su-tk-18 su-tk-2 su-tk-24 su-tk-14"),
    "roland-1943": S("su-69a su-5gta"),
    "bukrin-1943": S("f-vor"),
    "kiev-1943": S("f-vor su-38a su-3ta"),
    "lysianka-1944": S("su-5gta su-27a2"),
    "vitebsk-1944": S("f-kal f-west su-21a su-43a su-39a"),
    "bobruisk-1944": S("f-sw su-3a su-48a su-65a"),
    "minsk-pocket-1944": S("f-sw f-west su-5gta"),
    "brody-1944": S("f-vor su-13a su-60a su-38a su-3ta su-4ta"),
    "konrad-1945": S("f-sw2"),
    "budapest-breakout-1945": S("f-steppe"),
    "poznan-1945": S("su-62a su-69a"),
    "kustrin-1945": S("su-5sh su-62a"),
    "heiligenbeil-1945": S("f-west"),
    "koenigsberg-1945": S("f-west su-16a su-39a su-43a su-50a"),
    "reichstag-1945": S("su-3sh"),
}
