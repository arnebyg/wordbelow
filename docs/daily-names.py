# The 100 daily board names (daily-boards.js), translated. Order: no | en | da | sv | fi | nl | fr | it | es
ROWS = """
Tinden|The Peak|Tinden|Spetsen|Huippu|De Piek|Le Pic|Il Picco|El Pico
Månen|The Moon|Månen|Månen|Kuu|De Maan|La Lune|La Luna|La Luna
Tunet|The Farmyard|Gårdspladsen|Gårdsplanen|Piha|Het Erf|La Cour|Il Cortile|El Patio
Holmen|The Islet|Holmen|Holmen|Luoto|Het Eilandje|L'Îlot|L'Isolotto|El Islote
Vidda|The Plateau|Højsletten|Fjällheden|Ylänkö|De Hoogvlakte|Le Plateau|L'Altopiano|La Meseta
Stjerna|The Star|Stjernen|Stjärnan|Tähti|De Ster|L'Étoile|La Stella|La Estrella
Grinda|The Gate|Leddet|Grinden|Veräjä|De Poort|Le Portail|Il Cancello|La Cancela
Øya|The Island|Øen|Ön|Saari|Het Eiland|L'Île|L'Isola|La Isla
Breen|The Glacier|Gletsjeren|Glaciären|Jäätikkö|De Gletsjer|Le Glacier|Il Ghiacciaio|El Glaciar
Skyen|The Cloud|Skyen|Molnet|Pilvi|De Wolk|Le Nuage|La Nuvola|La Nube
Gjerdet|The Fence|Hegnet|Stängslet|Aita|Het Hek|La Clôture|Lo Steccato|La Valla
Skjæret|The Skerry|Skæret|Skäret|Kari|De Klip|L'Écueil|Lo Scoglio|El Escollo
Ryggen|The Ridge|Ryggen|Åsen|Selänne|De Bergrug|La Crête|La Cresta|La Cresta
Regnbuen|The Rainbow|Regnbuen|Regnbågen|Sateenkaari|De Regenboog|L'Arc-en-ciel|L'Arcobaleno|El Arcoíris
Stabburet|The Storehouse|Forrådshuset|Härbret|Aitta|De Voorraadschuur|Le Grenier|Il Granaio|El Granero
Skjærgården|The Archipelago|Skærgården|Skärgården|Saaristo|De Scherenkust|L'Archipel|L'Arcipelago|El Archipiélago
Kammen|The Crest|Kammen|Kammen|Harju|De Kam|Le Faîte|Il Crinale|El Espinazo
Nordlyset|The Northern Lights|Nordlyset|Norrskenet|Revontulet|Het Noorderlicht|L'Aurore boréale|L'Aurora boreale|La Aurora boreal
Låven|The Barn|Laden|Ladan|Navetta|De Schuur|La Grange|La Stalla|El Establo
Neset|The Headland|Næsset|Näset|Niemi|De Landtong|Le Cap|Il Promontorio|El Cabo
Varden|The Cairn|Varden|Röset|Kummeli|Het Steenmannetje|Le Cairn|L'Ometto|El Mojón
Midnattssola|The Midnight Sun|Midnatssolen|Midnattssolen|Keskiyön aurinko|De Middernachtzon|Le Soleil de minuit|Il Sole di mezzanotte|El Sol de medianoche
Buret|The Cage|Buret|Buren|Häkki|De Kooi|La Cage|La Gabbia|La Jaula
Odden|The Point|Odden|Udden|Nokka|De Kaap|La Pointe|La Punta|La Punta
Knausen|The Knoll|Knolden|Knallen|Kalliokumpu|De Rotskop|La Butte|Il Poggio|El Peñasco
Isflaket|The Ice Floe|Isflagen|Isflaket|Jäälautta|De IJsschots|La Plaque de glace|La Lastra di ghiaccio|El Témpano
Løa|The Hayloft|Høloftet|Höskullen|Heinälato|De Hooizolder|Le Fenil|Il Fienile|El Pajar
Tangen|The Spit|Tangen|Tången|Kieleke|De Landpunt|La Langue de terre|La Lingua di terra|La Lengua de tierra
Hammeren|The Crag|Klinten|Hammaren|Jyrkänne|De Rotswand|La Falaise|La Rupe|El Acantilado
Rimet|The Frost|Rimen|Rimfrosten|Huurre|De Rijp|Le Givre|La Brina|La Escarcha
Åkeren|The Field|Ageren|Åkern|Pelto|De Akker|Le Champ|Il Campo|El Campo
Fjæra|The Shore|Strandkanten|Strandkanten|Ranta|De Waterlijn|L'Estran|La Battigia|La Orilla
Berget|The Rock|Klippen|Berget|Kallio|De Rots|Le Rocher|La Roccia|La Roca
Duggen|The Dew|Duggen|Daggen|Kaste|De Dauw|La Rosée|La Rugiada|El Rocío
Engen|The Meadow|Engen|Ängen|Niitty|De Wei|La Prairie|Il Prato|El Prado
Bukta|The Bay|Bugten|Bukten|Lahti|De Baai|La Baie|La Baia|La Bahía
Ura|The Scree|Stenskråningen|Uren|Louhikko|De Puinhelling|L'Éboulis|Il Ghiaione|El Pedregal
Tåka|The Fog|Tågen|Dimman|Sumu|De Mist|Le Brouillard|La Nebbia|La Niebla
Moen|The Heath|Moen|Moheden|Kangas|De Zandvlakte|La Lande|La Landa|El Páramo
Sundet|The Strait|Sundet|Sundet|Salmi|De Zeeëngte|Le Détroit|Lo Stretto|El Estrecho
Raset|The Landslide|Skredet|Raset|Vyöry|De Aardverschuiving|L'Éboulement|La Frana|El Derrumbe
Vinden|The Wind|Vinden|Vinden|Tuuli|De Wind|Le Vent|Il Vento|El Viento
Høyet|The Hay|Høet|Höet|Heinä|Het Hooi|Le Foin|Il Fieno|El Heno
Våga|The Cove|Vigen|Viken|Poukama|De Inham|La Crique|L'Insenatura|La Cala
Heia|The Moor|Heden|Heden|Nummi|De Heide|La Bruyère|La Brughiera|El Brezal
Stormen|The Storm|Stormen|Stormen|Myrsky|De Storm|La Tempête|La Tempesta|La Tormenta
Furua|The Pine|Fyrren|Furan|Mänty|De Den|Le Pin|Il Pino|El Pino
Leia|The Channel|Sejlrenden|Farleden|Väylä|De Vaargeul|Le Chenal|Il Canale|El Canal
Juvet|The Gorge|Kløften|Klyftan|Rotko|De Kloof|La Gorge|La Gola|La Garganta
Tidevannet|The Tide|Tidevandet|Tidvattnet|Vuorovesi|Het Getij|La Marée|La Marea|La Marea
Bjørka|The Birch|Birken|Björken|Koivu|De Berk|Le Bouleau|La Betulla|El Abedul
Fyret|The Lighthouse|Fyret|Fyren|Majakka|De Vuurtoren|Le Phare|Il Faro|El Faro
Lia|The Hillside|Lien|Lien|Rinne|De Helling|Le Coteau|Il Pendio|La Ladera
Skjellet|The Shell|Muslingeskallen|Snäckan|Simpukka|De Schelp|Le Coquillage|La Conchiglia|La Concha
Rogna|The Rowan|Rønnen|Rönnen|Pihlaja|De Lijsterbes|Le Sorbier|Il Sorbo|El Serbal
Naustet|The Boathouse|Bådehuset|Båthuset|Venevaja|Het Botenhuis|Le Hangar à bateaux|La Rimessa delle barche|El Cobertizo de botes
Haugen|The Hill|Højen|Kullen|Kumpu|De Heuvel|La Colline|La Collina|La Colina
Krabben|The Crab|Krabben|Krabban|Rapu|De Krab|Le Crabe|Il Granchio|El Cangrejo
Kransen|The Wreath|Kransen|Kransen|Seppele|De Krans|La Couronne|La Ghirlanda|La Corona
Brygga|The Wharf|Bryggen|Bryggan|Laituri|De Steiger|Le Quai|Il Molo|El Muelle
Toppen|The Top|Toppen|Toppen|Laki|De Top|Le Sommet|La Vetta|La Cima
Måken|The Gull|Mågen|Måsen|Lokki|De Meeuw|La Mouette|Il Gabbiano|La Gaviota
Brønnen|The Well|Brønden|Brunnen|Kaivo|De Waterput|Le Puits|Il Pozzo|El Pozo
Fjorden|The Fjord|Fjorden|Fjorden|Vuono|De Fjord|Le Fjord|Il Fiordo|El Fiordo
Stølen|The Pasture|Græsgangen|Fäboden|Laidun|De Bergweide|L'Alpage|L'Alpeggio|El Pastizal
Ærfuglen|The Eider|Edderfuglen|Ejdern|Haahka|De Eidereend|L'Eider|L'Edredone|El Eider
Kvernhuset|The Mill House|Møllehuset|Kvarnhuset|Mylly|Het Molenhuis|Le Moulin|Il Mulino|El Molino
Kulpen|The Pool|Høllet|Höljan|Suvanto|De Kolk|Le Gour|La Pozza|La Poza
Sætra|The Summer Farm|Sæteren|Sätern|Karjamaja|De Alm|Le Chalet d'alpage|La Malga|La Majada
Lunden|The Grove|Lunden|Lunden|Lehto|Het Bosje|Le Bosquet|Il Boschetto|La Arboleda
Smia|The Forge|Smedjen|Smedjan|Paja|De Smidse|La Forge|La Fucina|La Fragua
Tjernet|The Tarn|Skovsøen|Tjärnen|Lampi|Het Meertje|L'Étang|Il Laghetto|La Laguna
Snøfonna|The Snowdrift|Snedriven|Snödrivan|Kinos|De Sneeuwbank|La Congère|Il Cumulo di neve|El Ventisquero
Ørna|The Eagle|Ørnen|Örnen|Kotka|De Arend|L'Aigle|L'Aquila|El Águila
Bakeriet|The Bakery|Bageriet|Bageriet|Leipomo|De Bakkerij|La Boulangerie|La Panetteria|La Panadería
Myra|The Bog|Mosen|Myren|Suo|Het Moeras|Le Marais|La Palude|La Ciénaga
Skavlen|The Cornice|Snekanten|Snökanten|Lumireunus|De Sneeuwrichel|La Corniche|La Cornice di neve|La Cornisa
Ravnen|The Raven|Ravnen|Korpen|Korppi|De Raaf|Le Corbeau|Il Corvo|El Cuervo
Ovnen|The Oven|Ovnen|Ugnen|Uuni|De Oven|Le Four|Il Forno|El Horno
Bekken|The Brook|Bækken|Bäcken|Puro|De Beek|Le Ruisseau|Il Ruscello|El Arroyo
Fossen|The Waterfall|Vandfaldet|Vattenfallet|Vesiputous|De Waterval|La Cascade|La Cascata|La Cascada
Rypa|The Ptarmigan|Rypen|Ripan|Riekko|Het Sneeuwhoen|Le Lagopède|La Pernice bianca|La Perdiz nival
Gryta|The Pot|Gryden|Grytan|Pata|De Ketel|La Marmite|La Pentola|La Olla
Strykene|The Rapids|Strømfaldene|Forsarna|Koski|De Stroomversnelling|Les Rapides|Le Rapide|Los Rápidos
Elgen|The Moose|Elgen|Älgen|Hirvi|De Eland|L'Élan|L'Alce|El Alce
Kurven|The Basket|Kurven|Korgen|Kori|De Mand|Le Panier|Il Cesto|La Cesta
Steinura|The Boulder Field|Stenmarken|Blockmarken|Kivikko|Het Keienveld|Le Pierrier|La Pietraia|El Canchal
Reinen|The Reindeer|Rensdyret|Renen|Poro|Het Rendier|Le Renne|La Renna|El Reno
Tønna|The Barrel|Tønden|Tunnan|Tynnyri|De Ton|Le Tonneau|La Botte|El Barril
Hellen|The Slab|Stenpladen|Hällen|Paasi|De Steenplaat|La Dalle|La Lastra di pietra|La Losa
Bjørnen|The Bear|Bjørnen|Björnen|Karhu|De Beer|L'Ours|L'Orso|El Oso
Hjulet|The Wheel|Hjulet|Hjulet|Pyörä|Het Wiel|La Roue|La Ruota|La Rueda
Høgda|The Heights|Højden|Höjden|Kukkula|De Hoogte|La Hauteur|L'Altura|La Altura
Ulven|The Wolf|Ulven|Vargen|Susi|De Wolf|Le Loup|Il Lupo|El Lobo
Ringen|The Ring|Ringen|Ringen|Rengas|De Ring|L'Anneau|L'Anello|El Anillo
Egga|The Edge|Kanten|Eggen|Särmä|De Graat|L'Arête|Lo Spigolo|La Arista
Gaupa|The Lynx|Lossen|Lodjuret|Ilves|De Lynx|Le Lynx|La Lince|El Lince
Kjelda|The Spring|Kilden|Källan|Lähde|De Bron|La Source|La Sorgente|El Manantial
Skardet|The Pass|Passet|Skaret|Sola|De Bergpas|Le Col|Il Valico|El Paso
Brattlia|The Steep Slope|Brinken|Branten|Jyrkkä rinne|De Steile Helling|La Pente raide|Il Pendio ripido|La Pendiente
"""
LANGS = ["en", "da", "sv", "fi", "nl", "fr", "it", "es"]
def table():
    out = {}
    for line in ROWS.strip().splitlines():
        cols = line.split("|"); assert len(cols) == 9, line
        out[cols[0]] = dict(zip(LANGS, cols[1:]))
    return out
