"""
The landing's texts in every language, keyed by the Ukrainian text exactly as
it stands in freshka/index.html (markup included where the phrase has it).

build.py replaces the keys, longest first, and stops if a key is missing from
the page or if any Cyrillic is left in a translated page, so a new or changed
Ukrainian phrase on the landing cannot slip through untranslated.

Rules for a translation: no ASCII quotes or apostrophes (the phrases also sit
inside HTML attributes and JS strings), so write ’ and “ ”.
"""

LANGS = ("en", "de", "es", "pt", "vi", "tr", "fr", "it", "pl", "nl", "sv", "nb", "da", "fi")

# name in its own language, og:locale, Trustpilot locale
META = {
    "uk": ("Українська", "uk_UA", "uk-UA"),
    "en": ("English", "en_US", "en-US"),
    "de": ("Deutsch", "de_DE", "de-DE"),
    "es": ("Español", "es_ES", "es-ES"),
    "pt": ("Português", "pt_BR", "pt-BR"),
    "vi": ("Tiếng Việt", "vi_VN", "vi-VN"),
    "tr": ("Türkçe", "tr_TR", "tr-TR"),
    "fr": ("Français", "fr_FR", "fr-FR"),
    "it": ("Italiano", "it_IT", "it-IT"),
    "pl": ("Polski", "pl_PL", "pl-PL"),
    "nl": ("Nederlands", "nl_NL", "nl-NL"),
    "sv": ("Svenska", "sv_SE", "sv-SE"),
    "nb": ("Norsk", "nb_NO", "nb-NO"),
    "da": ("Dansk", "da_DK", "da-DK"),
    "fi": ("Suomi", "fi_FI", "fi-FI"),
}

# <title> of the landing: the App Store name of the app in each language (60 characters at most)
TITLE = {
    "uk": "Додаток для термінів придатності продуктів: Фрешка",
    "en": "Freshka: Fridge &amp; Expiry Date Tracker",
    "de": "Freshka: Kühlschrank &amp; Haltbarkeit im Blick",
    "es": "Freshka: nevera y fechas de caducidad",
    "pt": "Freshka: geladeira e validade dos alimentos",
    "vi": "Freshka: tủ lạnh và hạn sử dụng",
    "tr": "Freshka: buzdolabı ve son kullanma tarihi",
    "fr": "Freshka: frigo et dates de péremption",
    "it": "Freshka: frigo e scadenze degli alimenti",
    "pl": "Freshka: lodówka i terminy ważności",
    "nl": "Freshka: koelkast en houdbaarheid",
    "sv": "Freshka: kylskåp och bäst före-datum",
    "nb": "Freshka: kjøleskap og utløpsdato",
    "da": "Freshka: køleskab og holdbarhed",
    "fi": "Freshka: jääkaappi ja päiväykset",
}

# The link-preview picture's headline, two lines, the accent between asterisks.
OG_HEADLINE = {
    "uk": ["Холодильник,", "*який видно*"],
    "en": ["A fridge", "*you can see*"],
    "de": ["Ein Kühlschrank,", "*den man sieht*"],
    "es": ["Tu nevera,", "*a la vista*"],
    "pt": ["Uma geladeira", "*que dá pra ver*"],
    "vi": ["Tủ lạnh", "*nhìn là thấy*"],
    "tr": ["Göz önünde", "*bir buzdolabı*"],
    "fr": ["Ton frigo,", "*sous tes yeux*"],
    "it": ["Un frigo", "*che si vede*"],
    "pl": ["Lodówka,", "*którą widać*"],
    "nl": ["Een koelkast", "*die je ziet*"],
    "sv": ["Ett kylskåp", "*du kan se*"],
    "nb": ["Et kjøleskap", "*du kan se*"],
    "da": ["Et køleskab,", "*du kan se*"],
    "fi": ["Jääkaappi,", "*jonka näet*"],
}

# uk: (en, de, es, pt, vi, tr, fr, it, pl, nl, sv, nb, da, fi); the last four come from extra/<lang>.json, see the end of the file
T = {
    # head
    "Фрешка: додаток для обліку продуктів і термінів придатності. Холодильник як картинка, ШІ читає чек і штрихкод, увечері нагадує, що зʼїсти першим": (
        "Freshka: an app to track your food and expiry dates. Your fridge as a picture, AI reads the receipt and barcode, an evening reminder says what to eat first",
        "Freshka: App für Lebensmittel und Haltbarkeit. Dein Kühlschrank als Bild, die KI liest Kassenbon und Barcode, abends erinnert sie, was zuerst gegessen werden soll",
        "Freshka: app para controlar tu comida y las fechas de caducidad. Tu nevera como un dibujo, la IA lee el tique y el código de barras, y por la noche te recuerda qué comer primero",
        "Freshka: app para controlar a comida e a validade. Sua geladeira como um desenho, a IA lê o cupom e o código de barras, e à noite lembra o que comer primeiro",
        "Freshka: ứng dụng quản lý thực phẩm và hạn sử dụng. Tủ lạnh thành một bức tranh, AI đọc hóa đơn và mã vạch, buổi tối nhắc món nào nên ăn trước",
        "Freshka: yiyecekleri ve son kullanma tarihlerini takip eden uygulama. Buzdolabın bir resim olarak, yapay zekâ fişi ve barkodu okur, akşamları önce neyi yemen gerektiğini hatırlatır",
        "Freshka : l’appli pour suivre tes aliments et leurs dates de péremption. Ton frigo en dessin, l’IA lit le ticket et le code-barres, et le soir elle te rappelle quoi manger en premier",
        "Freshka: l’app per tenere traccia del cibo e delle scadenze. Il tuo frigo come un’immagine, l’IA legge scontrino e codice a barre, e la sera ricorda cosa mangiare per primo",
        "Freshka: aplikacja do pilnowania jedzenia i terminów ważności. Twoja lodówka jako obrazek, AI czyta paragon i kod kreskowy, a wieczorem przypomina, co zjeść najpierw",
        "Freshka: app voor je eten en houdbaarheidsdata. Je koelkast als plaatje, AI leest kassabon en streepjescode, en ’s avonds herinnert ze je aan wat je eerst moet opeten",
    ),
    "Фрешка: холодильник у телефоні": (
        "Freshka: the fridge in your phone",
        "Freshka: der Kühlschrank im Handy",
        "Freshka: la nevera en tu móvil",
        "Freshka: a geladeira no celular",
        "Freshka: tủ lạnh trong điện thoại",
        "Freshka: telefonundaki buzdolabı",
        "Freshka : le frigo dans ton téléphone",
        "Freshka: il frigo nel telefono",
        "Freshka: lodówka w telefonie",
        "Freshka: de koelkast in je telefoon",
    ),
    "Сфотографуй чек, і ШІ додасть у Фрешку всі продукти з нього. На полицях видно, що скоро зіпсується": (
        "Snap the receipt and AI adds everything on it to Freshka. The shelves show what is about to go off",
        "Fotografiere den Kassenbon, und die KI trägt alles daraus in Freshka ein. In den Fächern siehst du, was bald verdirbt",
        "Haz una foto al tique y la IA añade a Freshka todo lo que hay en él. En los estantes se ve lo que está a punto de estropearse",
        "Fotografe o cupom e a IA adiciona ao Freshka tudo o que está nele. Nas prateleiras dá pra ver o que está prestes a estragar",
        "Chụp hóa đơn là AI thêm mọi món trên đó vào Freshka. Nhìn các ngăn là thấy món nào sắp hỏng",
        "Fişin fotoğrafını çek, yapay zekâ üzerindeki her şeyi Freshka’ya eklesin. Yakında bozulacak olan raflarda görünür",
        "Prends ton ticket de caisse en photo et l’IA ajoute tout son contenu dans Freshka. Sur les étagères, tu vois ce qui va bientôt se gâter",
        "Fotografa lo scontrino e l’IA aggiunge tutto a Freshka. Sui ripiani vedi cosa sta per andare a male",
        "Zrób zdjęcie paragonu, a AI doda do aplikacji Freshka wszystko, co na nim jest. Na półkach widać, co zaraz się zepsuje",
        "Maak een foto van de kassabon en AI zet alles erop in Freshka. Op de planken zie je wat bijna bederft",
    ),
    "Фрешка. Холодильник, який видно: екран додатка з намальованим холодильником і продуктами на полицях": (
        "Freshka. A fridge you can see: the app screen with a drawn fridge and food on its shelves",
        "Freshka. Ein Kühlschrank, den man sieht: der Bildschirm der App mit einem gezeichneten Kühlschrank und Lebensmitteln in den Fächern",
        "Freshka. Tu nevera, a la vista: la pantalla de la app con una nevera dibujada y comida en los estantes",
        "Freshka. Uma geladeira que dá pra ver: a tela do app com uma geladeira desenhada e comida nas prateleiras",
        "Freshka. Tủ lạnh nhìn là thấy: màn hình ứng dụng với chiếc tủ lạnh được vẽ và đồ ăn trên các ngăn",
        "Freshka. Göz önünde bir buzdolabı: çizilmiş bir buzdolabı ve raflarındaki yiyeceklerle uygulama ekranı",
        "Freshka. Un frigo sous tes yeux : l’écran de l’appli avec un frigo dessiné et des aliments sur ses étagères",
        "Freshka. Un frigo che si vede: la schermata dell’app con un frigo disegnato e il cibo sui ripiani",
        "Freshka. Lodówka, którą widać: ekran aplikacji z narysowaną lodówką i jedzeniem na półkach",
        "Freshka. Een koelkast die je ziet: het scherm van de app met een getekende koelkast en producten op de planken",
    ),
    "Холодильник як картинка: сфотографуй чек, і покупки зʼявляться на полицях. Видно, що є вдома і що скоро зіпсується, а спільний холодильник бачить уся сімʼя": (
        "Your fridge as a picture: snap the receipt and the groceries appear on the shelves. See what you have at home and what is about to go off, and share one fridge with the whole family",
        "Dein Kühlschrank als Bild: Fotografiere den Kassenbon, und der Einkauf erscheint in den Fächern. Du siehst, was zu Hause ist und was bald verdirbt, und die ganze Familie teilt sich einen Kühlschrank",
        "Tu nevera como un dibujo: haz una foto al tique y la compra aparece en los estantes. Se ve qué hay en casa y qué está a punto de estropearse, y toda la familia comparte la misma nevera",
        "Sua geladeira como um desenho: fotografe o cupom e as compras aparecem nas prateleiras. Dá pra ver o que tem em casa e o que está prestes a estragar, e a família toda divide a mesma geladeira",
        "Tủ lạnh của bạn thành một bức tranh: chụp hóa đơn là đồ vừa mua hiện lên các ngăn. Thấy ngay trong nhà còn gì, món nào sắp hỏng, và cả nhà dùng chung một tủ lạnh",
        "Buzdolabın bir resim olarak: fişin fotoğrafını çek, aldıkların raflarda belirsin. Evde ne var, ne yakında bozulacak görünür ve bütün aile aynı buzdolabını paylaşır",
        "Ton frigo en dessin : prends le ticket en photo et les courses apparaissent sur les étagères. Vois ce que tu as à la maison et ce qui va bientôt se gâter, et partage un seul frigo avec toute la famille",
        "Il tuo frigo come un’immagine: fotografa lo scontrino e la spesa compare sui ripiani. Vedi cosa hai in casa e cosa sta per andare a male, e condividi un solo frigo con tutta la famiglia",
        "Twoja lodówka jako obrazek: zrób zdjęcie paragonu, a zakupy pojawią się na półkach. Widzisz, co masz w domu i co zaraz się zepsuje, a wspólną lodówkę widzi cała rodzina",
        "Je koelkast als plaatje: maak een foto van de kassabon en je boodschappen verschijnen op de planken. Zie wat je in huis hebt en wat bijna bederft, en deel één koelkast met het hele gezin",
    ),
    "Фрешка": ("Freshka",) * 10,
    "Глупоня": ("Gluponya",) * 10,

    # header
    "Як це працює": ("How it works", "So funktioniert’s", "Cómo funciona", "Como funciona", "Cách hoạt động", "Nasıl çalışır", "Le principe", "Come funziona", "Jak to działa", "Zo werkt het"),
    "Спробувати": ("Try it", "Ausprobieren", "Pruébalo", "Experimente", "Dùng thử", "Dene", "Essayer", "Provala", "Wypróbuj", "Probeer het"),
    "Підтримка": ("Support", "Support", "Soporte", "Suporte", "Hỗ trợ", "Destek", "Assistance", "Supporto", "Wsparcie", "Support"),
    "Завантажити": ("Download", "Laden", "Descargar", "Baixar", "Tải về", "İndir", "Télécharger", "Scarica", "Pobierz", "Download"),

    # hero
    "Холодильник, <em>який видно</em>": (
        "A fridge <em>you can see</em>",
        "Ein Kühlschrank, <em>den man sieht</em>",
        "Tu nevera, <em>a la vista</em>",
        "Uma geladeira <em>que dá pra ver</em>",
        "Tủ lạnh <em>nhìn là thấy</em>",
        "Göz önünde <em>bir buzdolabı</em>",
        "Un frigo <em>sous tes yeux</em>",
        "Un frigo <em>che si vede</em>",
        "Lodówka, <em>którą widać</em>",
        "Een koelkast <em>die je ziet</em>",
    ),
    "Намалюй свій холодильник у телефоні: додаток стежить за термінами придатності, а що скоро зіпсується, видно одразу.": (
        "Draw your own fridge on your phone: the app keeps track of expiry dates, and what is about to go off shows at a glance.",
        "Zeichne deinen Kühlschrank im Handy nach: Die App behält die Haltbarkeitsdaten im Blick, und was bald verdirbt, siehst du sofort.",
        "Dibuja tu nevera en el móvil: la app vigila las fechas de caducidad y lo que está a punto de estropearse se ve al instante.",
        "Desenhe sua geladeira no celular: o app acompanha a validade e o que está prestes a estragar aparece na hora.",
        "Vẽ chiếc tủ lạnh của bạn ngay trên điện thoại: ứng dụng theo dõi hạn sử dụng, món nào sắp hỏng là thấy ngay.",
        "Buzdolabını telefonunda çiz. Yakında bozulacak olan hemen görünür.",
        "Dessine ton propre frigo dans ton téléphone. Ce qui va bientôt se gâter se voit d’un coup d’œil.",
        "Disegna il tuo frigo sul telefono. Cosa sta per andare a male si vede subito.",
        "Narysuj swoją lodówkę w telefonie. Co zaraz się zepsuje, widać od razu.",
        "Teken je eigen koelkast op je telefoon. Wat bijna bederft, zie je meteen.",
    ),
    "Завантажити в": ("Download on the", "Laden im", "Consíguelo en el", "Baixar na", "Tải về trên", "Hemen indir", "Télécharger dans l’", "Scarica su", "Pobierz w", "Download in de"),
    "Спробувати в Telegram": ("Try in Telegram", "In Telegram testen", "Probar en Telegram", "Testar no Telegram", "Thử trên Telegram", "Telegram’da dene", "Essayer sur Telegram", "Prova su Telegram", "Wypróbuj w Telegramie", "Probeer in Telegram"),
    "Екран Фрешки з намальованим холодильником": (
        "Freshka screen with a drawn fridge",
        "Freshka-Bildschirm mit einem gezeichneten Kühlschrank",
        "Pantalla de Freshka con una nevera dibujada",
        "Tela do Freshka com uma geladeira desenhada",
        "Màn hình Freshka với chiếc tủ lạnh được vẽ",
        "Çizilmiş buzdolabıyla Freshka ekranı",
        "Écran de Freshka avec un frigo dessiné",
        "Schermata di Freshka con un frigo disegnato",
        "Ekran aplikacji Freshka z narysowaną lodówką",
        "Scherm van Freshka met een getekende koelkast",
    ),

    # not a list
    "Холодильник <em>як картинка</em>": (
        "Your fridge <em>as a picture</em>",
        "Dein Kühlschrank <em>als Bild</em>",
        "Tu nevera <em>como un dibujo</em>",
        "Sua geladeira <em>como um desenho</em>",
        "Tủ lạnh <em>thành bức tranh</em>",
        "Buzdolabın <em>bir resim olarak</em>",
        "Ton frigo <em>en dessin</em>",
        "Il tuo frigo <em>come un’immagine</em>",
        "Lodówka <em>jako obrazek</em>",
        "Je koelkast <em>als plaatje</em>",
    ),
    "Їжу легше запамʼятати очима. Тому у Фрешці продукти стоять на полицях, як у тебе вдома.": (
        "Food is easier to remember by sight. So in Freshka it stands on shelves, like at home.",
        "Essen merkt man sich leichter mit den Augen. Darum stehen die Lebensmittel in Freshka in Fächern, wie bei dir zu Hause.",
        "La comida se recuerda mejor con los ojos. Por eso en Freshka los productos están en estantes, como en tu casa.",
        "A comida é mais fácil de lembrar com os olhos. Por isso, no Freshka, ela fica nas prateleiras, como na sua casa.",
        "Đồ ăn nhìn bằng mắt thì dễ nhớ hơn. Vì thế trong Freshka, đồ ăn nằm trên các ngăn, giống tủ lạnh nhà bạn.",
        "Yiyecekler gözle daha kolay hatırlanır. Bu yüzden Freshka’da ürünler, evdeki gibi raflarda durur.",
        "La nourriture se retient mieux avec les yeux. Alors dans Freshka, les aliments sont sur des étagères, comme chez toi.",
        "Il cibo si ricorda meglio con gli occhi. Per questo in Freshka i prodotti stanno sui ripiani, come a casa tua.",
        "Jedzenie łatwiej zapamiętać oczami. Dlatego w aplikacji Freshka produkty stoją na półkach, jak u ciebie w domu.",
        "Eten onthoud je makkelijker met je ogen. Daarom staan de producten in Freshka op planken, net als thuis.",
    ),
    "Звичайний додаток": ("A regular app", "Eine normale App", "Una app cualquiera", "Um app comum", "Ứng dụng thông thường", "Sıradan bir uygulama", "Une appli classique", "Un’app qualsiasi", "Zwykła aplikacja", "Een gewone app"),
    "Молоко 1 л, до 12.11": ("Milk 1 L, use by Nov 12", "Milch 1 l, bis 12.11.", "Leche 1 L, hasta el 12/11", "Leite 1 L, até 12/11", "Sữa 1 lít, hạn 12/11", "Süt 1 L, son 12.11", "Lait 1 L, jusqu’au 12/11", "Latte 1 l, entro il 12/11", "Mleko 1 l, do 12.11", "Melk 1 l, tot 12 nov"),
    "Помідори 500 г": ("Tomatoes 500 g", "Tomaten 500 g", "Tomates 500 g", "Tomates 500 g", "Cà chua 500 g", "Domates 500 g", "Tomates 500 g", "Pomodori 500 g", "Pomidory 500 g", "Tomaten 500 g"),
    "Сир чеддер, до 20.11": ("Cheddar, use by Nov 20", "Cheddar, bis 20.11.", "Queso cheddar, hasta el 20/11", "Queijo cheddar, até 20/11", "Phô mai cheddar, hạn 20/11", "Çedar peyniri, son 20.11", "Cheddar, jusqu’au 20/11", "Cheddar, entro il 20/11", "Ser cheddar, do 20.11", "Cheddar, tot 20 nov"),
    "Яйця 10 шт": ("Eggs, 10", "Eier, 10 Stück", "Huevos, 10 uds.", "Ovos, 10 un.", "Trứng 10 quả", "Yumurta 10 adet", "Œufs, 10", "Uova, 10", "Jajka, 10 sztuk", "Eieren, 10 stuks"),
    "Кефір, до 14.11": ("Kefir, use by Nov 14", "Kefir, bis 14.11.", "Kéfir, hasta el 14/11", "Kefir, até 14/11", "Kefir, hạn 14/11", "Kefir, son 14.11", "Kéfir, jusqu’au 14/11", "Kefir, entro il 14/11", "Kefir, do 14.11", "Kefir, tot 14 nov"),
    "Намальований холодильник з продуктами на полицях": (
        "A drawn fridge with food on its shelves",
        "Ein gezeichneter Kühlschrank mit Lebensmitteln in den Fächern",
        "Una nevera dibujada con comida en los estantes",
        "Uma geladeira desenhada com comida nas prateleiras",
        "Chiếc tủ lạnh được vẽ với đồ ăn trên các ngăn",
        "Raflarında yiyecekler olan çizilmiş bir buzdolabı",
        "Un frigo dessiné avec des aliments sur ses étagères",
        "Un frigo disegnato con il cibo sui ripiani",
        "Narysowana lodówka z jedzeniem na półkach",
        "Een getekende koelkast met producten op de planken",
    ),

    # ways to add
    "Як <em>додати продукти</em>": (
        "How to <em>add food</em>",
        "Lebensmittel <em>hinzufügen</em>",
        "Cómo <em>añadir comida</em>",
        "Como <em>adicionar comida</em>",
        "Cách <em>thêm đồ ăn</em>",
        "Yiyecek <em>nasıl eklenir</em>",
        "Pour <em>ajouter des aliments</em>",
        "Come <em>aggiungere il cibo</em>",
        "Jak <em>dodać jedzenie</em>",
        "Zo voeg je <em>producten toe</em>",
    ),
    "Сфотографуй покупки": ("Snap your groceries", "Fotografiere deinen Einkauf", "Haz una foto a la compra", "Fotografe as compras", "Chụp ảnh đồ vừa mua", "Aldıklarının fotoğrafını çek", "Prends tes courses en photo", "Fotografa la spesa", "Zrób zdjęcie zakupów", "Fotografeer je boodschappen"),
    "ШІ знайде на фото всі продукти й розкладе по полицях.": (
        "AI finds every item in the photo and puts it on the shelves.",
        "Die KI findet alle Lebensmittel auf dem Foto und räumt sie in die Fächer.",
        "La IA encuentra todos los productos de la foto y los coloca en los estantes.",
        "A IA encontra todos os itens da foto e coloca nas prateleiras.",
        "AI tìm mọi món trong ảnh và xếp lên các ngăn.",
        "Yapay zekâ fotoğraftaki tüm ürünleri bulur ve raflara yerleştirir.",
        "L’IA repère chaque aliment sur la photo et le range sur les étagères.",
        "L’IA trova ogni prodotto nella foto e lo mette sui ripiani.",
        "AI znajdzie na zdjęciu każdy produkt i ułoży go na półkach.",
        "AI vindt elk product op de foto en zet het op de planken.",
    ),
    "Екран додавання з фото": ("Adding food from a photo", "Hinzufügen per Foto", "Añadir productos desde una foto", "Adicionar itens por foto", "Thêm món từ ảnh chụp", "Fotoğraftan ürün ekleme", "Ajout depuis une photo", "Aggiunta del cibo da una foto", "Dodawanie ze zdjęcia", "Producten toevoegen met een foto"),
    "Вибери з каталогу": ("Pick from the catalogue", "Aus dem Katalog wählen", "Elige del catálogo", "Escolha no catálogo", "Chọn từ danh mục", "Katalogdan seç", "Choisis dans le catalogue", "Scegli dal catalogo", "Wybierz z katalogu", "Kies uit de catalogus"),
    "Натисни на малюнок, і продукт уже на полиці.": (
        "Tap a picture and the item is on the shelf.",
        "Tippe auf ein Bild, und schon liegt es im Fach.",
        "Toca un dibujo y el producto ya está en el estante.",
        "Toque num desenho e o item já está na prateleira.",
        "Chạm vào hình vẽ là món đã nằm trên ngăn.",
        "Resme dokun, ürün rafta.",
        "Touche un dessin et l’aliment est sur l’étagère.",
        "Tocca un disegno e il prodotto è sul ripiano.",
        "Dotknij obrazka, a produkt już jest na półce.",
        "Tik op een plaatje en het product staat op de plank.",
    ),
    "Каталог продуктів": ("Food catalogue", "Lebensmittelkatalog", "Catálogo de productos", "Catálogo de alimentos", "Danh mục thực phẩm", "Ürün kataloğu", "Catalogue d’aliments", "Catalogo degli alimenti", "Katalog produktów", "Productcatalogus"),
    "Штрихкод": ("Barcode", "Barcode", "Código de barras", "Código de barras", "Mã vạch", "Barkod", "Code-barres", "Codice a barre", "Kod kreskowy", "Barcode"),
    "Разом з родиною": ("Together with family", "Mit der ganzen Familie", "Con toda la familia", "Com a família toda", "Cùng cả nhà", "Ailece", "En famille", "Insieme alla famiglia", "Razem z rodziną", "Samen met het gezin"),

    # try it
    "Розклади <em>покупки</em>": (
        "Put away <em>the groceries</em>",
        "Räum den <em>Einkauf ein</em>",
        "Guarda <em>la compra</em>",
        "Guarde <em>as compras</em>",
        "Xếp <em>đồ vừa mua</em>",
        "Aldıklarını <em>yerleştir</em>",
        "Range <em>les courses</em>",
        "Metti via <em>la spesa</em>",
        "Rozpakuj <em>zakupy</em>",
        "Zet <em>de boodschappen</em> weg",
    ),
    "Перетягни їх зі столу в холодильник. Куди покладеш, там вони й будуть.": (
        "Drag them from the table into the fridge. They stay where you put them.",
        "Zieh sie vom Tisch in den Kühlschrank. Wo du sie hinlegst, da bleiben sie.",
        "Arrastra las cosas de la mesa a la nevera. Donde las dejes, ahí se quedan.",
        "Arraste as compras da mesa para a geladeira. Onde você colocar, lá elas ficam.",
        "Kéo đồ từ bàn vào tủ lạnh. Đặt ở đâu thì nằm ở đó.",
        "Masadan buzdolabına sürükle. Nereye koyarsan orada kalır.",
        "Fais glisser les courses de la table au frigo. Là où tu les poses, elles restent.",
        "Trascina la spesa dal tavolo al frigo. Dove la metti, lì resta.",
        "Przeciągnij zakupy ze stołu do lodówki. Gdzie je położysz, tam zostaną.",
        "Sleep de boodschappen van de tafel naar de koelkast. Waar je ze neerzet, daar blijven ze.",
    ),
    "Відкритий холодильник": ("Open fridge", "Offener Kühlschrank", "Nevera abierta", "Geladeira aberta", "Tủ lạnh đang mở", "Açık buzdolabı", "Frigo ouvert", "Frigo aperto", "Otwarta lodówka", "Open koelkast"),
    "Молоко": ("Milk", "Milch", "Leche", "Leite", "Sữa", "Süt", "Lait", "Latte", "Mleko", "Melk"),
    "Кефір": ("Kefir", "Kefir", "Kéfir", "Kefir", "Kefir", "Kefir", "Kéfir", "Kefir", "Kefir", "Kefir"),
    "Кетчуп": ("Ketchup", "Ketchup", "Kétchup", "Ketchup", "Tương cà", "Ketçap", "Ketchup", "Ketchup", "Ketchup", "Ketchup"),
    "Вода": ("Water", "Wasser", "Agua", "Água", "Nước", "Su", "Eau", "Acqua", "Woda", "Water"),
    "Чеддер": ("Cheddar", "Cheddar", "Cheddar", "Cheddar", "Phô mai cheddar", "Çedar", "Cheddar", "Cheddar", "Cheddar", "Cheddar"),
    "Яйця": ("Eggs", "Eier", "Huevos", "Ovos", "Trứng", "Yumurta", "Œufs", "Uova", "Jajka", "Eieren"),
    "Йогурт": ("Yoghurt", "Joghurt", "Yogur", "Iogurte", "Sữa chua", "Yoğurt", "Yaourt", "Yogurt", "Jogurt", "Yoghurt"),
    "Ковбаса": ("Sausage", "Wurst", "Salchichón", "Salame", "Xúc xích", "Salam", "Saucisson", "Salame", "Kiełbasa", "Worst"),
    "Борщ": ("Borscht", "Borschtsch", "Borsch", "Borscht", "Súp borscht", "Borş", "Bortsch", "Borscht", "Barszcz", "Borsjtsj"),
    "Помідори": ("Tomatoes", "Tomaten", "Tomates", "Tomates", "Cà chua", "Domates", "Tomates", "Pomodori", "Pomidory", "Tomaten"),
    "Огірки": ("Cucumbers", "Gurken", "Pepinos", "Pepinos", "Dưa chuột", "Salatalık", "Concombres", "Cetrioli", "Ogórki", "Komkommers"),
    "Морква": ("Carrots", "Möhren", "Zanahorias", "Cenouras", "Cà rốt", "Havuç", "Carottes", "Carote", "Marchew", "Wortels"),
    "Яблука": ("Apples", "Äpfel", "Manzanas", "Maçãs", "Táo", "Elma", "Pommes", "Mele", "Jabłka", "Appels"),
    "Полуниця": ("Strawberries", "Erdbeeren", "Fresas", "Morangos", "Dâu tây", "Çilek", "Fraises", "Fragole", "Truskawki", "Aardbeien"),
    "Камамбер": ("Camembert", "Camembert", "Camembert", "Camembert", "Phô mai camembert", "Kamamber", "Camembert", "Camembert", "Camembert", "Camembert"),
    "Масло": ("Butter", "Butter", "Mantequilla", "Manteiga", "Bơ", "Tereyağı", "Beurre", "Burro", "Masło", "Boter"),
    "Мʼятний": ("Mint", "Mint", "Menta", "Menta", "Xanh bạc hà", "Nane yeşili", "Menthe", "Menta", "Miętowy", "Mint"),
    "Червоний": ("Red", "Rot", "Rojo", "Vermelho", "Đỏ", "Kırmızı", "Rouge", "Rosso", "Czerwony", "Rood"),
    "Рожевий": ("Pink", "Rosa", "Rosa", "Rosa", "Hồng", "Pembe", "Rose", "Rosa", "Różowy", "Roze"),
    "Жовтий": ("Yellow", "Gelb", "Amarillo", "Amarelo", "Vàng", "Sarı", "Jaune", "Giallo", "Żółty", "Geel"),
    "Блакитний": ("Light blue", "Hellblau", "Azul claro", "Azul-claro", "Xanh da trời", "Açık mavi", "Bleu clair", "Azzurro", "Błękitny", "Lichtblauw"),
    "Лавандовий": ("Lavender", "Lavendel", "Lavanda", "Lavanda", "Tím oải hương", "Lavanta", "Lavande", "Lavanda", "Lawendowy", "Lavendel"),
    "Білий": ("White", "Weiß", "Blanco", "Branco", "Trắng", "Beyaz", "Blanc", "Bianco", "Biały", "Wit"),

    # spoiling
    "Псується <em>на очах</em>": (
        "Going off <em>before your eyes</em>",
        "Verdirbt <em>vor deinen Augen</em>",
        "Se estropea <em>ante tus ojos</em>",
        "Estraga <em>diante dos olhos</em>",
        "Hỏng dần <em>ngay trước mắt</em>",
        "Gözünün önünde <em>bozuluyor</em>",
        "Se gâte <em>à vue d’œil</em>",
        "Va a male <em>sotto i tuoi occhi</em>",
        "Psuje się <em>na twoich oczach</em>",
        "Bederft <em>waar je bij staat</em>",
    ),
    "Продукт вʼяне й темніє разом зі справжнім, тож дати можна не читати.": (
        "The picture wilts and darkens along with the real thing, so you can skip reading dates.",
        "Das Bild welkt und dunkelt zusammen mit dem echten Lebensmittel, also musst du kein Datum lesen.",
        "El dibujo se marchita y oscurece a la vez que el producto real, así que no hace falta leer fechas.",
        "O desenho murcha e escurece junto com o alimento de verdade, então não precisa ler datas.",
        "Hình vẽ héo và sẫm lại cùng lúc với món thật, nên không cần đọc hạn sử dụng.",
        "Resim gerçeğiyle birlikte solar ve kararır, yani tarih okumana gerek kalmaz.",
        "Le dessin se fane et fonce en même temps que le vrai aliment, donc pas besoin de lire les dates.",
        "Il disegno appassisce e scurisce insieme al prodotto vero, quindi le date non serve leggerle.",
        "Obrazek więdnie i ciemnieje razem z prawdziwym produktem, więc nie trzeba czytać dat.",
        "Het plaatje verwelkt en wordt donkerder, net als het echte product, dus datums lezen hoeft niet.",
    ),
    "Свіжа полуниця": ("Fresh strawberry", "Frische Erdbeere", "Fresa fresca", "Morango fresco", "Dâu tây tươi", "Taze çilek", "Fraise fraîche", "Fragola fresca", "Świeża truskawka", "Verse aardbei"),
    "Полуниця вʼяне": ("Wilting strawberry", "Welkende Erdbeere", "Fresa marchitándose", "Morango murchando", "Dâu tây đang héo", "Solan çilek", "Fraise qui se fane", "Fragola che appassisce", "Więdnąca truskawka", "Verwelkende aardbei"),
    "Зіпсована полуниця": ("Spoiled strawberry", "Verdorbene Erdbeere", "Fresa estropeada", "Morango estragado", "Dâu tây đã hỏng", "Bozulmuş çilek", "Fraise gâtée", "Fragola andata a male", "Zepsuta truskawka", "Bedorven aardbei"),
    "Свіже": ("Fresh", "Frisch", "Fresco", "Fresco", "Tươi", "Taze", "Frais", "Fresco", "Świeże", "Vers"),
    "Скоро": ("Soon", "Bald", "Pronto", "Em breve", "Sắp hỏng", "Yakında", "Bientôt", "Presto", "Wkrótce", "Bijna"),
    "Зіпсоване": ("Gone off", "Verdorben", "Estropeado", "Estragado", "Đã hỏng", "Bozulmuş", "Gâté", "Guasto", "Zepsute", "Bedorven"),
    "Сьогодні": ("Today", "Heute", "Hoy", "Hoje", "Hôm nay", "Bugün", "Auj.", "Oggi", "Dziś", "Vandaag"),
    "3 дні": ("3 days", "3 Tage", "3 días", "3 dias", "3 ngày", "3 gün", "3 jours", "3 giorni", "3 dni", "3 dagen"),
    "5 днів": ("5 days", "5 Tage", "5 días", "5 dias", "5 ngày", "5 gün", "5 jours", "5 giorni", "5 dni", "5 dagen"),
    "Тиждень": ("A week", "7 Tage", "7 días", "7 dias", "Một tuần", "Bir hafta", "7 jours", "7 giorni", "Tydzień", "Een week"),

    # catalogue
    "малюнків для продуктів, <em>банок і каструль</em>": (
        "pictures of food, <em>jars and pots</em>",
        "Bilder für Lebensmittel, <em>Gläser und Töpfe</em>",
        "dibujos de alimentos, <em>tarros y ollas</em>",
        "desenhos de alimentos, <em>potes e panelas</em>",
        "hình vẽ thực phẩm, <em>hũ lọ và nồi</em>",
        "yiyecek, <em>kavanoz ve tencere çizimi</em>",
        "dessins d’aliments, <em>de bocaux et de casseroles</em>",
        "disegni di cibo, <em>barattoli e pentole</em>",
        "obrazków jedzenia, <em>słoików i garnków</em>",
        "plaatjes van producten, <em>potten en pannen</em>",
    ),
    "Овочі й фрукти": ("Fruit and veg", "Obst und Gemüse", "Frutas y verduras", "Frutas e legumes", "Rau củ và trái cây", "Sebze ve meyve", "Fruits et légumes", "Frutta e verdura", "Owoce i warzywa", "Groente en fruit"),
    "Молочне й мʼясо": ("Dairy and meat", "Milch und Fleisch", "Lácteos y carne", "Laticínios e carne", "Sữa và thịt", "Süt ürünleri ve et", "Laitages et viande", "Latticini e carne", "Nabiał i mięso", "Zuivel en vlees"),
    "Готова їжа": ("Ready meals", "Fertige Gerichte", "Platos preparados", "Comida pronta", "Món nấu sẵn", "Hazır yemek", "Plats préparés", "Piatti pronti", "Gotowe dania", "Kant-en-klaar"),
    "Тара": ("Containers", "Behälter", "Envases", "Recipientes", "Hộp đựng", "Kaplar", "Contenants", "Contenitori", "Pojemniki", "Bakjes"),

    # reviews
    "Що кажуть <em>про Фрешку</em>": (
        "What people say <em>about Freshka</em>",
        "Was man <em>über Freshka sagt</em>",
        "Qué dicen <em>de Freshka</em>",
        "O que dizem <em>do Freshka</em>",
        "Mọi người nói gì <em>về Freshka</em>",
        "Freshka hakkında <em>ne diyorlar</em>",
        "Ce qu’on dit <em>de Freshka</em>",
        "Cosa dicono <em>di Freshka</em>",
        "Co mówią <em>o aplikacji Freshka</em>",
        "Wat mensen zeggen <em>over Freshka</em>",
    ),
    "Відгуки збирає Trustpilot, ми їх не редагуємо і не відбираємо.": (
        "Trustpilot collects the reviews. We do not edit or pick them.",
        "Die Bewertungen sammelt Trustpilot. Wir bearbeiten sie nicht und wählen sie nicht aus.",
        "Las reseñas las recoge Trustpilot. No las editamos ni las seleccionamos.",
        "As avaliações são coletadas pelo Trustpilot. Não editamos nem selecionamos.",
        "Trustpilot thu thập đánh giá. Chúng tôi không chỉnh sửa hay chọn lọc.",
        "Yorumları Trustpilot toplar. Onları düzenlemiyor, seçmiyoruz.",
        "Les avis sont recueillis par Trustpilot. Nous ne les modifions pas et ne les trions pas.",
        "Le recensioni le raccoglie Trustpilot. Non le modifichiamo e non le scegliamo.",
        "Opinie zbiera serwis Trustpilot. Nie edytujemy ich i nie wybieramy.",
        "Trustpilot verzamelt de reviews. We bewerken of selecteren ze niet.",
    ),
    "Відгуків ще немає. <em>Напиши перший</em>": (
        "No reviews yet. <em>Write the first one</em>",
        "Noch keine Bewertungen. <em>Schreib die erste</em>",
        "Aún no hay reseñas. <em>Escribe la primera</em>",
        "Ainda não há avaliações. <em>Escreva a primeira</em>",
        "Chưa có đánh giá nào. <em>Hãy viết đánh giá đầu tiên</em>",
        "Henüz yorum yok. <em>İlkini sen yaz</em>",
        "Pas encore d’avis. <em>Écris le premier</em>",
        "Ancora nessuna recensione. <em>Scrivi la prima</em>",
        "Nie ma jeszcze opinii. <em>Napisz pierwszą</em>",
        "Nog geen reviews. <em>Schrijf de eerste</em>",
    ),
    "Залишити відгук на Trustpilot": (
        "Leave a review on Trustpilot", "Auf Trustpilot bewerten", "Dejar una reseña en Trustpilot",
        "Avaliar no Trustpilot", "Viết đánh giá trên Trustpilot", "Trustpilot’ta yorum yaz",
        "Laisser un avis sur Trustpilot",
        "Lascia una recensione su Trustpilot",
        "Oceń nas w serwisie Trustpilot",
        "Schrijf een review op Trustpilot",
    ),

    # final and footer
    "Почни з <em>одного продукту</em>": (
        "Start with <em>one item</em>",
        "Fang mit <em>einem Lebensmittel an</em>",
        "Empieza con <em>un solo producto</em>",
        "Comece com <em>um item só</em>",
        "Bắt đầu từ <em>một món</em>",
        "Tek bir <em>ürünle başla</em>",
        "Commence par <em>un seul aliment</em>",
        "Inizia da <em>un solo prodotto</em>",
        "Zacznij od <em>jednego produktu</em>",
        "Begin met <em>één product</em>",
    ),
    "Холодильник у телефоні, намальований від руки.": (
        "A fridge on your phone, drawn by hand.",
        "Ein Kühlschrank im Handy, von Hand gezeichnet.",
        "Una nevera en tu móvil, dibujada a mano.",
        "Uma geladeira no celular, desenhada à mão.",
        "Tủ lạnh trong điện thoại, được vẽ tay.",
        "Telefonunda, elle çizilmiş bir buzdolabı.",
        "Un frigo dans ton téléphone, dessiné à la main.",
        "Un frigo sul telefono, disegnato a mano.",
        "Lodówka w telefonie, narysowana ręcznie.",
        "Een koelkast op je telefoon, met de hand getekend.",
    ),
    "Додаток": ("App", "App", "App", "App", "Ứng dụng", "Uygulama", "Appli", "App", "Aplikacja", "App"),
    "Допомога": ("Help", "Hilfe", "Ayuda", "Ajuda", "Trợ giúp", "Yardım", "Aide", "Aiuto", "Pomoc", "Hulp"),
    "Документи": ("Legal", "Rechtliches", "Legal", "Documentos", "Pháp lý", "Yasal", "Juridique", "Note legali", "Dokumenty", "Juridisch"),
    "Конфіденційність": ("Privacy", "Datenschutz", "Privacidad", "Privacidade", "Quyền riêng tư", "Gizlilik", "Confidentialité", "Privacy", "Prywatność", "Privacy"),
    "Умови": ("Terms", "Bedingungen", "Términos", "Termos", "Điều khoản", "Koşullar", "Conditions", "Condizioni", "Regulamin", "Voorwaarden"),
    "Зроблено в Глупоні": ("Made by Gluponya", "Gemacht von Gluponya", "Hecho por Gluponya", "Feito pela Gluponya", "Do Gluponya thực hiện", "Gluponya yapımı", "Créé par Gluponya", "Fatto da Gluponya", "Stworzone przez Gluponya", "Gemaakt door Gluponya"),
}


# sv, nb, da, fi live in extra/<lang>.json ({"T": {uk phrase: text}, "S": {...}}); a missing phrase stops the build
EXTRA = ("sv", "nb", "da", "fi")


def extend(table, part):
    import json
    from pathlib import Path
    files = {lang: json.loads((Path(__file__).resolve().parent / "extra" / f"{lang}.json").read_text(encoding="utf-8")) for lang in EXTRA}
    for uk, row in table.items():
        if len(row) == 10 and len(set(row)) == 1 and row[0] in ("Freshka", "Gluponya"):
            table[uk] = row + (row[0],) * 4
            continue
        missing = [lang for lang in EXTRA if uk not in files[lang][part]]
        if missing:
            raise SystemExit(f"{part}: no {missing} text for {uk!r}")
        table[uk] = row + tuple(files[lang][part][uk] for lang in EXTRA)


extend(T, "T")
