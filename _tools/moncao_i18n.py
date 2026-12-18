# Gera as versões EN, ES e FR da página de Monção a partir da versão PT já construída.
# Uso: python3 _tools/moncao_i18n.py   (depois de regenerar cordiallevel/moncao/index.html)
import os, re, json, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'cordiallevel/moncao/index.html')
BASE = 'https://usinavideos.pt/cordiallevel/moncao/'
LANGS = {'en': 'en', 'es': 'es', 'fr': 'fr'}
HTML_LANG = {'en': 'en', 'es': 'es', 'fr': 'fr'}

# PT -> (EN, ES, FR)
T = {
"Dois terrenos junto ao Rio Minho, em Monção · Cordial Level": ("Two plots by the River Minho in Monção, Portugal · Cordial Level", "Dos terrenos junto al río Miño, en Monção (Portugal) · Cordial Level", "Deux terrains au bord du Minho, à Monção (Portugal) · Cordial Level"),
"Terreno 3600 m²": ("Plot 3,600 m²", "Terreno 3600 m²", "Terrain 3 600 m²"),
"Terreno 1350 m²": ("Plot 1,350 m²", "Terreno 1350 m²", "Terrain 1 350 m²"),
"Projetos": ("Ideas", "Proyectos", "Projets"),
"Vídeo": ("Video", "Vídeo", "Vidéo"),
"Fotografias": ("Photos", "Fotos", "Photos"),
"Localização": ("Location", "Ubicación", "Localisation"),
"Contacto": ("Contact", "Contacto", "Contact"),
"São Bento (Bela) · Monção · Alto Minho": ("São Bento (Bela) · Monção · Northern Portugal", "São Bento (Bela) · Monção · Alto Miño, Portugal", "São Bento (Bela) · Monção · Haut-Minho, Portugal"),
"Dois terrenos junto ao Rio Minho": ("Two plots by the River Minho", "Dos terrenos junto al río Miño", "Deux terrains au bord du Minho"),
"3600 m² e 1350 m² de terreno de cultura e vinha, na terra do Alvarinho, a minutos do rio, das Termas e do centro histórico.": (
 "3,600 m² and 1,350 m² of farmland and vineyard in Alvarinho wine country, minutes from the river, the spa and the historic centre.",
 "3600 m² y 1350 m² de tierra de cultivo y viña, en la tierra del Alvarinho, a minutos del río, del balneario y del casco histórico.",
 "3 600 m² et 1 350 m² de terres agricoles et de vigne, au pays de l'Alvarinho, à quelques minutes du fleuve, des thermes et du centre historique."),
"“Onde o coração do Alvarinho encontra a serenidade do Rio Minho.”": ("“Where the heart of Alvarinho meets the calm of the River Minho.”", "“Donde el corazón del Alvarinho se encuentra con la serenidad del río Miño.”", "« Là où le cœur de l'Alvarinho rencontre la sérénité du Minho. »"),
"Dois terrenos rústicos de cultura e vinha na freguesia de São Bento (Bela), em Monção, na Região Demarcada do Vinho Alvarinho. Solo fértil para vinha, sossego total e o Rio Minho, as Termas e o centro histórico a poucos minutos. Para um projeto de vida, uma exploração agrícola ou um investimento a estudar.": (
 "Two rural plots of farmland and vineyard in the parish of São Bento (Bela), Monção, inside the Alvarinho wine region. Fertile soil for vines, total peace and quiet, and the River Minho, the spa and the historic centre a few minutes away. For a life project, a small farm or an investment worth studying.",
 "Dos terrenos rústicos de cultivo y viña en la parroquia de São Bento (Bela), en Monção, dentro de la Región Demarcada del vino Alvarinho. Suelo fértil para viña, tranquilidad total y el río Miño, el balneario y el casco histórico a pocos minutos. Para un proyecto de vida, una explotación agrícola o una inversión a estudiar. Monção está justo enfrente de Salvaterra de Miño, en Galicia.",
 "Deux terrains ruraux de culture et de vigne dans la paroisse de São Bento (Bela), à Monção, au cœur de la région délimitée du vin Alvarinho. Sol fertile pour la vigne, calme absolu, et le Minho, les thermes et le centre historique à quelques minutes. Pour un projet de vie, une petite exploitation agricole ou un investissement à étudier."),
"Ver ao vivo": ("See it in person", "Verlo en persona", "Le voir sur place"),
"Marcar visita": ("Book a visit", "Reservar visita", "Réserver une visite"),
"Com o consultor do vídeo": ("With the agent from the video", "Con el asesor del vídeo", "Avec le conseiller de la vidéo"),
"Visita com o Francisco": ("Visit with Francisco", "Visita con Francisco", "Visite avec Francisco"),
"Áreas, planta e documentos": ("Areas, plan and documents", "Superficies, plano y documentos", "Surfaces, plan et documents"),
"Receber a ficha completa": ("Get the full details", "Recibir la ficha completa", "Recevoir la fiche complète"),
"Prestação estimada": ("Estimated payment", "Cuota estimada", "Mensualité estimée"),
"Simular o crédito": ("Simulate a loan", "Simular la financiación", "Simuler un crédit"),
"Terreno 1 · Panasqueira, junto ao Recanto de São Bento": ("Plot 1 · Panasqueira, next to Recanto de São Bento", "Terreno 1 · Panasqueira, junto al Recanto de São Bento", "Terrain 1 · Panasqueira, à côté du Recanto de São Bento"),
"Terreno com 3600 m²": ("3,600 m² plot", "Terreno de 3600 m²", "Terrain de 3 600 m²"),
"Situado imediatamente ao lado do Recanto de São Bento, o terreno tem duas frentes, confrontando com caminhos a Norte e a Sul, o que garante boa acessibilidade e versatilidade para qualquer projeto.": (
 "Right next to Recanto de São Bento, the plot has two frontages, with lanes on the north and south sides, giving easy access and flexibility for any project.",
 "Situado justo al lado del Recanto de São Bento, el terreno tiene dos frentes, con caminos al norte y al sur, lo que garantiza buen acceso y versatilidad para cualquier proyecto.",
 "Situé juste à côté du Recanto de São Bento, le terrain a deux façades, bordées de chemins au nord et au sud, ce qui assure un bon accès et une grande souplesse pour tout projet."),
"Terreno rústico de cultura e vinha, com solo fértil e árvores de fruto. O Rio Minho fica a cerca de 2 minutos, as Termas de Monção a 2 km e o centro histórico a cerca de 5 minutos.": (
 "Rural farmland and vineyard with fertile soil and fruit trees. The River Minho is about 2 minutes away, the Monção spa 2 km and the historic centre about 5 minutes.",
 "Terreno rústico de cultivo y viña, con suelo fértil y árboles frutales. El río Miño está a unos 2 minutos, el balneario de Monção a 2 km y el casco histórico a unos 5 minutos.",
 "Terrain rural de culture et de vigne, au sol fertile, avec arbres fruitiers. Le Minho est à environ 2 minutes, les thermes de Monção à 2 km et le centre historique à environ 5 minutes."),
"Área do terreno": ("Plot area", "Superficie", "Surface"),
"Preço por m²": ("Price per m²", "Precio por m²", "Prix au m²"),
"2 · Norte e Sul": ("2 · North and South", "2 · Norte y Sur", "2 · Nord et Sud"),
"Frentes": ("Frontages", "Frentes", "Façades"),
"Rústico": ("Rural", "Rústico", "Rural"),
"Classificação": ("Land class", "Clasificación", "Classement"),
"Vinha · Região do Alvarinho": ("Vineyard · Alvarinho region", "Viña · Región del Alvarinho", "Vigne · Région de l'Alvarinho"),
"Árvores de fruto": ("Fruit trees", "Árboles frutales", "Arbres fruitiers"),
"Acesso por estrada": ("Road access", "Acceso por carretera", "Accès par la route"),
"Duas frentes": ("Two frontages", "Dos frentes", "Deux façades"),
"Rio Minho a ~2 min": ("River Minho ~2 min", "Río Miño a ~2 min", "Minho à ~2 min"),
"Termas a 2 km": ("Spa 2 km", "Balneario a 2 km", "Thermes à 2 km"),
"Localização no Google Maps ↗": ("Location on Google Maps ↗", "Ubicación en Google Maps ↗", "Localisation sur Google Maps ↗"),
"Ficha CENTURY 21 (ref. C0393-01441) ↗": ("CENTURY 21 listing (ref. C0393-01441) ↗", "Ficha CENTURY 21 (ref. C0393-01441) ↗", "Annonce CENTURY 21 (réf. C0393-01441) ↗"),
"Terreno 2 · Codeçais": ("Plot 2 · Codeçais", "Terreno 2 · Codeçais", "Terrain 2 · Codeçais"),
"Terreno com 1350 m²": ("1,350 m² plot", "Terreno de 1350 m²", "Terrain de 1 350 m²"),
"No lugar de Codeçais, também em São Bento (Bela), um terreno rústico de cultura e vinha com 1350 m², boa exposição solar e vista sobre a vila.": (
 "In the hamlet of Codeçais, also in São Bento (Bela): 1,350 m² of rural farmland and vineyard with good sun exposure and a view over the town.",
 "En el lugar de Codeçais, también en São Bento (Bela), un terreno rústico de cultivo y viña de 1350 m², con buena orientación al sol y vistas a la villa.",
 "Au lieu-dit Codeçais, également à São Bento (Bela), un terrain rural de culture et de vigne de 1 350 m², bien exposé au soleil, avec vue sur la ville."),
"O Rio Minho fica a cerca de 5 minutos, as Termas de Monção a cerca de 8 minutos e o centro histórico a cerca de 5 minutos.": (
 "The River Minho is about 5 minutes away, the Monção spa about 8 minutes and the historic centre about 5 minutes.",
 "El río Miño está a unos 5 minutos, el balneario de Monção a unos 8 minutos y el casco histórico a unos 5 minutos.",
 "Le Minho est à environ 5 minutes, les thermes de Monção à environ 8 minutes et le centre historique à environ 5 minutes."),
"Boa exposição solar": ("Good sun exposure", "Buena orientación al sol", "Bien ensoleillé"),
"Exposição": ("Exposure", "Orientación", "Exposition"),
"Vista sobre a vila": ("View over the town", "Vistas a la villa", "Vue sur la ville"),
"Perto da igreja": ("Near the church", "Cerca de la iglesia", "Près de l'église"),
"Rio Minho a ~5 min": ("River Minho ~5 min", "Río Miño a ~5 min", "Minho à ~5 min"),
"Ficha CENTURY 21 (ref. C0393-01442) ↗": ("CENTURY 21 listing (ref. C0393-01442) ↗", "Ficha CENTURY 21 (ref. C0393-01442) ↗", "Annonce CENTURY 21 (réf. C0393-01442) ↗"),
"O potencial": ("The potential", "El potencial", "Le potentiel"),
"Vinha, turismo ou um refúgio seu": ("Vines, tourism or a place of your own", "Viña, turismo o un refugio propio", "Vigne, tourisme ou un refuge à vous"),
"A região é conhecida pelo Alvarinho, pelas Termas e pelo turismo de natureza. Estes terrenos servem para vinha e cultura e podem ser o ponto de partida para um projeto turístico ou de habitação.": (
 "The area is known for Alvarinho wine, its spa and nature tourism. These plots suit vines and farming and can be the starting point for a tourism or housing project.",
 "La zona es conocida por el Alvarinho, el balneario y el turismo de naturaleza. Estos terrenos sirven para viña y cultivo y pueden ser el punto de partida de un proyecto turístico o de vivienda.",
 "La région est connue pour l'Alvarinho, ses thermes et le tourisme de nature. Ces terrains conviennent à la vigne et à la culture et peuvent être le point de départ d'un projet touristique ou d'habitation."),
"Importante: são terrenos classificados como rústicos. A possibilidade de construir — casa, alojamento local, glamping ou outro equipamento — depende do Plano Diretor Municipal de Monção e de licenciamento pela Câmara Municipal, não estando garantida. Antes de comprar com esse objetivo, recomendamos um pedido de informação prévia à Câmara.": (
 "Important: these plots are classified as rural land. Building — a house, holiday rental, glamping or anything else — depends on Monção's municipal master plan (PDM) and on a permit from the Town Council, and is not guaranteed. If you are buying with that goal, we recommend asking the Council for a preliminary opinion (pedido de informação prévia) first.",
 "Importante: son terrenos clasificados como rústicos. La posibilidad de construir — casa, alojamiento turístico, glamping u otra instalación — depende del Plan Director Municipal de Monção y de la licencia del Ayuntamiento, y no está garantizada. Si compra con ese objetivo, recomendamos pedir antes al Ayuntamiento un informe previo (pedido de informação prévia).",
 "Important : ces terrains sont classés comme ruraux. La possibilité de construire — maison, location saisonnière, glamping ou autre — dépend du plan d'urbanisme (PDM) de Monção et d'un permis de la mairie, et n'est pas garantie. Si vous achetez dans ce but, nous vous conseillons de demander d'abord un certificat d'urbanisme préalable (pedido de informação prévia) à la mairie."),
"Projetos possíveis": ("Possible projects", "Proyectos posibles", "Projets possibles"),
"O Terreno 1 hoje, e três ideias para o seu futuro": ("Plot 1 today, and three ideas for its future", "El Terreno 1 hoy, y tres ideas para su futuro", "Le terrain 1 aujourd'hui, et trois idées pour son avenir"),
"Primeiro, o terreno de 3600 m² como está hoje. Depois, três simulações: uma adega boutique para enoturismo, uma moradia térrea com piscina no meio da vinha e um pequeno núcleo de glamping em madeira.": (
 "First, the 3,600 m² plot as it is today. Then three simulations: a boutique winery for wine tourism, a single-storey house with a pool among the vines, and a small cluster of wooden glamping cabins.",
 "Primero, el terreno de 3600 m² tal como está hoy. Después, tres simulaciones: una bodega boutique para enoturismo, una casa de una planta con piscina en medio de la viña y un pequeño núcleo de glamping en madera.",
 "D'abord, le terrain de 3 600 m² tel qu'il est aujourd'hui. Puis trois simulations : un chai-boutique pour l'œnotourisme, une maison de plain-pied avec piscine au milieu des vignes et un petit ensemble de glamping en bois."),
"Imagens ilustrativas, geradas digitalmente. Não são projetos aprovados: qualquer construção depende do PDM de Monção e de licenciamento pela Câmara Municipal.": (
 "Illustrative, digitally generated images. They are not approved projects: any building depends on Monção's master plan and a Town Council permit.",
 "Imágenes ilustrativas, generadas digitalmente. No son proyectos aprobados: cualquier construcción depende del PDM de Monção y de la licencia del Ayuntamiento.",
 "Images d'illustration, générées numériquement. Ce ne sont pas des projets approuvés : toute construction dépend du PDM de Monção et d'un permis de la mairie."),
"Simulação em IA": ("AI simulation", "Simulación con IA", "Simulation IA"),
"Simulação": ("Simulation", "Simulación", "Simulation"),
"Projetos possíveis · Terreno 2": ("Possible projects · Plot 2", "Proyectos posibles · Terreno 2", "Projets possibles · Terrain 2"),
"Uma casa em granito ou cabanas nos socalcos": ("A granite house or cabins on the terraces", "Una casa de granito o cabañas en los bancales", "Une maison en granit ou des cabanes sur les terrasses"),
"O terreno de 1350 m² hoje e três simulações: uma casa de campo minhota em granito com alpendre virado para a vista, uma pequena casa no socalco mais alto ou duas cabanas de madeira para turismo rural.": (
 "The 1,350 m² plot today and three simulations: a traditional Minho granite country house with a porch facing the view, a small house on the top terrace, or two wooden cabins for rural tourism.",
 "El terreno de 1350 m² hoy y tres simulaciones: una casa de campo minhota de granito con porche orientado a las vistas, una pequeña casa en el bancal más alto o dos cabañas de madera para turismo rural.",
 "Le terrain de 1 350 m² aujourd'hui et trois simulations : une maison de campagne traditionnelle du Minho en granit avec véranda face à la vue, une petite maison sur la terrasse la plus haute, ou deux cabanes en bois pour le tourisme rural."),
"O vídeo": ("The video", "El vídeo", "La vidéo"),
"Monção: dois terrenos entre o Minho e a Galiza": ("Monção: two plots between the Minho and Galicia", "Monção: dos terrenos entre el Miño y Galicia", "Monção : deux terrains entre le Minho et la Galice"),
"Em vídeo curto": ("Short videos", "En vídeo corto", "En vidéo courte"),
"Os terrenos em 30 segundos": ("The plots in 30 seconds", "Los terrenos en 30 segundos", "Les terrains en 30 secondes"),
"Os dois terrenos assinalados a azul, vistos de drone, e cinco ideias para o seu futuro. As imagens de projeto são simulações criadas com IA: construir depende do PDM de Monção e de licenciamento municipal.": (
 "Both plots outlined in blue, seen by drone, and five ideas for their future. The project images are AI simulations: building depends on Monção's master plan and a municipal permit.",
 "Los dos terrenos marcados en azul, vistos con dron, y cinco ideas para su futuro. Las imágenes de proyecto son simulaciones creadas con IA: construir depende del PDM de Monção y de la licencia municipal.",
 "Les deux terrains entourés en bleu, vus du drone, et cinq idées pour leur avenir. Les images de projet sont des simulations créées par IA : construire dépend du PDM de Monção et d'un permis municipal."),
"Terreno de 3600 m² · 75 000 €": ("3,600 m² plot · €75,000", "Terreno de 3600 m² · 75 000 €", "Terrain de 3 600 m² · 75 000 €"),
"Terreno de 1350 m² · 35 000 €": ("1,350 m² plot · €35,000", "Terreno de 1350 m² · 35 000 €", "Terrain de 1 350 m² · 35 000 €"),
"5 ideias · simulações em IA": ("5 ideas · AI simulations", "5 ideas · simulaciones con IA", "5 idées · simulations IA"),
"Os terrenos, o rio e a vila": ("The plots, the river and the town", "Los terrenos, el río y la villa", "Les terrains, le fleuve et la ville"),
"Toque numa fotografia para ampliar. Os limites desenhados nas fotografias são aproximados e servem apenas de orientação.": (
 "Tap a photo to enlarge it. The boundaries drawn on the photos are approximate and for guidance only.",
 "Toque una foto para ampliarla. Los límites dibujados en las fotos son aproximados y solo sirven de orientación.",
 "Touchez une photo pour l'agrandir. Les limites tracées sur les photos sont approximatives et données à titre indicatif."),
"São Bento (Bela), Monção": ("São Bento (Bela), Monção", "São Bento (Bela), Monção", "São Bento (Bela), Monção"),
"Os dois terrenos ficam na freguesia de São Bento (Bela), a poucos minutos do Rio Minho, das Termas de Monção e do centro histórico, com as suas muralhas, gastronomia, comércio e serviços. O mapa mostra o Terreno 1; a localização de cada terreno está na respetiva secção.": (
 "Both plots are in the parish of São Bento (Bela), a few minutes from the River Minho, the Monção spa and the historic centre with its walls, food, shops and services. Monção sits on the border with Galicia (Spain), about 1 hour from Porto airport and 45 minutes from Vigo. The map shows Plot 1; each plot's location is in its own section.",
 "Los dos terrenos están en la parroquia de São Bento (Bela), a pocos minutos del río Miño, del balneario de Monção y del casco histórico, con sus murallas, gastronomía, comercio y servicios. Monção está en la frontera con Galicia, a unos 45 minutos de Vigo. El mapa muestra el Terreno 1; la ubicación de cada terreno está en su sección.",
 "Les deux terrains se trouvent dans la paroisse de São Bento (Bela), à quelques minutes du Minho, des thermes de Monção et du centre historique, avec ses remparts, sa gastronomie, ses commerces et ses services. Monção est à la frontière avec la Galice (Espagne), à environ 1 heure de l'aéroport de Porto. La carte montre le terrain 1 ; la localisation de chaque terrain figure dans sa section."),
"Abrir no Google Maps · obter direções ↗": ("Open in Google Maps · get directions ↗", "Abrir en Google Maps · cómo llegar ↗", "Ouvrir dans Google Maps · itinéraire ↗"),
"Crédito habitação": ("Financing", "Financiación", "Financement"),
"Ajudamos também no crédito.": ("We can also help with financing.", "También le ayudamos con la financiación.", "Nous vous aidons aussi pour le crédit."),
"A CENTURY 21 Arquitectos apoia na intermediação de crédito habitação: compara propostas de vários bancos, procura as melhores condições e oportunidades para o seu perfil e acompanha todo o processo até à escritura.": (
 "CENTURY 21 Arquitectos offers mortgage brokerage in Portugal: it compares offers from several banks, looks for the best terms for your profile and follows the whole process through to the deed.",
 "CENTURY 21 Arquitectos ofrece intermediación de crédito en Portugal: compara propuestas de varios bancos, busca las mejores condiciones para su perfil y acompaña todo el proceso hasta la escritura.",
 "CENTURY 21 Arquitectos propose l'intermédiation de crédit au Portugal : comparaison des offres de plusieurs banques, recherche des meilleures conditions pour votre profil et suivi jusqu'à l'acte notarié."),
"Fale diretamente connosco e saiba todos os detalhes e dicas.": ("Talk to us directly for all the details and tips.", "Hable directamente con nosotros y conozca todos los detalles.", "Parlez-nous directement pour tous les détails et conseils."),
"Falar sobre crédito · Casemiro": ("Ask about financing · Casemiro", "Hablar de financiación · Casemiro", "Parler du crédit · Casemiro"),
"Falar sobre crédito · Francisco": ("Ask about financing · Francisco", "Hablar de financiación · Francisco", "Parler du crédit · Francisco"),
"Simulador CENTURY 21 ↗": ("CENTURY 21 calculator ↗", "Simulador CENTURY 21 ↗", "Simulateur CENTURY 21 ↗"),
"Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Sujeito a aprovação das instituições de crédito.": ("Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Subject to approval by the lenders.", "Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Sujeto a la aprobación de las entidades de crédito.", "Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Sous réserve d'acceptation par les établissements de crédit."),
"Tem um imóvel para vender ou arrendar?": ("Have a property to sell or let in Portugal?", "¿Tiene un inmueble para vender o alquilar en Portugal?", "Vous avez un bien à vendre ou à louer au Portugal ?"),
"Avaliação gratuita e uma apresentação como esta.": ("A free valuation and a presentation like this one.", "Valoración gratuita y una presentación como esta.", "Une estimation gratuite et une présentation comme celle-ci."),
"Este Terrenos em Monção foi apresentado com fotografia profissional, vídeo com o consultor e visita virtual 3D. Fazemos o mesmo pelo seu imóvel, do preço certo à escritura.": (
 "These plots were presented with professional photography, drone video and short videos. We do the same for your property, from the right price to the deed.",
 "Estos terrenos se presentan con fotografía profesional, vídeo con dron y vídeos cortos. Hacemos lo mismo por su inmueble, del precio justo a la escritura.",
 "Ces terrains sont présentés avec photographie professionnelle, vidéo par drone et vidéos courtes. Nous faisons de même pour votre bien, du juste prix jusqu'à l'acte."),
"1. Avaliação gratuita": ("1. Free valuation", "1. Valoración gratuita", "1. Estimation gratuite"),
"Estudo de mercado da sua zona e preço de venda ou de renda ajustado à realidade, sem custos.": ("A market study of your area and a realistic sale or rental price, at no cost.", "Estudio de mercado de su zona y precio de venta o alquiler ajustado a la realidad, sin coste.", "Étude de marché de votre secteur et prix de vente ou de loyer réaliste, sans frais."),
"2. Apresentação premium": ("2. Premium presentation", "2. Presentación premium", "2. Présentation premium"),
"Fotografia, vídeo-reportagem e visita 3D, divulgados no site, nas redes sociais e nos portais.": ("Photography, video and 3D tour, promoted on the website, social media and property portals.", "Fotografía, vídeo reportaje y visita 3D, difundidos en la web, las redes sociales y los portales.", "Photos, reportage vidéo et visite 3D, diffusés sur le site, les réseaux sociaux et les portails."),
"3. Acompanhamento total": ("3. Full support", "3. Acompañamiento total", "3. Accompagnement complet"),
"Visitas, negociação, crédito do comprador e documentação até à escritura.": ("Viewings, negotiation, buyer financing and paperwork through to the deed.", "Visitas, negociación, financiación del comprador y documentación hasta la escritura.", "Visites, négociation, crédit de l'acheteur et documents jusqu'à l'acte."),
"Avaliação gratuita · Casemiro": ("Free valuation · Casemiro", "Valoración gratuita · Casemiro", "Estimation gratuite · Casemiro"),
"Avaliação gratuita · Francisco": ("Free valuation · Francisco", "Valoración gratuita · Francisco", "Estimation gratuite · Francisco"),
"Quero vender ou arrendar": ("I want to sell or let", "Quiero vender o alquilar", "Je veux vendre ou louer"),
"Marque a sua visita": ("Book your visit", "Reserve su visita", "Réservez votre visite"),
"Fale diretamente com um dos consultores da Cordial Level.": ("Talk directly to one of the Cordial Level agents (English, Portuguese and Spanish).", "Hable directamente con uno de los asesores de Cordial Level (atendemos en español).", "Parlez directement avec l'un des conseillers de Cordial Level."),
"Consultor · Cordial Level | CENTURY 21 Arquitectos · AMI 11414": ("Agent · Cordial Level | CENTURY 21 Arquitectos · AMI 11414", "Asesor · Cordial Level | CENTURY 21 Arquitectos · AMI 11414", "Conseiller · Cordial Level | CENTURY 21 Arquitectos · AMI 11414"),
"Fale comigo!": ("Talk to me!", "¡Hable conmigo!", "Parlez-moi !"),
"Ligar · +351 935 101 667": ("Call · +351 935 101 667", "Llamar · +351 935 101 667", "Appeler · +351 935 101 667"),
"Ligar · +351 912 706 395": ("Call · +351 912 706 395", "Llamar · +351 912 706 395", "Appeler · +351 912 706 395"),
"Chamada para a rede móvel nacional": ("Call to a Portuguese mobile number", "Llamada a un móvil de Portugal", "Appel vers un mobile portugais"),
"Site CENTURY 21": ("CENTURY 21 website", "Web CENTURY 21", "Site CENTURY 21"),
"E-mail:": ("Email:", "Correo:", "E-mail :"),
"Todos os imóveis da Cordial Level": ("All Cordial Level properties", "Todos los inmuebles de Cordial Level", "Tous les biens de Cordial Level"),
"Ver a carteira completa →": ("See the full portfolio →", "Ver la cartera completa →", "Voir tout le portefeuille →"),
"A sua exigência, a nossa assinatura.": ("Your standards, our signature.", "Su exigencia, nuestra firma.", "Votre exigence, notre signature."),
"Siga a Cordial Level": ("Follow Cordial Level", "Siga a Cordial Level", "Suivez Cordial Level"),
"Os novos imóveis chegam primeiro às redes.": ("New properties reach our social media first.", "Los nuevos inmuebles llegan primero a las redes.", "Les nouveaux biens arrivent d'abord sur nos réseaux."),
"Vídeo-reportagens, Shorts e o podcast Panorama Imobiliário PT. Subscreva e ative as notificações.": ("Property videos, Shorts and the Panorama Imobiliário PT podcast (in Portuguese). Subscribe and turn on notifications.", "Vídeo reportajes, Shorts y el pódcast Panorama Imobiliário PT (en portugués). Suscríbase y active las notificaciones.", "Reportages vidéo, Shorts et le podcast Panorama Imobiliário PT (en portugais). Abonnez-vous et activez les notifications."),
"Subscrever →": ("Subscribe →", "Suscribirse →", "S'abonner →"),
"Seguir →": ("Follow →", "Seguir →", "Suivre →"),
"Informação sujeita a confirmação; áreas e características segundo as fichas CENTURY 21. Terrenos rústicos: a edificabilidade depende do PDM de Monção e de licenciamento municipal. Cada agência CENTURY 21 é jurídica e financeiramente independente.": (
 "Information subject to confirmation; areas and features as per the CENTURY 21 listings. Rural land: the right to build depends on Monção's master plan and a municipal permit. Each CENTURY 21 office is legally and financially independent. The Portuguese version prevails.",
 "Información sujeta a confirmación; superficies y características según las fichas CENTURY 21. Terrenos rústicos: la edificabilidad depende del PDM de Monção y de la licencia municipal. Cada agencia CENTURY 21 es jurídica y financieramente independiente. Prevalece la versión en portugués.",
 "Informations sous réserve de confirmation ; surfaces et caractéristiques selon les fiches CENTURY 21. Terrains ruraux : la constructibilité dépend du PDM de Monção et d'un permis municipal. Chaque agence CENTURY 21 est juridiquement et financièrement indépendante. La version portugaise fait foi."),
"Produção audiovisual": ("Video production", "Producción audiovisual", "Production audiovisuelle"),
"Política de cookies": ("Cookie policy", "Política de cookies", "Politique de cookies"),
"Preferências de cookies": ("Cookie preferences", "Preferencias de cookies", "Préférences de cookies"),
"Fale diretamente connosco": ("Talk to us directly", "Hable directamente con nosotros", "Parlez-nous directement"),
"Ligar": ("Call", "Llamar", "Appeler"),
"Dois terrenos de cultura e vinha em São Bento (Bela), Monção, na Região Demarcada do Alvarinho, perto do Rio Minho e das Termas: 3600 m² por 75 000 € e 1350 m² por 35 000 €.": (
 "Two plots of farmland and vineyard for sale in São Bento (Bela), Monção, Portugal, in the Alvarinho wine region near the River Minho and the spa: 3,600 m² for €75,000 and 1,350 m² for €35,000.",
 "Dos terrenos de cultivo y viña en venta en São Bento (Bela), Monção (Portugal), en la Región del Alvarinho, junto al río Miño y frente a Galicia: 3600 m² por 75 000 € y 1350 m² por 35 000 €.",
 "Deux terrains agricoles et viticoles à vendre à São Bento (Bela), Monção (Portugal), dans la région de l'Alvarinho, près du Minho et des thermes : 3 600 m² pour 75 000 € et 1 350 m² pour 35 000 €."),
"O Rio Minho e as muralhas de Monção, vistos de drone": ("The River Minho and the walls of Monção, seen by drone", "El río Miño y las murallas de Monção, vistos con dron", "Le Minho et les remparts de Monção, vus du drone"),
"As muralhas e o centro de Monção": ("The walls and centre of Monção", "Las murallas y el centro de Monção", "Les remparts et le centre de Monção"),
"O Rio Minho em Monção": ("The River Minho at Monção", "El río Miño en Monção", "Le Minho à Monção"),
"Igreja de São Bento": ("São Bento church", "Iglesia de São Bento", "Église de São Bento"),
"Terreno 1: limites aproximados dos 3600 m²": ("Plot 1: approximate boundaries of the 3,600 m²", "Terreno 1: límites aproximados de los 3600 m²", "Terrain 1 : limites approximatives des 3 600 m²"),
"Terreno 1 visto de drone": ("Plot 1 seen by drone", "Terreno 1 visto con dron", "Terrain 1 vu du drone"),
"Terreno 1: árvores": ("Plot 1: trees", "Terreno 1: árboles", "Terrain 1 : arbres"),
"Terreno 1": ("Plot 1", "Terreno 1", "Terrain 1"),
"Acesso pelo Recanto de São Bento": ("Access via Recanto de São Bento", "Acceso por el Recanto de São Bento", "Accès par le Recanto de São Bento"),
"Terreno 2: limites aproximados dos 1350 m²": ("Plot 2: approximate boundaries of the 1,350 m²", "Terreno 2: límites aproximados de los 1350 m²", "Terrain 2 : limites approximatives des 1 350 m²"),
"Terreno 2 visto de drone": ("Plot 2 seen by drone", "Terreno 2 visto con dron", "Terrain 2 vu du drone"),
"Terreno 2 e a paisagem": ("Plot 2 and the landscape", "Terreno 2 y el paisaje", "Terrain 2 et le paysage"),
"Terreno 2: acesso": ("Plot 2: access", "Terreno 2: acceso", "Terrain 2 : accès"),
"Terreno 2: entrada": ("Plot 2: entrance", "Terreno 2: entrada", "Terrain 2 : entrée"),
"O Rio Minho e as muralhas": ("The River Minho and the walls", "El río Miño y las murallas", "Le Minho et les remparts"),
"Terrenos em Monção": ("Plots in Monção", "Terrenos en Monção", "Terrains à Monção"),
"Simulação em IA: adega boutique de enoturismo (Terreno 1)": ("AI simulation: boutique winery for wine tourism (Plot 1)", "Simulación con IA: bodega boutique de enoturismo (Terreno 1)", "Simulation IA : chai-boutique d'œnotourisme (terrain 1)"),
"Simulação: moradia com piscina no meio da vinha (Terreno 1)": ("Simulation: house with a pool among the vines (Plot 1)", "Simulación: casa con piscina en medio de la viña (Terreno 1)", "Simulation : maison avec piscine au milieu des vignes (terrain 1)"),
"Simulação: núcleo de glamping em madeira (Terreno 1)": ("Simulation: wooden glamping cabins (Plot 1)", "Simulación: núcleo de glamping en madera (Terreno 1)", "Simulation : glamping en bois (terrain 1)"),
"Simulação em IA: casa de campo em granito (Terreno 2)": ("AI simulation: granite country house (Plot 2)", "Simulación con IA: casa de campo de granito (Terreno 2)", "Simulation IA : maison de campagne en granit (terrain 2)"),
"Simulação: casa no topo dos socalcos (Terreno 2)": ("Simulation: house on the top terrace (Plot 2)", "Simulación: casa en lo alto de los bancales (Terreno 2)", "Simulation : maison en haut des terrasses (terrain 2)"),
"Simulação: duas cabanas de madeira nos socalcos (Terreno 2)": ("Simulation: two wooden cabins on the terraces (Plot 2)", "Simulación: dos cabañas de madera en los bancales (Terreno 2)", "Simulation : deux cabanes en bois sur les terrasses (terrain 2)"),
"Ver o vídeo do imóvel": ("Watch the property video", "Ver el vídeo del inmueble", "Voir la vidéo du bien"),
"Terreno 1 e o Recanto de São Bento": ("Plot 1 and Recanto de São Bento", "Terreno 1 y el Recanto de São Bento", "Terrain 1 et le Recanto de São Bento"),
"Terreno 1 e a serra": ("Plot 1 and the hills", "Terreno 1 y la sierra", "Terrain 1 et la montagne"),
"Terreno 1: muro e caminho": ("Plot 1: wall and lane", "Terreno 1: muro y camino", "Terrain 1 : mur et chemin"),
"Terreno 1: caminho de acesso": ("Plot 1: access lane", "Terreno 1: camino de acceso", "Terrain 1 : chemin d'accès"),
"Terreno 1: frente para o caminho": ("Plot 1: frontage on the lane", "Terreno 1: frente al camino", "Terrain 1 : façade sur le chemin"),
"Terreno 2": ("Plot 2", "Terreno 2", "Terrain 2"),
"Localização aproximada do imóvel": ("Approximate location of the property", "Ubicación aproximada del inmueble", "Localisation approximative du bien"),
"Contacto rápido por WhatsApp": ("Quick contact on WhatsApp", "Contacto rápido por WhatsApp", "Contact rapide par WhatsApp"),
"Fale comigo: WhatsApp Casemiro Ramos": ("Talk to me: WhatsApp Casemiro Ramos", "Hable conmigo: WhatsApp Casemiro Ramos", "Parlez-moi : WhatsApp Casemiro Ramos"),
"Ligar a Casemiro Ramos, +351 935 101 667": ("Call Casemiro Ramos, +351 935 101 667", "Llamar a Casemiro Ramos, +351 935 101 667", "Appeler Casemiro Ramos, +351 935 101 667"),
"Fale comigo: WhatsApp Francisco Medeiros": ("Talk to me: WhatsApp Francisco Medeiros", "Hable conmigo: WhatsApp Francisco Medeiros", "Parlez-moi : WhatsApp Francisco Medeiros"),
"Ligar a Francisco Medeiros, +351 912 706 395": ("Call Francisco Medeiros, +351 912 706 395", "Llamar a Francisco Medeiros, +351 912 706 395", "Appeler Francisco Medeiros, +351 912 706 395"),
"Fotografia ampliada": ("Enlarged photo", "Foto ampliada", "Photo agrandie"),
"Limites aproximados": ("Approximate boundaries", "Límites aproximados", "Limites approximatives"),
}

# Mensagens de WhatsApp (texto descodificado) PT -> idiomas
WA = {
 "gostava de marcar uma visita ao Terrenos em Monção": ("I'd like to book a visit to the plots in Monção", "me gustaría reservar una visita a los terrenos en Monção", "j'aimerais réserver une visite des terrains à Monção"),
 "pode enviar-me a ficha completa do Terrenos em Monção": ("could you send me the full details of the plots in Monção", "¿puede enviarme la ficha completa de los terrenos en Monção", "pouvez-vous m'envoyer la fiche complète des terrains à Monção"),
 "gostava de simular o crédito para o Terrenos em Monção": ("I'd like to simulate financing for the plots in Monção", "me gustaría simular la financiación de los terrenos en Monção", "j'aimerais simuler un crédit pour les terrains à Monção"),
 "gostava de saber mais sobre o apoio no crédito habitação.": ("I'd like to know more about financing.", "me gustaría saber más sobre la financiación.", "j'aimerais en savoir plus sur le financement."),
 "gostava de pedir uma avaliação gratuita do meu imóvel.": ("I'd like a free valuation of my property.", "me gustaría pedir una valoración gratuita de mi inmueble.", "j'aimerais une estimation gratuite de mon bien."),
 "Olá": ("Hello", "Hola", "Bonjour"),
}
LANG_NAMES = {'pt': 'Português', 'en': 'English', 'es': 'Español', 'fr': 'Français'}


def fix_wa(m, i):
    url = m.group(0)
    pre, q = url.split('?text=', 1)
    txt = urllib.parse.unquote(q)
    for a, b in WA.items():
        txt = txt.replace(a, b[i])
    txt = txt.replace('ref. ', 'ref. ')
    return pre + '?text=' + urllib.parse.quote(txt, safe='')


def switcher(cur):
    links = []
    for l in ['pt', 'en', 'es', 'fr']:
        href = BASE if l == 'pt' else BASE + l + '/'
        st = 'font-weight:800;text-decoration:underline' if l == cur else 'opacity:.8'
        links.append(f'<a href="{href}" hreflang="{l}" lang="{l}" style="color:inherit;{st}">{l.upper()}</a>')
    return ('<div class="langsw" style="position:relative;z-index:5;background:#0F2438;color:#F7F5F0;font:700 12px/1 Mulish,sans-serif;'
            'letter-spacing:.12em;text-align:right;padding:8px 18px">' + ' &nbsp;·&nbsp; '.join(links) + '</div>')


def alternates():
    out = [f'<link rel="alternate" hreflang="pt-PT" href="{BASE}">']
    for l in ['en', 'es', 'fr']:
        out.append(f'<link rel="alternate" hreflang="{l}" href="{BASE}{l}/">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}">')
    return ''.join(out)


def strip_alts(s):
    return re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)


def build():
    pt = open(SRC).read()
    pt = strip_alts(pt).replace('<!--langsw-->', '')
    pt = re.sub(r'<div class="langsw".*?</div>', '', pt, flags=re.S)
    keys = sorted(T, key=len, reverse=True)
    for i, l in enumerate(['en', 'es', 'fr']):
        s = pt
        # textos e atributos
        for k in keys:
            v = T[k][i]
            s = s.replace('>' + k + '<', '>' + v + '<')
            s = s.replace('="' + k + '"', '="' + v + '"')
            s = s.replace('"' + json.dumps(k, ensure_ascii=False)[1:-1] + '"', '"' + json.dumps(v, ensure_ascii=False)[1:-1] + '"')
        # textos com espaços/quebras à volta
        for k in keys:
            s = re.sub(r'>(\s+)' + re.escape(k) + r'(\s+)<', lambda m: '>' + m.group(1) + T[k][i] + m.group(2) + '<', s)
        s = re.sub(r'https://wa\.me/\d+\?text=[^"\']+', lambda m: fix_wa(m, i), s)
        s = re.sub(r'wa\.me/\d+\?text=[^"\']+', lambda m: fix_wa(m, i), s)
        # caminhos relativos (a página fica numa subpasta)
        s = re.sub(r'((?:src|href|poster|data-full|data-src)=")(img/|video/)', r'\1../\2', s)
        s = re.sub(r'(srcset="[^"]*")', lambda m: re.sub(r'("|, )img/', r'\1../img/', m.group(1)), s)
        s = s.replace('href="../"', 'href="../../"')
        # língua, canonical, og, json-ld
        s = s.replace('<html lang="pt-PT">', f'<html lang="{HTML_LANG[l]}">', 1)
        s = s.replace(f'<link rel="canonical" href="{BASE}">', f'<link rel="canonical" href="{BASE}{l}/">' + alternates(), 1)
        s = s.replace(f'og:url" content="{BASE}"', f'og:url" content="{BASE}{l}/"')
        s = s.replace(f'"url":"{BASE}"', f'"url":"{BASE}{l}/"').replace('"inLanguage":"pt-PT"', f'"inLanguage":"{l}"')
        s = s.replace('content="pt_PT"', {'en': 'content="en_GB"', 'es': 'content="es_ES"', 'fr': 'content="fr_FR"'}[l])
        # seletor de línguas logo a seguir ao <body>
        s = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + switcher(l), s, count=1)
        d = os.path.join(ROOT, 'cordiallevel/moncao', l)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(s)
        left = [k for k in keys if ('>' + k + '<') in s and T[k][i] != k]
        print(l, 'ok', 'por traduzir:', left[:5])
    # PT: hreflang + seletor
    s = pt.replace(f'<link rel="canonical" href="{BASE}">', f'<link rel="canonical" href="{BASE}">' + alternates(), 1)
    s = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + switcher('pt'), s, count=1)
    open(SRC, 'w').write(s)


if __name__ == '__main__':
    build()
