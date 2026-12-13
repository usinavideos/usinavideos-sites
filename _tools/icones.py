"""Ícones de linha (24x24) para cada serviço. Desenhos originais e simples, traço com currentColor."""
P = {
 'video-fotografia-imoveis-porto': '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="m10.5 12.5 4 2.5-4 2.5z"/>',
 'pagina-especial-imovel': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 8h18"/><path d="M12 18s-3.5-3-3.5-5.2a3.5 3.5 0 0 1 7 0C15.5 15 12 18 12 18z"/><circle cx="12" cy="12.8" r="1"/>',
 'video-stands-concessionarios': '<path d="M3 16v-3l2-5h14l2 5v3"/><path d="M3 16h18"/><circle cx="7.5" cy="16.5" r="2"/><circle cx="16.5" cy="16.5" r="2"/><path d="M5 13h14"/>',
 'video-empresas-comercio': '<path d="M4 9 5.5 4h13L20 9"/><path d="M4 9a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0 2.7 2.7 0 0 0 5.3 0"/><path d="M5 11v9h14v-9"/><path d="M10 20v-5h4v5"/>',
 'desporto-highlights-basquetebol': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3v18"/><path d="M5.6 5.6c3 2.6 3 10.2 0 12.8"/><path d="M18.4 5.6c-3 2.6-3 10.2 0 12.8"/>',
 'marketing-clubes-eventos-desportivos': '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4"/><path d="M16 6h3a3 3 0 0 1-3 4"/><path d="M12 13v4"/><path d="M8.5 20h7l-1-3h-5z"/>',
 'redes-sociais': '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/><path d="M12 14s-3-1.9-3-3.9a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8C15 12.1 12 14 12 14z"/>',
 'sites-landing-pages': '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/><path d="m9.5 8.5-2 2 2 2"/><path d="m14.5 8.5 2 2-2 2"/>',
 'campanhas-anuncios': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/><path d="m15 9 5-5"/><path d="M17 4h3v3"/>',
 'identidade-visual-marca': '<path d="M12 3 6 9l2 9h8l2-9z"/><path d="M12 3v8"/><circle cx="12" cy="12" r="1.5"/><path d="M8 21h8"/>',
 'podcasts-diretos': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0"/><path d="M12 17.5V21"/><path d="M8.5 21h7"/>',
}
CSS = (".ic{flex:none;display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;"
       "background:var(--amarelo);color:var(--carvao)}.ic svg{width:24px;height:24px}")


def svg(slug, size=None):
    p = P.get(slug)
    if not p:
        return ''
    return (f'<span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg></span>')
