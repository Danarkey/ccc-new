"""Local produce map data, taken from the live Cairns Convention Centre produce map (cairnsconvention.com.au/plan/menus/produce-map/).
Coordinates are in the map's 949 x 1080 drawing space. Cairns is the Centre's home pin."""

MAP_W, MAP_H = 949, 1080
VIEW = (60, 20, 740, 990)  # crop of the drawing shown on the page (x, y, width, height)

# Coastline traced from the live map (land is everything west of this line)
LAND = ('M-35,-35L-35,1115L654,1115L651,1114L649,1107L648,1093L656,1062L679,1020L691,990L690,984L692,975L694,965L698,960L689,947L690,933L685,928'
        'L695,916L693,888L695,878L700,870L711,861L714,853L712,846L708,839L694,827L682,811L678,802L678,800L680,795L679,769L680,749L679,745L665,735'
        'L660,728L648,699L631,674L629,668L627,648L624,639L606,606L602,601L595,598L592,593L592,583L596,569L605,551L612,545L619,533L619,531L616,529'
        'L616,527L625,517L626,511L626,507L618,504L609,505L591,521L585,520L581,516L573,510L549,532L548,539L549,545L554,556L551,560L546,560L541,557'
        'L541,545L530,533L527,528L529,523L533,521L542,518L544,511L536,501L529,495L519,473L510,468L502,462L496,444L491,440L475,433L453,414L448,408'
        'L443,400L440,392L431,382L425,367L408,350L405,337L401,328L394,323L383,325L378,322L374,316L372,310L378,293L378,260L386,245L399,233L403,226'
        'L403,218L399,207L388,199L387,198L390,182L400,153L400,135L395,120L385,103L365,78L355,68L352,63L350,55L351,50L359,34L359,30L353,20L356,-8'
        'L355,-14L344,-35Z')
ISLAND = ('M519,44L521,42L521,40L522,41L522,42L523,42L525,44L525,49L524,50L523,49L523,50L521,53L522,53L520,56L517,56L514,57L512,56L508,51L509,47'
          'L510,46L515,46L519,45Z')

CATS = {  # key: (label, colour)
    'fruit': ('Fruit', '#D9502B'),
    'veg': ('Vegetables &amp; herbs', '#3C9A5F'),
    'sea': ('Seafood', '#1B6FB3'),
    'farm': ('Meat, dairy &amp; eggs', '#C98A1E'),
    'pantry': ('Pantry &amp; drinks', '#8A5A2B'),
}

# Shared produce notes (name, category, text)
P = {
    'chillies': ('Chillies', 'veg', 'Capsicums and chillies are grown year-round in North Queensland, many by small growers cropping fewer than 10 hectares.'),
    'onions': ('Onions', 'veg', 'Onions are grown from February to August in North Queensland, with harvest in September.'),
    'cabbage': ('Cabbage', 'veg', 'Cabbages are grown twelve months of the year in North Queensland.'),
    'potatoes': ('Potatoes', 'veg', 'Sixty-five North Queensland farms grow over 30,000 tonnes of potatoes each year on 1,200 hectares of land.'),
    'pumpkin': ('Pumpkin', 'veg', 'North Queensland has 25 pumpkin farms covering 250 hectares and producing 8,700 tonnes each year.'),
    'sweet-potatoes': ('Sweet potatoes', 'veg', 'Queensland supplies all the major fresh markets and the processing sector. Mareeba produces sweet potatoes from August to November.'),
    'broccoli': ('Broccoli', 'veg', 'Broccoli is grown twelve months of the year in North Queensland, which accounts for 20% of Australia&rsquo;s production.'),
    'cauliflower': ('Cauliflower', 'veg', 'Queensland is one of the biggest producers of cauliflower in Australia.'),
    'davidson-plum': ('Davidson plum', 'fruit', 'One of the best-known rainforest fruits of Tropical North Queensland, with deep purple skin and vibrant red flesh. Its tangy taste makes it a favourite for jams and wines.'),
    'pawpaw': ('Pawpaw', 'fruit', 'Revered in many civilisations for its health-giving properties, pawpaw is eaten ripe or unripe. North Queensland has 15 farms selling over 7,000 tonnes a year.'),
    'poultry': ('Poultry', 'farm', 'Ten farms grow meat chickens in the region, including free range. The industry is estimated to be worth $50 to $60 million a year.'),
    'table-grapes': ('Table grapes', 'fruit', 'The season runs from November to May. Warm, dry summers and deep, rich soils produce high-quality green, red and black varieties.'),
    'nuts': ('Nuts', 'pantry', 'The Atherton Tablelands is one of the largest regions for peanuts, and macadamias are also farmed here.'),
    'ice-cream': ('Ice cream', 'farm', 'Mungalli Creek produces a range of organic ice creams.'),
    'mango': ('Mangoes', 'fruit', 'Around 200 farms in North Queensland cover over 2,500 hectares and produce more than 13,900 tonnes of mangoes a year.'),
    'avocado': ('Avocados', 'fruit', 'Each year 6,300 tonnes of avocados are sold from North Queensland farms.'),
    'pork': ('Pork', 'farm', 'North Queensland sells over 18,700 head each year from six farms.'),
    'beef': ('Beef', 'farm', 'More than 500 beef cattle farms cover 555,000 hectares, and a full range of organic beef is produced on the Atherton Tablelands.'),
    'tea': ('Tea', 'pantry', 'Nerada Tea, established by the Cutten brothers in 1884, is Australia&rsquo;s largest tea grower. Daintree Tea and Nucifora Tea are also grown in the region.'),
    'prawns': ('Prawns', 'sea', 'Cairns&rsquo; fishing fleet brings in Tiger, Red Spot King, Endeavour and Banana prawns, and North Queensland prawn farms supply all year round.'),
    'reef-fish': ('Reef fish', 'sea', 'Coral trout, red emperor, Spanish mackerel, nannygai, sweetlip, yellowfin tuna and many more from the Great Barrier Reef.'),
    'crabs': ('Crabs', 'sea', 'Wild-caught mud crabs from the estuaries, prized for their sweet meat, and blue swimmer crabs from the bays and coast.'),
    'rock-lobster': ('Tropical rock lobster', 'sea', 'Collected by hand by divers in reef-top waters, with the harvest regulated by the Great Barrier Reef Marine Park Authority.'),
    'oranges': ('Oranges', 'fruit', 'North Queensland grows about 400 hectares of citrus, harvested from January to October.'),
    'lettuce': ('Lettuce', 'veg', 'Many varieties are grown on specialised and mixed farms, including fancy lettuces, salad mixes, herb mixes and gourmet lettuces.'),
    'pineapples': ('Pineapples', 'fruit', 'Introduced more than 100 years ago, pineapples are now grown on large farms. Around 2,688 tonnes are sold from the region each year.'),
    'limes': ('Limes', 'fruit', 'Tahitian (Persian), West Indian (Key lime) and kaffir limes are all grown in Tropical North Queensland.'),
    'zucchini': ('Zucchini', 'veg', 'Over 50% of Australia&rsquo;s zucchinis are grown in Tropical North Queensland.'),
    'wombok': ('Wombok', 'veg', 'Field grown and harvested when the heads are firm. Cultivated in China since the 5th century and still one of Asia&rsquo;s most popular vegetables.'),
    'tomatoes': ('Tomatoes', 'veg', 'Available all year round, with the peak from December to February.'),
    'strawberries': ('Strawberries', 'fruit', 'Grown in rich red volcanic soil on the Atherton Tablelands, where the temperate weather is just right for large, succulent berries.'),
    'coffee': ('Coffee', 'pantry', 'North Queensland grows 90% of Australia&rsquo;s coffee, with Bourbon and Catuai Arabica varieties grown on local plantations.'),
    'bok-choy': ('Bok choy', 'veg', 'One of Australia&rsquo;s largest hydroponic nurseries grows fresh Asian vegetables here, including bok choy.'),
    'watermelon': ('Watermelon', 'fruit', 'Five melon farms cover 32 hectares in North Queensland, with over 1,000 tonnes sold each year.'),
    'eggs': ('Eggs', 'farm', 'Free range and barn laid. Over one and a half million cartons of eggs are sold from local farms each year.'),
    'eggplant': ('Eggplant', 'veg', 'Most of the eggplant grown in Australia comes from North Queensland.'),
    'cherry-tomato': ('Cherry tomatoes', 'veg', 'The Far North Queensland climate means cherry tomatoes can be produced all year round.'),
    'bananas': ('Bananas', 'fruit', 'Most of Australia&rsquo;s bananas are grown in Far North Queensland on about 12,000 hectares, the region&rsquo;s most valuable crop.'),
    'barramundi': ('Barramundi', 'sea', 'An Aboriginal word meaning &ldquo;large-scaled river fish&rdquo;, barramundi is one of Australia&rsquo;s finest eating fish.'),
    'sugarcane': ('Sugarcane', 'pantry', 'Grown along the tropical coast since the 1880s, with harvest between June and December.'),
    'passionfruit': ('Passionfruit', 'fruit', 'Available all year round, with local farms supplying 25% of Australia&rsquo;s passionfruit.'),
    'pepper': ('Black pepper', 'pantry', 'North Queensland has Australia&rsquo;s only black pepper farm.'),
    'cocoa': ('Cocoa', 'pantry', 'The Daintree region produces the world&rsquo;s first origin chocolate made from Australian-grown cocoa.'),
    'lychee': ('Lychees', 'fruit', 'First brought to North Queensland in the 1870s by Chinese immigrants, many of whom became market gardeners.'),
    'mangosteen': ('Mangosteen', 'fruit', 'The &ldquo;queen of tropical fruits&rdquo;. Trees take 10 to 15 years to bear fruit.'),
    'vanilla': ('Vanilla', 'pantry', 'Home to Australia&rsquo;s first commercial vanilla bean plantation, growing a premium species with a higher vanillin content.'),
    'honey': ('Honey', 'pantry', '124 honey farms sell 117 tonnes a year, made from eucalypt bushland, orchards and rainforest flowers.'),
    'herbs': ('Herbs', 'veg', 'Basil, coriander, curry leaf, lemongrass, lemon myrtle, Vietnamese mint and more. Nine basil farms produce over 729,000 bunches a year.'),
    'asian-greens': ('Asian greens', 'veg', 'One of Australia&rsquo;s largest hydroponic nurseries grows fresh-cut culinary herbs and greens for the region and the nation.'),
    'microgreens': ('Microgreens', 'veg', 'Grown at one of Australia&rsquo;s largest hydroponic nurseries, specialising in fresh-cut culinary herbs.'),
    'sunflower-sprouts': ('Sunflower sprouts', 'veg', 'Organically grown at Cairns Microgreens, free from chemical inputs and with water reused many times over.'),
    'mandarins': ('Oranges &amp; mandarins', 'fruit', 'North Queensland grows about 400 hectares of citrus, harvested from January to October.'),
    'grapefruit': ('Ruby grapefruit', 'fruit', 'Best grown in tropical climates, making Far North Queensland an ideal location.'),
    'lemons': ('Lemons', 'fruit', 'Queensland is the largest producer of lemons, with 20% from around 30 growers in Far North Queensland.'),
    'cheese': ('Cheese', 'farm', 'Award-winning cheeses from around 85 dairy farms, including havarti, blue vein, camembert, gruyere, haloumi, brie and vintage cheddar.'),
    'chocolate-gallo': ('Chocolate', 'pantry', 'Gallo Dairyland blends and tempers fine couvertures for its own hand-crafted chocolates.'),
    'yoghurt': ('Yoghurt', 'farm', 'Mungalli Creek Dairy makes award-winning biodynamic yoghurts, both set in the tub and Greek style.'),
    'milk': ('Milk &amp; cream', 'farm', 'Mungalli Creek Dairy and Gallo Dairyland produce their own fresh milk and cream.'),
    'dairy': ('Dairy', 'farm', 'Cows graze year round on lush mountain pastures, giving the milk and cream a rich flavour you can taste.'),
    'red-claw': ('Red claw crayfish', 'sea', 'A native of Far North Queensland rivers, well suited to aquaculture and harvested at 80 to 250 grams.'),
    'spirits': ('Spirits', 'pantry', 'Mt Uncle Distillery has made award-winning spirits and liqueurs since 2001, using as many local Australian ingredients as possible.'),
}

def _it(key, text=None, name=None):
    n, c, t = P[key]
    return (name or n, c, text or t)

# Places: (name, x, y, intro, items). Cairns, home of the Centre, comes first; the rest run north to south.
PLACES = [
    ('Cairns', 537, 572, 'The State&rsquo;s northern-most city and home of the Cairns Convention Centre, framed by the Wet Tropics Rainforest and the Great Barrier Reef.',
     [_it('prawns'), _it('reef-fish'), _it('crabs'), _it('rock-lobster')]),
    ('Lakeland', 116, 68, '', [_it('watermelon'), _it('pumpkin'), _it('eggplant'), _it('chillies')]),
    ('Erub Island', 513, 72, 'In the Torres Strait, Darnley Deep Seafoods supplies the Centre from fisheries managed under strict annual quotas.',
     [('Crayfish &amp; Spanish mackerel', 'sea', 'Fishing is an important source of income for the people of Erub (Darnley Island), and this supply is an early milestone for Torres Strait fishers.')]),
    ('Daintree', 366, 241, 'Tea grown in the heart of the Daintree Wilderness and Rainforest.',
     [_it('tea', 'Daintree Tea is grown in the heart of the Daintree rainforest.')]),
    ('Mossman', 360, 339, 'On the Mossman River 75 km from Cairns, the gateway to the Daintree Rainforest.',
     [_it('pineapples'), _it('cocoa'), _it('lychee'), _it('mangosteen'), _it('sugarcane'), _it('vanilla'), _it('tea', 'Daintree Tea&rsquo;s farm sits in the heart of the Daintree Wilderness and Rainforest.')]),
    ('Julatten', 352, 476, 'On the eastern edge of the Atherton Tablelands.',
     [('Herbs &amp; edible flowers', 'veg', 'Known for herb production, including edible flowers, elderflower, curry leaf, lime leaf, lemon balm and betel leaf.')]),
    ('Kuranda', 486, 498, 'A mountain village 25 km north-west of Cairns, surrounded by World Heritage rainforest.',
     [_it('honey'), _it('herbs'), _it('asian-greens')]),
    ('Koah', 434, 520, '', [_it('microgreens'), _it('sunflower-sprouts'), _it('mandarins'), _it('grapefruit'), _it('lemons')]),
    ('Mareeba', 390, 572, 'On the Atherton Tablelands at the meeting of the Barron River, Granite Creek and Emerald Creek. The name comes from an Aboriginal word meaning &ldquo;meeting of the waters&rdquo;.',
     [_it('oranges'), _it('lettuce'), _it('pineapples'), _it('limes'), _it('zucchini'), _it('wombok'), _it('tomatoes'), _it('strawberries'), _it('coffee'), _it('bok-choy'), _it('watermelon'), _it('eggs'), _it('poultry')]),
    ('Walkamin', 425, 598, '',  # nudged east of the live map's 393,605 so it doesn't sit on Mareeba and Tolga
 [_it('beef'), _it('spirits')]),
    ('Tolga', 390, 628, 'A rural town 45 km south-west of Cairns, thought to be named for its rich red volcanic soil.',
     [_it(k) for k in ('chillies', 'onions', 'cabbage', 'potatoes', 'pumpkin', 'sweet-potatoes', 'broccoli', 'cauliflower', 'davidson-plum')]),
    ('Gordonvale', 548, 635, '23 km south of Cairns and still a sugar-growing region, first settled in 1877.',
     [_it('bananas'), _it('barramundi'), _it('sugarcane')]),
    ('Dimbulah', 245, 655, '', [_it('avocado'), _it('mango'), _it('limes'), _it('tomatoes'), _it('cherry-tomato')]),
    ('Atherton', 415, 705, 'Once a timber-getters&rsquo; camp, now a thriving township, home to the restored Hou Wang Temple.',
     [_it(k) for k in ('chillies', 'onions', 'cabbage', 'potatoes', 'pumpkin', 'sweet-potatoes', 'broccoli', 'cauliflower', 'davidson-plum')]),
    ('Malanda', 476, 738,  # nudged slightly from the live map's 466,745
     'Rolling hills, waterfalls and cooler temperatures. The name Malanda is synonymous with milk and cheese across North Queensland.',
     [_it('cheese'), _it('tea'), _it('chocolate-gallo'), _it('yoghurt'), _it('milk')]),
    ('Atherton Tablelands', 427, 751, 'Rich volcanic soils across the Tablelands supply much of our fruit, meat and dairy.',
     [_it(k) for k in ('pawpaw', 'poultry', 'table-grapes', 'nuts', 'ice-cream', 'mango', 'avocado', 'pork', 'beef', 'tea')]),
    ('Wondecla', 377, 756, '', [_it('lettuce')]),
    ('Mirriwinni', 595, 763, 'A lush valley under Mt Bartle Frere, Queensland&rsquo;s highest peak.',
     [_it('vanilla', 'Broken Nose Vanilla grows sustainable, high-quality vanilla on five hectares, in the wet tropics&rsquo; hot, humid summers and warm, drier winters.')]),
    ('Innisfail', 639, 819, 'The major township of the Cassowary Coast, renowned for sugar and bananas.',
     [_it('bananas'), _it('passionfruit'), _it('pepper'), _it('pawpaw'), _it('tea', 'Nucifora Tea is grown in Wooroonooran National Park near Innisfail.')]),
    ('Millaa Millaa', 451, 837, 'The &ldquo;village in the mist&rdquo;, surrounded by dairy farms and a circuit of waterfalls.',
     [_it('dairy'), _it('red-claw')]),
    ('Silkwood', 663, 915, '', [_it('pepper', 'L&amp;L Pepperfarms grows two hectares of pepper vines, harvested by hand around October and sun-dried.')]),
    ('Mission Beach', 689, 955, '',
     [('Chocolate', 'pantry', 'Charley&rsquo;s Chocolate Factory is an innovative tree-to-bar chocolate maker.'),
      ('Frozen bananas', 'fruit', 'Feel Good Bananas are whole organic bananas, flash frozen and coated in single-origin organic chocolate.')]),
]

# Roads traced from the live map
ROADS = [
    'M548,610L554,609L559,612L571,625L591,639L608,660L612,674L613,701L611,719L603,745L604,754L609,761L629,779L646,804L660,823L658,847L667,878L666,896L654,927L618,996L617,1017L608,1046L606,1057L610,1078L620,1103',
    'M392,569L388,626L393,636L413,659L416,673L412,685L394,723L389,730L377,739L374,747L376,753L381,760L414,781L422,790L425,798L428,816L434,830L433,838L368,862L347,865L314,867L303,881L292,885L280,885L251,879L239,879L234,882L231,891L227,895L212,898L204,902L184,932L166,970L159,976L148,980L144,985L124,1082L118,1092',
    'M413,779L415,770L426,760L430,752L419,712L419,706L423,695L438,700L445,705L455,717L464,733L466,741L465,759L463,771L456,788L458,796L462,800L480,799L497,811L505,820L505,826L502,831L506,835L514,837L535,839L557,849L569,850L580,845L605,829L629,818L640,804L645,802',
    'M411,690L422,695',
    'M391,562L409,561L413,555L425,557L433,554L458,506L471,494L478,483L504,498L515,500L511,489L495,460L482,447L464,435L454,425L404,350L386,335L373,320',
    'M373,320L375,325L372,334L373,343L352,364L345,377L342,388L341,409L347,438L344,459L346,465L351,472L366,482L382,511L388,528L385,545L392,568',
    'M390,561L352,572L349,576L349,591L345,599L332,612L320,620L308,623L264,628L241,637L214,650L205,658L201,666L189,703L182,712L173,720L148,730L110,738L95,737L42,725L30,717',
    'M303,-112L302,-107L288,-91L288,-67L285,-59L282,-57L270,-60L262,-54L223,-49L211,-50L200,-54L196,-50L196,-38L194,-30L187,-20L163,-8L152,10L134,11L123,20L116,39L115,72L113,81L101,102L91,124L60,221L58,232L68,273L84,287L94,302L162,315L197,330L246,343L264,354L269,362L275,378L292,386L305,405L316,409L340,411',
    'M514,500L512,512L513,520L530,538L535,548L536,566L541,581L542,595L547,610L542,621L536,627L530,628L521,627L513,631L509,639L507,657L503,665L478,681L468,692L459,692L443,685L434,684L428,685L423,692',
    'M365,221L379,244L374,255L376,279L368,289L369,291L373,295L372,298L363,309L373,320',
    'M426,797L431,799L452,798L458,797',
]

# Simple food icons (24 x 24, drawn with a 2px rounded stroke)
ICONS = {
    'fruit': '<path d="M12 7.5c-3.2-2.2-7.5-.3-7.5 4.2C4.5 16.8 7.6 20.5 10 20.5c1 0 1.4-.5 2-.5s1 .5 2 .5c2.4 0 5.5-3.7 5.5-8.8 0-4.5-4.3-6.4-7.5-4.2z"/><path d="M12 7.5c0-2 .8-3.4 2.8-4.3"/><path d="M12.6 5.2c1.4-1.6 3.4-1.8 4.6-1.4-.4 1.6-2.2 2.6-4.6 1.4z"/>',
    'veg': '<path d="M4 20c1.5-.5 9.6-6.6 11.2-9a3.2 3.2 0 0 0-4.5-4.4C8.3 8.4 3.6 18.5 4 20z"/><path d="M8.5 12.5l1.8 1.3M10.6 9.6l1.6 1.2"/><path d="M15.5 8.5l4-4M14.5 6.5l1-3.5M17.5 9.5l3.5-1"/>',
    'sea': '<path d="M2.5 12c2.6-3.6 6.2-5 9.8-4.6 3.6.4 6 2.7 7.2 4.6-1.2 1.9-3.6 4.2-7.2 4.6-3.6.4-7.2-1-9.8-4.6z"/><path d="M19.5 12l2.5-3v6z"/><circle cx="7.6" cy="11" r="1" fill="currentColor" stroke="none"/><path d="M12 9.2c.9 1.6.9 3.9 0 5.6"/>',
    'farm': '<path d="M12 3.5c-3.6 0-6.5 6-6.5 9.8a6.5 6.5 0 0 0 13 0c0-3.8-2.9-9.8-6.5-9.8z"/><path d="M9 14.5a3 3 0 0 0 3 3"/>',
    'pantry': '<path d="M4.5 9.5h11v4.2a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"/><path d="M15.5 10.5h1.8a2.3 2.3 0 0 1 0 4.6h-1.8"/><path d="M8.5 3.5c-.9 1 .9 2 0 3.2M11.5 3.5c-.9 1 .9 2 0 3.2"/><path d="M3.5 21h13"/>',
}
