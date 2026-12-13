# Traduções EN e ES das páginas de serviço (lido por servicos.py). Mesmo conteúdo do PT, sem preços.
# Cada entrada substitui os textos da página PT com o mesmo slug; imagens, vídeos e links vêm do PT.
TR = {'en': {}, 'es': {}}

UI = {
    'pt': dict(lang='pt-PT', og='pt_PT', home='/', inicio='Início', servicos='Serviços', svc_path='/servicos/',
               portefolio='Portefólio', sobre='Sobre', sobre_path='/sobre/', blog='Blog', contacto='Contacto', contacto_path='/contacto/',
               faq_nav='Perguntas frequentes', faq_path='/perguntas-frequentes/',
               peca='Peça orçamento', pedir_wa='Pedir orçamento no WhatsApp', marcar='Marcar uma conversa',
               tel='Telefone:', tel_nota='(chamada para a rede móvel nacional)', inclui='O que inclui', como='Como funciona',
               trabalhos='Trabalhos reais', tst='O que dizem os clientes', faq='Perguntas frequentes', falar='Falar no WhatsApp',
               ligar='Ligar', veja='Veja também', ver_video='Ver o vídeo', rodape='Vila do Conde, Porto',
               idx_title='Serviços: vídeo, fotografia, redes sociais e sites · Usina Vídeos',
               idx_desc='Vídeo e fotografia de imóveis, stands, empresas, desporto, redes sociais, sites, identidade visual, podcasts e campanhas no Grande Porto e no Norte de Portugal. Peça orçamento.',
               idx_h1='Serviços da Usina Vídeos', idx_h2='Escolha o serviço',
               idx_ans='Vídeo, fotografia, drone, redes sociais, sites e campanhas para consultores imobiliários, stands, empresas e clubes do Grande Porto e do Norte de Portugal. Cada serviço pode ser contratado sozinho ou em conjunto, com fotografias em 48 horas e vídeos em 72 horas.',
               idx_wa='Olá Freire, gostaria de pedir um orçamento à Usina Vídeos.', mais_pt=''),
    'en': dict(lang='en', og='en_GB', home='/en/', inicio='Home', servicos='Services', svc_path='/en/services/',
               portefolio='Portfolio', sobre='About', sobre_path='/en/#quem', blog='Blog (PT)', contacto='Contact', contacto_path='/en/contact/',
               faq_nav='FAQ', faq_path='/perguntas-frequentes/',
               peca='Get a quote', pedir_wa='Ask for a quote on WhatsApp', marcar='Book a call',
               tel='Phone:', tel_nota='(call to a Portuguese mobile number)', inclui="What's included", como='How it works',
               trabalhos='Real work', tst='What clients say', faq='Frequently asked questions', falar='Message us on WhatsApp',
               ligar='Call', veja='See also', ver_video='Watch the video', rodape='Vila do Conde, Porto, Portugal',
               idx_title='Services: video, photography, social media and websites in Porto · Usina Vídeos',
               idx_desc='Real estate video and photography, property pages, car dealers, businesses and websites in Greater Porto and Northern Portugal. In English, Portuguese and Spanish. Ask for a quote.',
               idx_h1='Usina Vídeos services', idx_h2='Choose a service',
               idx_ans='Video, photography, drone, social media, websites and campaigns for real estate agents, car dealers, businesses and clubs in Greater Porto and Northern Portugal. Photos delivered in 48 hours and edited videos in 72 hours, in English, Portuguese and Spanish.',
               idx_wa='Hello Freire, I would like a quote from Usina Vídeos.',
               mais_pt='More services (in Portuguese): sports content, social media, campaigns, brand identity, podcasts and live streams.'),
    'es': dict(lang='es', og='es_ES', home='/es/', inicio='Inicio', servicos='Servicios', svc_path='/es/servicios/',
               portefolio='Portafolio', sobre='Quiénes somos', sobre_path='/es/#quem', blog='Blog (PT)', contacto='Contacto', contacto_path='/es/contacto/',
               faq_nav='Preguntas frecuentes', faq_path='/perguntas-frequentes/',
               peca='Pida presupuesto', pedir_wa='Pedir presupuesto por WhatsApp', marcar='Reservar una llamada',
               tel='Teléfono:', tel_nota='(llamada a un móvil de Portugal)', inclui='Qué incluye', como='Cómo funciona',
               trabalhos='Trabajos reales', tst='Lo que dicen los clientes', faq='Preguntas frecuentes', falar='Escribir por WhatsApp',
               ligar='Llamar', veja='Vea también', ver_video='Ver el vídeo', rodape='Vila do Conde, Oporto, Portugal',
               idx_title='Servicios: vídeo, fotografía, redes sociales y webs en Oporto · Usina Vídeos',
               idx_desc='Vídeo y fotografía inmobiliaria, páginas de inmuebles, concesionarios, empresas y webs en el Gran Oporto y el Norte de Portugal. En español, portugués e inglés. Pida presupuesto.',
               idx_h1='Servicios de Usina Vídeos', idx_h2='Elija el servicio',
               idx_ans='Vídeo, fotografía, dron, redes sociales, webs y campañas para agentes inmobiliarios, concesionarios, empresas y clubes del Gran Oporto y el Norte de Portugal. Fotos en 48 horas y vídeos editados en 72 horas, en español, portugués e inglés.',
               idx_wa='Hola Freire, me gustaría pedir un presupuesto a Usina Vídeos.',
               mais_pt='Más servicios (en portugués): contenidos deportivos, redes sociales, campañas, identidad visual, podcasts y directos.'),
}

# ---------------- EN ----------------
TR['en']['video-fotografia-imoveis-porto'] = dict(
    slug='real-estate-video-photography-porto', nome='Real estate video and photography',
    title='Real estate video and photography in Porto · Usina Vídeos',
    desc='Property photography, video, drone and a dedicated web page for each listing, for real estate agents in Greater Porto. Photos in 48 hours, video in 72 hours. Ask for a quote.',
    h1='Real estate video and photography in Greater Porto',
    resposta=('Usina Vídeos films and photographs properties for real estate agents and agencies in Greater Porto and '
              'Northern Portugal: edited photos, video tour, drone and a dedicated page for each property. Photos are '
              'delivered in 48 hours and the edited video in 72 hours, ready for the portals and social media.'),
    wa_msg='Hello Freire, I would like a quote for property video and photography.',
    inclui=[('Edited photography', 'Colour and light corrected room by room, in high resolution for the portals.'),
            ('Video tour', 'Horizontal for YouTube and the portals, vertical for Reels and Shorts.'),
            ('Drone', 'Aerial shots of the property and surroundings, where flight rules allow it.'),
            ('Video with the agent', 'The agent presents the property, building trust with buyers.'),
            ('Property page', 'Its own web address with photos, video, location, nearby services and the agent\'s contacts.'),
            ('Three languages', 'Texts and captions in Portuguese, English and Spanish.')],
    passos=[('Request', 'Send the address and type of property by WhatsApp or phone.'),
            ('Booking', 'We agree on the best day and light for the shoot.'),
            ('Shoot', 'Photos, video and drone on the same visit.'),
            ('Delivery', 'Photos in 48 hours and edited video in 72 hours.')],
    video_t='Video tour: 3-bedroom house in Folgosa, Maia',
    faq=[('How long does delivery take?', 'Photos are delivered in 48 hours and the edited video in 72 hours after the shoot.'),
         ('Which areas do you cover?', 'All of Greater Porto and Northern Portugal: Porto, Matosinhos, Maia, Vila do Conde, Póvoa de Varzim and Vila Nova de Gaia. Other areas on request.'),
         ('Do you film with a drone?', 'Yes, whenever the location and flight rules allow it. Near the airport and other restricted areas we check before the shoot.'),
         ('How much does it cost?', 'It depends on the size of the property and what you need (photos, video, drone, property page). Ask for a quote on WhatsApp: we reply the same day.'),
         ('Can I use the photos and videos on the portals and social media?', 'Yes. We deliver horizontal video for the portals and YouTube and vertical video for Reels, Shorts and TikTok.'),
         ('Do you do virtual staging or AI editing?', 'We offer virtual staging suggestions for empty homes, always labelled as a simulation. Real photos are never altered without that label.')],
    cta_h2='Need a property filmed?', cta_p='Tell us the address and type of property. We reply the same day, Monday to Saturday.')

TR['en']['pagina-especial-imovel'] = dict(
    slug='property-landing-page', nome='Property landing page',
    title='Dedicated property landing page for real estate agents in Porto · Usina Vídeos',
    desc='A page just for your property, with photos, video, walkthrough vlog, location, nearby services and your contacts, to attract buyers and receive viewing requests.',
    h1='A dedicated page for your property, to attract buyers and get enquiries',
    resposta=('We create a page for each of the agent\'s properties, with photos, video, a walkthrough vlog, the location, '
              'nearby services and your contacts. You share one link on social media, WhatsApp and ads, and anyone '
              'interested speaks directly to you. For agents in Greater Porto and Northern Portugal.'),
    wa_msg='Hello Freire, I would like a dedicated page for one of my properties.',
    inclui=[('Photography', 'The best image of the property up front and the full gallery, room by room.'),
            ('Video and vlog', 'The video tour and, if you like, a walkthrough with you presenting the home.'),
            ('Location', 'Map and the area explained: transport, schools, shops, beach or parks nearby.'),
            ('Key facts', 'Areas, layout, parking, outdoor space and what makes this property different.'),
            ('Your contacts', 'Photo, WhatsApp and phone of the agent: viewing requests go straight to you.'),
            ('Ready for ads', 'A light, fast page on mobile, for social media and Facebook and Instagram campaigns.')],
    passos=[('Shoot', 'Photos and video of the property, with drone where possible.'),
            ('First version', 'The page stays private, with a password, for you to review.'),
            ('Changes', 'We adjust texts, photos and details until you approve.'),
            ('Launch', 'The page goes live with a short link, ready to share.')],
    video_t='Video tour: 3-bedroom house in Folgosa, Maia',
    mostra_h='How it looks on a phone',
    mostra_c=[('Opening', 'The best photo, the key facts and the price.'), ('Photos', 'Full gallery, room by room.'), ('Your contacts', 'The agent\'s photo and WhatsApp, always at hand.')],
    mapa_leg='Example of an area map: 3-bedroom flat in Foco, Porto. On the page, the area is explained with transport, shops and nearby services.',
    faq=[('Why do I need it if the property is already on the portals?', 'On the portals your property sits next to others and the enquiry may go to the agency. On the dedicated page there is only your property and your contacts, with video and information that do not fit in a listing.'),
         ('Who receives the enquiries?', 'You do, directly, by WhatsApp or phone. Usina does not keep your clients\' contacts.'),
         ('How long does it take?', 'After the shoot, photos are ready in 48 hours and the video in 72 hours. The page follows straight after, for approval.'),
         ('Is the page public straight away?', 'No. It stays private, with a password, until you approve it. Only then is it published.'),
         ('Can I use the page in ads?', 'Yes. It is designed as the landing page for Facebook and Instagram ads and for sharing on WhatsApp and social media.'),
         ('How much does it cost?', 'It depends on the property and on what is already done (photos, video, texts). Ask for a quote on WhatsApp: we reply the same day.')],
    cta_h2='Want a page just for your property?', cta_p='Tell us which property and where it is. We reply the same day, Monday to Saturday.')

TR['en']['video-stands-concessionarios'] = dict(
    slug='car-dealer-video-reviews-live', nome='Car dealers',
    title='Video, reviews and live streams for car dealers · Motores e Ação · Usina Vídeos',
    desc='Test drives with review and offer, car presentations, live launches, the Resenha Automotiva podcast recorded at your showroom and monthly promotion of new and used car offers, with Motores e Ação.',
    h1='Video, reviews and live streams for car dealers',
    resposta=('With Motores e Ação, automotive journalism since 2002, we produce test drives with review and offer, car '
              'presentations, live launches from your showroom, the Resenha Automotiva podcast recorded at your dealership '
              'and a monthly service promoting your new, nearly new and used car offers.'),
    wa_msg='Hello Freire, I have a car dealership and would like to know the Motores e Ação services.',
    inclui=[('Test drive with review and offer', 'The journalist drives the car, explains how it feels and closes with the offer and the dealer\'s contact.'),
            ('Reviews and presentations', 'Each model presented by an automotive journalist: what it has, who it is for and what it costs.'),
            ('Offers on video', 'New, nearly new and used cars in short videos, with price and dealer contact.'),
            ('Live launches', 'Live streams of launches and events at the dealership, on YouTube, Facebook and Instagram.'),
            ('Podcast at your showroom', 'The Resenha Automotiva recorded live from your dealership, with your team as guests.'),
            ('Promotion on our channels', 'Your brand, showroom and offers in our live streams, on Instagram, Facebook, the website and the YouTube channel.')],
    passos=[('Call', 'Which cars you want to feature and this month\'s offers.'),
            ('Shoot', 'Reviews, offers and photos at the dealership, in one day.'),
            ('Publishing', 'On Motores e Ação, YouTube and social media, with the dealer\'s contact.'),
            ('Next month', 'New offers, a live stream or the podcast, and the monthly report.')],
    mostra_h='Motores e Ação',
    mostra_c=[('Motores e Ação · since 2002', 'Launches, tests and offers, with website, YouTube channel and live streams.'), ('The brand', 'An automotive journalism signature on your dealership\'s videos.')],
    faq=[('Do you promote used and nearly new cars?', 'Yes. New, nearly new and used cars, with short video, photos, price and the dealer\'s contact.'),
         ('Where is it published?', 'On Motores e Ação, its YouTube channel and social media, and on the dealer\'s own channels.'),
         ('Is the review impartial?', 'The review is made by an automotive journalist and says what the car has and who it is for. Paid content is labelled as such.'),
         ('Do you stream launches live?', 'Yes. We stream the launch or event from the dealership, with guests and graphics.'),
         ('How much is the monthly service?', 'It depends on the number of cars, videos and live streams per month. Ask for a quote: we reply the same day.')],
    cta_h2='Want your dealership on Motores e Ação?', cta_p='Tell us which cars and offers you want to show. We reply the same day, Monday to Saturday.')

TR['en']['sites-landing-pages'] = dict(
    slug='websites-developments-projects', nome='Websites for developments and projects',
    title='Websites for property developments, projects, proposals and ideas in Porto · Usina Vídeos',
    desc='Websites and landing pages for property developments, projects, proposals and ideas, with video, photos and direct contacts. In Portuguese, English, Spanish and French. Ask for a quote.',
    h1='Websites for developments, projects, proposals and ideas',
    resposta=('Usina Vídeos builds websites and landing pages for property developments, projects, proposals and ideas '
              'that need to be presented well. We combine video, photography, text and direct contacts in a fast mobile '
              'page, ready to share and, if needed, in several languages.'),
    wa_msg='Hello Freire, I would like a quote for a website.',
    inclui=[('Property development websites', 'The development, its units, the area and the contacts, in several languages.'),
            ('Project and idea websites', 'To launch a project, a brand, an event or an idea and explain why it matters.'),
            ('Online proposals', 'Your commercial proposal on a web page with video, examples and contact buttons, instead of a PDF.'),
            ('Landing pages', 'One page, one goal: book a viewing, ask for a quote or sign up.'),
            ('Direct contacts', 'WhatsApp, phone and email that reach whoever is selling.'),
            ('Languages', 'Portuguese, English, Spanish and, when needed, French.')],
    passos=[('Content', 'Photos, video and texts, made by us or sent by you.'),
            ('First version', 'Private page, with a password, for approval.'),
            ('Changes', 'We change whatever is needed until it is right.'),
            ('Launch', 'The page goes live, ready to share on social media and in ads.')],
    exemplos_t=[('Condomínio Coral, Foz do Douro', 'Website for a development in Portuguese, English, Spanish and French.'),
                ('Cordial Level website', 'Property portfolio with a page per property and the agents\' contacts.'),
                ('Online service proposal', 'The Usina proposal on one page, with examples, video and contacts.'),
                ('Norte Basket', 'News and results website for basketball in Northern Portugal.')],
    faq=[('How much does a website cost?', 'It depends on the number of pages, the content and the languages. Ask for a quote: we reply the same day.'),
         ('Can my commercial proposal be a web page instead of a PDF?', 'Yes. The proposal sits on a private page, with video, examples and contact buttons, and opens on any phone.'),
         ('Can I see the page before it goes public?', 'Yes. The first version stays private, with a password, until you approve it.'),
         ('Will the page appear on Google?', 'We prepare the texts and structured data for Google, but ranking also depends on competition and time.'),
         ('Do you build in English and Spanish?', 'Yes. We build pages in Portuguese, English and Spanish, and in French when the project needs it.')],
    cta_h2='Have a project to present?', cta_p='Tell us what you want to present and to whom. We reply the same day, Monday to Saturday.')

# ---------------- ES ----------------
TR['es']['video-fotografia-imoveis-porto'] = dict(
    slug='video-fotografia-inmobiliaria-oporto', nome='Vídeo y fotografía inmobiliaria',
    title='Vídeo y fotografía inmobiliaria en Oporto · Usina Vídeos',
    desc='Fotografía, vídeo, dron y una página propia para cada inmueble, para agentes inmobiliarios del Gran Oporto. Fotos en 48 horas, vídeo en 72 horas. Pida presupuesto.',
    h1='Vídeo y fotografía inmobiliaria en el Gran Oporto',
    resposta=('Usina Vídeos graba y fotografía inmuebles para agentes y agencias inmobiliarias del Gran Oporto y el Norte '
              'de Portugal: fotos editadas, vídeo-reportaje, dron y una página propia para cada inmueble. Las fotos se '
              'entregan en 48 horas y el vídeo editado en 72 horas, listos para los portales y las redes.'),
    wa_msg='Hola Freire, me gustaría un presupuesto de vídeo y fotografía de un inmueble.',
    inclui=[('Fotografía editada', 'Color y luz corregidos estancia por estancia, en alta resolución para los portales.'),
            ('Vídeo-reportaje', 'En horizontal para YouTube y los portales, en vertical para Reels y Shorts.'),
            ('Dron', 'Planos aéreos del inmueble y del entorno, cuando las normas de vuelo lo permiten.'),
            ('Vídeo con el agente', 'El agente presenta el inmueble y gana la confianza del comprador.'),
            ('Página del inmueble', 'Una dirección propia con fotos, vídeo, ubicación, servicios cercanos y los contactos del agente.'),
            ('Tres idiomas', 'Textos y subtítulos en portugués, inglés y español.')],
    passos=[('Pedido', 'Envíe la dirección y la tipología por WhatsApp o teléfono.'),
            ('Reserva', 'Acordamos el mejor día y la mejor luz para grabar.'),
            ('Grabación', 'Fotos, vídeo y dron en la misma visita.'),
            ('Entrega', 'Fotos en 48 horas y vídeo editado en 72 horas.')],
    video_t='Vídeo-reportaje: casa de 3 dormitorios en Folgosa, Maia',
    faq=[('¿Cuánto tarda la entrega?', 'Las fotos se entregan en 48 horas y el vídeo editado en 72 horas después de la grabación.'),
         ('¿Qué zonas cubren?', 'Todo el Gran Oporto y el Norte de Portugal: Oporto, Matosinhos, Maia, Vila do Conde, Póvoa de Varzim y Vila Nova de Gaia. Otras zonas, bajo presupuesto.'),
         ('¿Graban con dron?', 'Sí, siempre que el lugar y las normas de vuelo lo permitan. Cerca del aeropuerto y de otras zonas restringidas lo comprobamos antes.'),
         ('¿Cuánto cuesta?', 'Depende del tamaño del inmueble y de lo que necesite (fotos, vídeo, dron, página). Pida presupuesto por WhatsApp: respondemos el mismo día.'),
         ('¿Puedo usar las fotos y los vídeos en los portales y en las redes?', 'Sí. Entregamos vídeo horizontal para los portales y YouTube y vertical para Reels, Shorts y TikTok.'),
         ('¿Hacen decoración virtual o edición con IA?', 'Ofrecemos propuestas de decoración virtual para casas vacías, siempre identificadas como simulación. Las fotos reales nunca se alteran sin esa indicación.')],
    cta_h2='¿Tiene un inmueble para grabar?', cta_p='Díganos la dirección y la tipología. Respondemos el mismo día, de lunes a sábado.')

TR['es']['pagina-especial-imovel'] = dict(
    slug='pagina-especial-inmueble', nome='Página especial del inmueble',
    title='Página especial del inmueble para agentes inmobiliarios en Oporto · Usina Vídeos',
    desc='Una página solo para su inmueble, con fotos, vídeo, vlog de visita, ubicación, servicios cercanos y sus contactos, para atraer compradores y recibir peticiones de visita.',
    h1='Una página especial para su inmueble, para atraer clientes y recibir contactos',
    resposta=('Creamos una página propia para cada inmueble del agente, con fotos, vídeo, vlog de visita, ubicación, '
              'servicios cercanos y sus contactos. Comparte un solo enlace en redes, WhatsApp y anuncios, y quien tenga '
              'interés habla directamente con usted. Para agentes del Gran Oporto y el Norte de Portugal.'),
    wa_msg='Hola Freire, me gustaría una página especial para uno de mis inmuebles.',
    inclui=[('Fotografías', 'La mejor imagen del inmueble en portada y la galería completa, estancia por estancia.'),
            ('Vídeo y vlog', 'El vídeo-reportaje y, si quiere, una visita guiada con usted presentando la casa.'),
            ('Ubicación', 'Mapa y la zona explicada: transporte, colegios, comercio, playa o parques cerca.'),
            ('Ficha y diferencias', 'Superficies, tipología, garaje, exterior y lo que hace único a este inmueble.'),
            ('Sus contactos', 'Foto, WhatsApp y teléfono del agente: las peticiones de visita le llegan directamente.'),
            ('Lista para anuncios', 'Página ligera y rápida en el móvil, para redes y campañas en Facebook e Instagram.')],
    passos=[('Grabación', 'Fotos y vídeo del inmueble, con dron cuando el lugar lo permite.'),
            ('Primera versión', 'La página queda privada, con contraseña, para revisarla.'),
            ('Ajustes', 'Corregimos textos, fotos y datos hasta que la apruebe.'),
            ('Publicación', 'La página sale con un enlace corto, lista para compartir.')],
    video_t='Vídeo-reportaje: casa de 3 dormitorios en Folgosa, Maia',
    mostra_h='Así se ve en el móvil',
    mostra_c=[('Portada', 'La mejor foto, lo esencial del inmueble y el precio.'), ('Fotos', 'Galería completa, estancia por estancia.'), ('Sus contactos', 'Foto y WhatsApp del agente, siempre a mano.')],
    mapa_leg='Ejemplo de mapa de la zona: piso de 3 dormitorios en Foco, Oporto. En la página, la zona se explica con transporte, comercio y servicios cercanos.',
    faq=[('¿Para qué sirve si el inmueble ya está en los portales?', 'En los portales su inmueble aparece junto a otros y el contacto puede ir a la agencia. En la página especial solo está su inmueble y sus contactos, con vídeo e información que no caben en un anuncio.'),
         ('¿A quién llegan los contactos?', 'Directamente a usted, por WhatsApp o teléfono. Usina no se queda con los contactos de sus clientes.'),
         ('¿Cuánto tarda en estar lista?', 'Después de la grabación, las fotos están en 48 horas y el vídeo en 72 horas. La página llega justo después, para aprobarla.'),
         ('¿La página es pública enseguida?', 'No. Queda privada, con contraseña, hasta que la apruebe. Solo entonces se publica.'),
         ('¿Puedo usar la página en anuncios?', 'Sí. Está pensada como destino de anuncios en Facebook e Instagram y para compartir por WhatsApp y redes.'),
         ('¿Cuánto cuesta?', 'Depende del inmueble y de lo que ya tenga hecho (fotos, vídeo, textos). Pida presupuesto por WhatsApp: respondemos el mismo día.')],
    cta_h2='¿Quiere una página solo para su inmueble?', cta_p='Díganos qué inmueble es y dónde está. Respondemos el mismo día, de lunes a sábado.')

TR['es']['video-stands-concessionarios'] = dict(
    slug='video-concesionarios-reviews-directos', nome='Concesionarios y automoción',
    title='Vídeo, reviews y directos para concesionarios · Motores e Ação · Usina Vídeos',
    desc='Pruebas con review y oferta, presentaciones de coches, lanzamientos en directo, el podcast Resenha Automotiva grabado en su tienda y difusión mensual de ofertas de coches nuevos, seminuevos y usados, con Motores e Ação.',
    h1='Vídeo, reviews y directos para concesionarios',
    resposta=('Con Motores e Ação, periodismo del motor desde 2002, hacemos pruebas con review y oferta, presentaciones '
              'de coches, lanzamientos en directo desde el concesionario, el podcast Resenha Automotiva grabado en su '
              'tienda y un servicio mensual de difusión de sus ofertas de coches nuevos, seminuevos y usados.'),
    wa_msg='Hola Freire, tengo un concesionario y me gustaría conocer los servicios de Motores e Ação.',
    inclui=[('Prueba con review y oferta', 'El periodista conduce el coche, cuenta cómo va y cierra con la oferta y el contacto del concesionario.'),
            ('Reviews y presentaciones', 'Cada modelo presentado por un periodista del motor: qué tiene, para quién es y cuánto cuesta.'),
            ('Ofertas en vídeo', 'Coches nuevos, seminuevos y usados en vídeo corto, con precio y contacto.'),
            ('Lanzamientos en directo', 'Directos de lanzamientos y eventos en el concesionario, en YouTube, Facebook e Instagram.'),
            ('Podcast en su tienda', 'La Resenha Automotiva grabada en directo desde su concesionario, con su equipo como invitado.'),
            ('Difusión en nuestros medios', 'Su marca, su tienda y sus ofertas en nuestros directos, en Instagram, Facebook, la web y el canal de YouTube.')],
    passos=[('Conversación', 'Qué coches quiere destacar y qué ofertas tiene este mes.'),
            ('Grabación', 'Reviews, ofertas y fotos en el concesionario, en un solo día.'),
            ('Publicación', 'En Motores e Ação, YouTube y redes, con el contacto del concesionario.'),
            ('Mes siguiente', 'Nuevas ofertas, un directo o el podcast, y el informe del mes.')],
    mostra_h='Motores e Ação',
    mostra_c=[('Motores e Ação · desde 2002', 'Lanzamientos, pruebas y ofertas, con web, canal de YouTube y directos.'), ('La marca', 'Firma de periodismo del motor en los vídeos de su concesionario.')],
    faq=[('¿Difunden coches usados y seminuevos?', 'Sí. Nuevos, seminuevos y usados, con vídeo corto, fotos, precio y el contacto del concesionario.'),
         ('¿Dónde se publica?', 'En Motores e Ação, en su canal de YouTube y en sus redes, y en los canales del concesionario.'),
         ('¿La review es imparcial?', 'La review la hace un periodista del motor y dice qué tiene el coche y para quién es. El contenido pagado se identifica como tal.'),
         ('¿Hacen directos de lanzamientos?', 'Sí. Emitimos el lanzamiento o el evento desde el concesionario, con invitados y grafismos.'),
         ('¿Cuánto cuesta el servicio mensual?', 'Depende del número de coches, vídeos y directos al mes. Pida presupuesto: respondemos el mismo día.')],
    cta_h2='¿Quiere su concesionario en Motores e Ação?', cta_p='Díganos qué coches y ofertas quiere mostrar. Respondemos el mismo día, de lunes a sábado.')

TR['es']['sites-landing-pages'] = dict(
    slug='webs-promociones-proyectos', nome='Webs para promociones y proyectos',
    title='Webs para promociones inmobiliarias, proyectos, propuestas e ideas en Oporto · Usina Vídeos',
    desc='Webs y landing pages para promociones inmobiliarias, proyectos, propuestas e ideas, con vídeo, fotos y contactos directos. En portugués, inglés, español y francés. Pida presupuesto.',
    h1='Webs para promociones, proyectos, propuestas e ideas',
    resposta=('Usina Vídeos hace webs y landing pages para promociones inmobiliarias, proyectos, propuestas e ideas que '
              'necesitan presentarse bien. Unimos vídeo, fotografía, texto y contactos directos en una página rápida en '
              'el móvil, lista para compartir y, si hace falta, en varios idiomas.'),
    wa_msg='Hola Freire, me gustaría un presupuesto para una web.',
    inclui=[('Webs de promociones', 'La promoción, sus viviendas, la zona y los contactos, en varios idiomas.'),
            ('Webs de proyectos e ideas', 'Para lanzar un proyecto, una marca, un evento o una idea y explicar por qué importa.'),
            ('Propuestas online', 'Su propuesta comercial en una página con vídeo, ejemplos y botones de contacto, en lugar de un PDF.'),
            ('Landing pages', 'Una página con un objetivo: reservar visita, pedir presupuesto o inscribirse.'),
            ('Contactos directos', 'WhatsApp, teléfono y correo que llegan a quien vende.'),
            ('Idiomas', 'Portugués, inglés, español y, cuando hace falta, francés.')],
    passos=[('Contenido', 'Fotos, vídeo y textos, hechos por nosotros o enviados por usted.'),
            ('Primera versión', 'Página privada, con contraseña, para aprobar.'),
            ('Ajustes', 'Cambiamos lo necesario hasta que quede como quiere.'),
            ('Publicación', 'Página en línea, lista para compartir en redes y anuncios.')],
    exemplos_t=[('Condomínio Coral, Foz do Douro', 'Web de una promoción en portugués, inglés, español y francés.'),
                ('Web de Cordial Level', 'Cartera de inmuebles con una página por inmueble y los contactos de los agentes.'),
                ('Propuesta de servicios online', 'La propuesta de Usina en una página, con ejemplos, vídeo y contactos.'),
                ('Norte Basket', 'Web de noticias y resultados del baloncesto del Norte de Portugal.')],
    faq=[('¿Cuánto cuesta una web?', 'Depende del número de páginas, del contenido y de los idiomas. Pida presupuesto: respondemos el mismo día.'),
         ('¿Mi propuesta comercial puede ser una página en lugar de un PDF?', 'Sí. La propuesta queda en una página privada, con vídeo, ejemplos y botones de contacto, y se abre en cualquier móvil.'),
         ('¿Puedo ver la página antes de que sea pública?', 'Sí. La primera versión queda privada, con contraseña, hasta que la apruebe.'),
         ('¿La página aparece en Google?', 'Preparamos los textos y los datos estructurados para Google, pero el posicionamiento depende también de la competencia y del tiempo.'),
         ('¿Las hacen en inglés y español?', 'Sí. Hacemos las páginas en portugués, inglés y español, y en francés cuando el proyecto lo pide.')],
    cta_h2='¿Tiene un proyecto que presentar?', cta_p='Díganos qué quiere presentar y a quién. Respondemos el mismo día, de lunes a sábado.')

# Exemplos (mesma ordem do PT)
TR['en']['video-fotografia-imoveis-porto']['exemplos_t'] = [
    ('3-bedroom house in Folgosa, Maia', 'Photos, video and drone of a house in a gated community with pool, tennis and spa.'),
    ('3-bedroom flat in Leça da Palmeira', 'Video tour and dedicated page, next to the Piscinas das Marés.'),
    ('House in Foz do Douro, Porto', 'Drone, photography and video of a sea-view house.'),
    ('3-bedroom flat to rent in Foco, Porto', 'Photos and rental page with the area of Foco and Bessa.')]
TR['es']['video-fotografia-imoveis-porto']['exemplos_t'] = [
    ('Casa de 3 dormitorios en Folgosa, Maia', 'Fotos, vídeo y dron de una casa en urbanización con piscina, tenis y spa.'),
    ('Piso de 3 dormitorios en Leça da Palmeira', 'Vídeo-reportaje y página propia, junto a las Piscinas das Marés.'),
    ('Casa en Foz do Douro, Oporto', 'Dron, fotografía y vídeo de una casa con vistas al mar.'),
    ('Piso de 3 dormitorios en alquiler en Foco, Oporto', 'Fotos y página de alquiler con la zona de Foco y Bessa.')]
TR['en']['pagina-especial-imovel']['exemplos_t'] = [
    ('3-bedroom flat, Av. João XXI, Lisbon', 'Page with video, terrace, bare ownership explained and Cordial Level contacts.'),
    ('3-bedroom flat in Foco, Porto', 'Flat to rent, with the Foco and Bessa area and a request for terms.'),
    ('3-bedroom flat in Leça da Palmeira', 'Areas, parking and the surroundings next to the Piscinas das Marés.')]
TR['es']['pagina-especial-imovel']['exemplos_t'] = [
    ('Piso de 3 dormitorios, Av. João XXI, Lisboa', 'Página con vídeo, terraza, nuda propiedad explicada y contactos de Cordial Level.'),
    ('Piso de 3 dormitorios en Foco, Oporto', 'Piso en alquiler, con la zona de Foco y Bessa y la petición de condiciones.'),
    ('Piso de 3 dormitorios en Leça da Palmeira', 'Superficies, garaje y el entorno junto a las Piscinas das Marés.')]
TR['en']['video-stands-concessionarios']['exemplos_t'] = [
    ('Motores e Ação', 'Tests, news and offers on the automotive journalism portal.'),
    ('Motores e Ação on YouTube', 'Reviews, comparisons and live streams.'),
    ('Live streams with graphics', 'Broadcasts with guests, names and lower thirds.')]
TR['es']['video-stands-concessionarios']['exemplos_t'] = [
    ('Motores e Ação', 'Pruebas, noticias y ofertas en el portal de periodismo del motor.'),
    ('Canal Motores e Ação en YouTube', 'Reviews, comparativas y directos.'),
    ('Directos con grafismos', 'Emisiones con invitados, nombres y rótulos.')]
