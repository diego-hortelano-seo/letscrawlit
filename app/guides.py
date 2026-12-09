"""Guides on letscrawlit.com: each warning and each results tab links to the guide that explains it.

The guides live only on the website; the app just links to them, in the interface language. URLs taken from
the site's sitemap and the hreflang of each guide (check them again when guides are added or renamed).
"""
from __future__ import annotations

import re

SITE = "https://letscrawlit.com/"
GUIDES_ES = SITE + "guias/"

# home and guide index per language (Spanish is the default, without prefix)
HOME = {"en": SITE + "en/", "fr": SITE + "fr/", "it": SITE + "it/", "pt": SITE + "pt/", "de": SITE + "de/"}
INDEX = {"en": SITE + "en/guides/", "fr": SITE + "fr/guides-fr/", "it": SITE + "it/guide/",
         "pt": SITE + "pt/guias-pt/", "de": SITE + "de/ratgeber/"}

# Spanish slug -> the same guide in the other languages
TRANSLATIONS: dict[str, dict[str, str]] = {
    "accesibilidad-web-seo": {"en": "https://letscrawlit.com/en/guides/web-accessibility-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/accessibilite-web-seo/", "it": "https://letscrawlit.com/it/guide/accessibilita-web-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/acessibilidade-web-seo/", "de": "https://letscrawlit.com/de/ratgeber/barrierefreiheit-website-seo/"},
    "alternativa-gratis-screaming-frog": {"en": "https://letscrawlit.com/en/guides/free-screaming-frog-alternative/", "fr": "https://letscrawlit.com/fr/guides-fr/alternative-gratuite-screaming-frog/", "it": "https://letscrawlit.com/it/guide/alternativa-gratuita-screaming-frog/", "pt": "https://letscrawlit.com/pt/guias-pt/alternativa-gratuita-screaming-frog-pt/", "de": "https://letscrawlit.com/de/ratgeber/kostenlose-screaming-frog-alternative/"},
    "amp-seo": {"en": "https://letscrawlit.com/en/guides/amp-seo-en/", "fr": "https://letscrawlit.com/fr/guides-fr/amp-seo-fr/", "it": "https://letscrawlit.com/it/guide/amp-seo-it/", "pt": "https://letscrawlit.com/pt/guias-pt/amp-seo-pt/", "de": "https://letscrawlit.com/de/ratgeber/amp-seo-de/"},
    "api-pagespeed-insights": {"en": "https://letscrawlit.com/en/guides/pagespeed-insights-api/", "fr": "https://letscrawlit.com/fr/guides-fr/api-pagespeed-insights-fr/", "it": "https://letscrawlit.com/it/guide/api-pagespeed-insights-it/", "pt": "https://letscrawlit.com/pt/guias-pt/api-pagespeed-insights-pt/", "de": "https://letscrawlit.com/de/ratgeber/pagespeed-insights-api-de/"},
    "auditoria-seo-ci-cd": {"en": "https://letscrawlit.com/en/guides/seo-audit-ci-cd/", "fr": "https://letscrawlit.com/fr/guides-fr/audit-seo-ci-cd/", "it": "https://letscrawlit.com/it/guide/audit-seo-ci-cd-it/", "pt": "https://letscrawlit.com/pt/guias-pt/auditoria-seo-ci-cd-pt/", "de": "https://letscrawlit.com/de/ratgeber/seo-audit-ci-cd-de/"},
    "auditoria-seo-local": {"en": "https://letscrawlit.com/en/guides/local-seo-audit/", "fr": "https://letscrawlit.com/fr/guides-fr/audit-seo-local/", "it": "https://letscrawlit.com/it/guide/audit-seo-locale/", "pt": "https://letscrawlit.com/pt/guias-pt/auditoria-seo-local-pt/", "de": "https://letscrawlit.com/de/ratgeber/lokales-seo-audit/"},
    "auditorias-seo-programadas": {"en": "https://letscrawlit.com/en/guides/scheduled-seo-audits/", "fr": "https://letscrawlit.com/fr/guides-fr/audits-seo-planifies/", "it": "https://letscrawlit.com/it/guide/audit-seo-programmati/", "pt": "https://letscrawlit.com/pt/guias-pt/auditorias-seo-agendadas/", "de": "https://letscrawlit.com/de/ratgeber/geplante-seo-audits/"},
    "bloquear-bots-ia-robots-txt": {"en": "https://letscrawlit.com/en/guides/block-ai-bots-robots-txt/", "fr": "https://letscrawlit.com/fr/guides-fr/bloquer-bots-ia-robots-txt/", "it": "https://letscrawlit.com/it/guide/bloccare-bot-ia-robots-txt/", "pt": "https://letscrawlit.com/pt/guias-pt/bloquear-bots-ia-robots-txt-pt/", "de": "https://letscrawlit.com/de/ratgeber/ki-bots-blockieren-robots-txt/"},
    "buscar-texto-en-todas-las-paginas-de-una-web": {"en": "https://letscrawlit.com/en/guides/search-text-across-website/", "fr": "https://letscrawlit.com/fr/guides-fr/rechercher-texte-toutes-pages-site/", "it": "https://letscrawlit.com/it/guide/cercare-testo-in-tutte-le-pagine-di-un-sito/", "pt": "https://letscrawlit.com/pt/guias-pt/pesquisar-texto-em-todas-as-paginas-de-um-site/", "de": "https://letscrawlit.com/de/ratgeber/text-auf-allen-seiten-suchen/"},
    "cabeceras-de-seguridad-http": {"en": "https://letscrawlit.com/en/guides/http-security-headers/", "fr": "https://letscrawlit.com/fr/guides-fr/en-tetes-securite-http/", "it": "https://letscrawlit.com/it/guide/header-di-sicurezza-http/", "pt": "https://letscrawlit.com/pt/guias-pt/cabecalhos-de-seguranca-http/", "de": "https://letscrawlit.com/de/ratgeber/http-security-header/"},
    "cadenas-de-redirecciones": {"en": "https://letscrawlit.com/en/guides/redirect-chains/", "fr": "https://letscrawlit.com/fr/guides-fr/chaines-de-redirections/", "it": "https://letscrawlit.com/it/guide/catene-di-redirect/", "pt": "https://letscrawlit.com/pt/guias-pt/cadeias-de-redirecionamentos/", "de": "https://letscrawlit.com/de/ratgeber/weiterleitungsketten/"},
    "checklist-migracion-web-seo": {"en": "https://letscrawlit.com/en/guides/website-migration-seo-checklist/", "fr": "https://letscrawlit.com/fr/guides-fr/checklist-migration-site-seo/", "it": "https://letscrawlit.com/it/guide/checklist-migrazione-sito-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/checklist-migracao-site-seo/", "de": "https://letscrawlit.com/de/ratgeber/website-migration-seo-checkliste/"},
    "checklist-seo-tecnico": {"en": "https://letscrawlit.com/en/guides/technical-seo-checklist/", "fr": "https://letscrawlit.com/fr/guides-fr/checklist-seo-technique/", "it": "https://letscrawlit.com/it/guide/checklist-seo-tecnica/", "pt": "https://letscrawlit.com/pt/guias-pt/checklist-seo-tecnico-pt/", "de": "https://letscrawlit.com/de/ratgeber/technisches-seo-checkliste/"},
    "codigos-de-estado-http": {"en": "https://letscrawlit.com/en/guides/http-status-codes/", "fr": "https://letscrawlit.com/fr/guides-fr/codes-statut-http/", "it": "https://letscrawlit.com/it/guide/codici-di-stato-http/", "pt": "https://letscrawlit.com/pt/guias-pt/codigos-de-estado-http-pt/", "de": "https://letscrawlit.com/de/ratgeber/http-statuscodes/"},
    "como-hacer-auditoria-seo-tecnica": {"en": "https://letscrawlit.com/en/guides/technical-seo-audit/", "fr": "https://letscrawlit.com/fr/guides-fr/audit-seo-technique/", "it": "https://letscrawlit.com/it/guide/audit-seo-tecnico/", "pt": "https://letscrawlit.com/pt/guias-pt/auditoria-seo-tecnica/", "de": "https://letscrawlit.com/de/ratgeber/technisches-seo-audit/"},
    "como-usar-letscrawlit": {"en": "https://letscrawlit.com/en/guides/how-to-use-letscrawlit/", "fr": "https://letscrawlit.com/fr/guides-fr/comment-utiliser-letscrawlit/", "it": "https://letscrawlit.com/it/guide/come-usare-letscrawlit/", "pt": "https://letscrawlit.com/pt/guias-pt/como-usar-letscrawlit-pt/", "de": "https://letscrawlit.com/de/ratgeber/letscrawlit-anleitung/"},
    "configurar-crawler-seo": {"en": "https://letscrawlit.com/en/guides/seo-crawler-configuration/", "fr": "https://letscrawlit.com/fr/guides-fr/configurer-crawler-seo/", "it": "https://letscrawlit.com/it/guide/configurare-crawler-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/configurar-crawler-seo-pt/", "de": "https://letscrawlit.com/de/ratgeber/seo-crawler-konfigurieren/"},
    "consultor-seo-ia": {"en": "https://letscrawlit.com/en/guides/ai-seo-consultant/", "fr": "https://letscrawlit.com/fr/guides-fr/consultant-seo-ia/", "it": "https://letscrawlit.com/it/guide/consulente-seo-ia/", "pt": "https://letscrawlit.com/pt/guias-pt/consultor-seo-ia-pt/", "de": "https://letscrawlit.com/de/ratgeber/ki-seo-berater/"},
    "contenido-duplicado-seo": {"en": "https://letscrawlit.com/en/guides/duplicate-content-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/contenu-duplique-seo/", "it": "https://letscrawlit.com/it/guide/contenuti-duplicati-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/conteudo-duplicado-seo/", "de": "https://letscrawlit.com/de/ratgeber/duplicate-content-seo-de/"},
    "contenido-mixto-https": {"en": "https://letscrawlit.com/en/guides/mixed-content-https/", "fr": "https://letscrawlit.com/fr/guides-fr/contenu-mixte-https/", "it": "https://letscrawlit.com/it/guide/contenuti-misti-https/", "pt": "https://letscrawlit.com/pt/guias-pt/conteudo-misto-https/", "de": "https://letscrawlit.com/de/ratgeber/mixed-content-https-de/"},
    "datos-estructurados": {"en": "https://letscrawlit.com/en/guides/structured-data/", "fr": "https://letscrawlit.com/fr/guides-fr/donnees-structurees/", "it": "https://letscrawlit.com/it/guide/dati-strutturati/", "pt": "https://letscrawlit.com/pt/guias-pt/dados-estruturados/", "de": "https://letscrawlit.com/de/ratgeber/strukturierte-daten/"},
    "encontrar-enlaces-rotos": {"en": "https://letscrawlit.com/en/guides/find-broken-links/", "fr": "https://letscrawlit.com/fr/guides-fr/trouver-liens-casses/", "it": "https://letscrawlit.com/it/guide/trovare-link-rotti/", "pt": "https://letscrawlit.com/pt/guias-pt/encontrar-links-partidos/", "de": "https://letscrawlit.com/de/ratgeber/defekte-links-finden/"},
    "enlaces-salientes-seo": {"en": "https://letscrawlit.com/en/guides/outbound-links-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/liens-sortants-seo/", "it": "https://letscrawlit.com/it/guide/link-in-uscita-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/links-de-saida-seo/", "de": "https://letscrawlit.com/de/ratgeber/ausgehende-links-seo/"},
    "enlazado-interno": {"en": "https://letscrawlit.com/en/guides/internal-linking/", "fr": "https://letscrawlit.com/fr/guides-fr/maillage-interne/", "it": "https://letscrawlit.com/it/guide/link-interni/", "pt": "https://letscrawlit.com/pt/guias-pt/links-internos/", "de": "https://letscrawlit.com/de/ratgeber/interne-verlinkung/"},
    "errores-seo-tecnico-comunes": {"en": "https://letscrawlit.com/en/guides/common-technical-seo-issues/", "fr": "https://letscrawlit.com/fr/guides-fr/erreurs-seo-technique-courantes/", "it": "https://letscrawlit.com/it/guide/errori-seo-tecnici-comuni/", "pt": "https://letscrawlit.com/pt/guias-pt/erros-seo-tecnico-comuns/", "de": "https://letscrawlit.com/de/ratgeber/haeufige-technische-seo-fehler/"},
    "es-legal-rastrear-una-web": {"en": "https://letscrawlit.com/en/guides/is-web-crawling-legal/", "fr": "https://letscrawlit.com/fr/guides-fr/est-il-legal-de-crawler-un-site/", "it": "https://letscrawlit.com/it/guide/e-legale-scansionare-un-sito/", "pt": "https://letscrawlit.com/pt/guias-pt/e-legal-rastrear-um-site/", "de": "https://letscrawlit.com/de/ratgeber/ist-web-crawling-legal/"},
    "etiqueta-canonical": {"en": "https://letscrawlit.com/en/guides/canonical-tag/", "fr": "https://letscrawlit.com/fr/guides-fr/balise-canonical/", "it": "https://letscrawlit.com/it/guide/tag-canonical/", "pt": "https://letscrawlit.com/pt/guias-pt/tag-canonical-pt/", "de": "https://letscrawlit.com/de/ratgeber/canonical-tag-seo/"},
    "etiqueta-h1": {"en": "https://letscrawlit.com/en/guides/h1-tag/", "fr": "https://letscrawlit.com/fr/guides-fr/balise-h1/", "it": "https://letscrawlit.com/it/guide/tag-h1/", "pt": "https://letscrawlit.com/pt/guias-pt/tag-h1-pt/", "de": "https://letscrawlit.com/de/ratgeber/h1-tag-de/"},
    "exportar-auditoria-seo-excel": {"en": "https://letscrawlit.com/en/guides/export-seo-audit-excel/", "fr": "https://letscrawlit.com/fr/guides-fr/exporter-audit-seo-excel/", "it": "https://letscrawlit.com/it/guide/esportare-audit-seo-excel/", "pt": "https://letscrawlit.com/pt/guias-pt/exportar-auditoria-seo-excel-pt/", "de": "https://letscrawlit.com/de/ratgeber/seo-audit-nach-excel-exportieren/"},
    "exportar-todas-las-urls-de-una-web": {"en": "https://letscrawlit.com/en/guides/export-all-urls-from-website/", "fr": "https://letscrawlit.com/fr/guides-fr/exporter-toutes-urls-site/", "it": "https://letscrawlit.com/it/guide/esportare-tutti-gli-url-di-un-sito/", "pt": "https://letscrawlit.com/pt/guias-pt/exportar-todos-os-urls-de-um-site/", "de": "https://letscrawlit.com/de/ratgeber/alle-urls-einer-website-exportieren/"},
    "extraer-datos-de-una-web-sin-programar": {"en": "https://letscrawlit.com/en/guides/extract-website-data-without-coding/", "fr": "https://letscrawlit.com/fr/guides-fr/extraire-donnees-site-sans-coder/", "it": "https://letscrawlit.com/it/guide/estrarre-dati-da-un-sito-senza-programmare/", "pt": "https://letscrawlit.com/pt/guias-pt/extrair-dados-de-um-site-sem-programar/", "de": "https://letscrawlit.com/de/ratgeber/daten-von-website-extrahieren-ohne-programmieren/"},
    "generar-sitemap-xml": {"en": "https://letscrawlit.com/en/guides/generate-xml-sitemap/", "fr": "https://letscrawlit.com/fr/guides-fr/generer-sitemap-xml/", "it": "https://letscrawlit.com/it/guide/generare-sitemap-xml/", "pt": "https://letscrawlit.com/pt/guias-pt/gerar-sitemap-xml/", "de": "https://letscrawlit.com/de/ratgeber/xml-sitemap-erstellen/"},
    "hreflang": {"en": "https://letscrawlit.com/en/guides/hreflang-en/", "fr": "https://letscrawlit.com/fr/guides-fr/hreflang-fr/", "it": "https://letscrawlit.com/it/guide/hreflang-it/", "pt": "https://letscrawlit.com/pt/guias-pt/hreflang-pt/", "de": "https://letscrawlit.com/de/ratgeber/hreflang-de/"},
    "ia-para-seo-on-page": {"en": "https://letscrawlit.com/en/guides/ai-for-on-page-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/ia-seo-on-page/", "it": "https://letscrawlit.com/it/guide/ia-per-seo-on-page/", "pt": "https://letscrawlit.com/pt/guias-pt/ia-para-seo-on-page-pt/", "de": "https://letscrawlit.com/de/ratgeber/ki-fuer-onpage-seo/"},
    "informe-seo-para-clientes": {"en": "https://letscrawlit.com/en/guides/seo-report-for-clients/", "fr": "https://letscrawlit.com/fr/guides-fr/rapport-seo-client/", "it": "https://letscrawlit.com/it/guide/report-seo-per-clienti/", "pt": "https://letscrawlit.com/pt/guias-pt/relatorio-seo-para-clientes/", "de": "https://letscrawlit.com/de/ratgeber/seo-report-fuer-kunden/"},
    "instalar-letscrawlit-windows": {"en": "https://letscrawlit.com/en/guides/install-letscrawlit-windows/", "fr": "https://letscrawlit.com/fr/guides-fr/installer-letscrawlit-windows/", "it": "https://letscrawlit.com/it/guide/installare-letscrawlit-windows/", "pt": "https://letscrawlit.com/pt/guias-pt/instalar-letscrawlit-windows-pt/", "de": "https://letscrawlit.com/de/ratgeber/letscrawlit-installieren-windows/"},
    "jerarquia-encabezados-h1-h2-h3": {"en": "https://letscrawlit.com/en/guides/heading-hierarchy-h1-h2-h3/", "fr": "https://letscrawlit.com/fr/guides-fr/hierarchie-titres-h1-h2-h3/", "it": "https://letscrawlit.com/it/guide/gerarchia-titoli-h1-h2-h3/", "pt": "https://letscrawlit.com/pt/guias-pt/hierarquia-cabecalhos-h1-h2-h3/", "de": "https://letscrawlit.com/de/ratgeber/ueberschriften-hierarchie-h1-h2-h3/"},
    "meta-description": {"en": "https://letscrawlit.com/en/guides/meta-description-en/", "fr": "https://letscrawlit.com/fr/guides-fr/meta-description-fr/", "it": "https://letscrawlit.com/it/guide/meta-description-it/", "pt": "https://letscrawlit.com/pt/guias-pt/meta-description-pt/", "de": "https://letscrawlit.com/de/ratgeber/meta-description-de/"},
    "meta-keywords": {"en": "https://letscrawlit.com/en/guides/meta-keywords-en/", "fr": "https://letscrawlit.com/fr/guides-fr/meta-keywords-fr/", "it": "https://letscrawlit.com/it/guide/meta-keywords-it/", "pt": "https://letscrawlit.com/pt/guias-pt/meta-keywords-pt/", "de": "https://letscrawlit.com/de/ratgeber/meta-keywords-de/"},
    "meta-robots-noindex": {"en": "https://letscrawlit.com/en/guides/noindex-meta-robots/", "fr": "https://letscrawlit.com/fr/guides-fr/noindex-meta-robots-fr/", "it": "https://letscrawlit.com/it/guide/noindex-meta-robots-it/", "pt": "https://letscrawlit.com/pt/guias-pt/noindex-meta-robots-pt/", "de": "https://letscrawlit.com/de/ratgeber/noindex-meta-robots-de/"},
    "nap-seo-local": {"en": "https://letscrawlit.com/en/guides/nap-local-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/nap-seo-local-fr/", "it": "https://letscrawlit.com/it/guide/nap-seo-locale/", "pt": "https://letscrawlit.com/pt/guias-pt/nap-seo-local-pt/", "de": "https://letscrawlit.com/de/ratgeber/nap-lokales-seo/"},
    "optimizar-imagenes-seo": {"en": "https://letscrawlit.com/en/guides/optimise-images-for-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/optimiser-images-seo/", "it": "https://letscrawlit.com/it/guide/ottimizzare-immagini-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/otimizar-imagens-seo/", "de": "https://letscrawlit.com/de/ratgeber/bilder-fuer-seo-optimieren/"},
    "organizar-correcciones-auditoria-seo": {"en": "https://letscrawlit.com/en/guides/organise-seo-audit-fixes/", "fr": "https://letscrawlit.com/fr/guides-fr/organiser-corrections-audit-seo/", "it": "https://letscrawlit.com/it/guide/organizzare-correzioni-audit-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/organizar-correcoes-auditoria-seo/", "de": "https://letscrawlit.com/de/ratgeber/seo-audit-korrekturen-organisieren/"},
    "paginacion-seo": {"en": "https://letscrawlit.com/en/guides/pagination-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/pagination-seo-fr/", "it": "https://letscrawlit.com/it/guide/paginazione-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/paginacao-seo/", "de": "https://letscrawlit.com/de/ratgeber/paginierung-seo/"},
    "paginas-huerfanas": {"en": "https://letscrawlit.com/en/guides/orphan-pages/", "fr": "https://letscrawlit.com/fr/guides-fr/pages-orphelines/", "it": "https://letscrawlit.com/it/guide/pagine-orfane/", "pt": "https://letscrawlit.com/pt/guias-pt/paginas-orfas/", "de": "https://letscrawlit.com/de/ratgeber/verwaiste-seiten/"},
    "por-que-mi-pagina-no-sale-en-google": {"en": "https://letscrawlit.com/en/guides/why-page-not-showing-on-google/", "fr": "https://letscrawlit.com/fr/guides-fr/pourquoi-site-n-apparait-pas-google/", "it": "https://letscrawlit.com/it/guide/perche-il-mio-sito-non-appare-su-google/", "pt": "https://letscrawlit.com/pt/guias-pt/porque-o-meu-site-nao-aparece-no-google/", "de": "https://letscrawlit.com/de/ratgeber/seite-nicht-bei-google-gefunden/"},
    "priorizar-errores-seo": {"en": "https://letscrawlit.com/en/guides/prioritise-seo-issues/", "fr": "https://letscrawlit.com/fr/guides-fr/prioriser-erreurs-seo/", "it": "https://letscrawlit.com/it/guide/dare-priorita-errori-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/priorizar-erros-seo/", "de": "https://letscrawlit.com/de/ratgeber/seo-fehler-priorisieren/"},
    "que-es-seo-tecnico": {"en": "https://letscrawlit.com/en/guides/what-is-technical-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/qu-est-ce-que-le-seo-technique/", "it": "https://letscrawlit.com/it/guide/cos-e-la-seo-tecnica/", "pt": "https://letscrawlit.com/pt/guias-pt/o-que-e-seo-tecnico/", "de": "https://letscrawlit.com/de/ratgeber/was-ist-technisches-seo/"},
    "rastrear-subcarpeta-o-subdominio": {"en": "https://letscrawlit.com/en/guides/crawl-subfolder-or-subdomain/", "fr": "https://letscrawlit.com/fr/guides-fr/crawler-sous-dossier-sous-domaine/", "it": "https://letscrawlit.com/it/guide/scansionare-sottocartella-o-sottodominio/", "pt": "https://letscrawlit.com/pt/guias-pt/rastrear-subpasta-ou-subdominio/", "de": "https://letscrawlit.com/de/ratgeber/unterordner-oder-subdomain-crawlen/"},
    "rastrear-web-con-contrasena": {"en": "https://letscrawlit.com/en/guides/crawl-password-protected-site/", "fr": "https://letscrawlit.com/fr/guides-fr/crawler-site-protege-mot-de-passe/", "it": "https://letscrawlit.com/it/guide/scansionare-sito-protetto-da-password/", "pt": "https://letscrawlit.com/pt/guias-pt/rastrear-site-com-palavra-passe/", "de": "https://letscrawlit.com/de/ratgeber/passwortgeschuetzte-website-crawlen/"},
    "renderizado-javascript-seo": {"en": "https://letscrawlit.com/en/guides/javascript-rendering-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/rendu-javascript-seo/", "it": "https://letscrawlit.com/it/guide/rendering-javascript-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/renderizacao-javascript-seo/", "de": "https://letscrawlit.com/de/ratgeber/javascript-rendering-seo-de/"},
    "revisar-ortografia-de-una-web": {"en": "https://letscrawlit.com/en/guides/website-spell-check/", "fr": "https://letscrawlit.com/fr/guides-fr/verifier-orthographe-site/", "it": "https://letscrawlit.com/it/guide/controllo-ortografico-sito/", "pt": "https://letscrawlit.com/pt/guias-pt/verificar-ortografia-de-um-site/", "de": "https://letscrawlit.com/de/ratgeber/rechtschreibpruefung-website/"},
    "robots-txt": {"en": "https://letscrawlit.com/en/guides/robots-txt-en/", "fr": "https://letscrawlit.com/fr/guides-fr/robots-txt-fr/", "it": "https://letscrawlit.com/it/guide/robots-txt-it/", "pt": "https://letscrawlit.com/pt/guias-pt/robots-txt-pt/", "de": "https://letscrawlit.com/de/ratgeber/robots-txt-de/"},
    "search-console-y-auditoria-seo": {"en": "https://letscrawlit.com/en/guides/search-console-seo-audit/", "fr": "https://letscrawlit.com/fr/guides-fr/search-console-audit-seo/", "it": "https://letscrawlit.com/it/guide/search-console-audit-seo-it/", "pt": "https://letscrawlit.com/pt/guias-pt/search-console-auditoria-seo/", "de": "https://letscrawlit.com/de/ratgeber/search-console-seo-audit-de/"},
    "seguimiento-seo-mensual-cliente": {"en": "https://letscrawlit.com/en/guides/monthly-seo-monitoring-clients/", "fr": "https://letscrawlit.com/fr/guides-fr/suivi-seo-mensuel-client/", "it": "https://letscrawlit.com/it/guide/monitoraggio-seo-mensile-clienti/", "pt": "https://letscrawlit.com/pt/guias-pt/acompanhamento-seo-mensal-clientes/", "de": "https://letscrawlit.com/de/ratgeber/monatliches-seo-monitoring-kunden/"},
    "seo-javascript": {"en": "https://letscrawlit.com/en/guides/javascript-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/seo-javascript-fr/", "it": "https://letscrawlit.com/it/guide/seo-javascript-it/", "pt": "https://letscrawlit.com/pt/guias-pt/seo-javascript-pt/", "de": "https://letscrawlit.com/de/ratgeber/javascript-seo-de/"},
    "seo-movil": {"en": "https://letscrawlit.com/en/guides/mobile-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/seo-mobile/", "it": "https://letscrawlit.com/it/guide/seo-mobile-it/", "pt": "https://letscrawlit.com/pt/guias-pt/seo-mobile-pt/", "de": "https://letscrawlit.com/de/ratgeber/mobile-seo-de/"},
    "seo-para-pdf": {"en": "https://letscrawlit.com/en/guides/pdf-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/seo-pdf/", "it": "https://letscrawlit.com/it/guide/seo-pdf-it/", "pt": "https://letscrawlit.com/pt/guias-pt/seo-para-pdf-pt/", "de": "https://letscrawlit.com/de/ratgeber/pdf-seo-de/"},
    "seo-react-angular-vue": {"en": "https://letscrawlit.com/en/guides/react-angular-vue-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/seo-react-angular-vue-fr/", "it": "https://letscrawlit.com/it/guide/seo-react-angular-vue-it/", "pt": "https://letscrawlit.com/pt/guias-pt/seo-react-angular-vue-pt/", "de": "https://letscrawlit.com/de/ratgeber/seo-react-angular-vue-de/"},
    "sitemap-xml": {"en": "https://letscrawlit.com/en/guides/xml-sitemap/", "fr": "https://letscrawlit.com/fr/guides-fr/sitemap-xml-fr/", "it": "https://letscrawlit.com/it/guide/sitemap-xml-it/", "pt": "https://letscrawlit.com/pt/guias-pt/sitemap-xml-pt/", "de": "https://letscrawlit.com/de/ratgeber/xml-sitemap-de/"},
    "texto-alternativo-imagenes": {"en": "https://letscrawlit.com/en/guides/image-alt-text/", "fr": "https://letscrawlit.com/fr/guides-fr/texte-alternatif-images/", "it": "https://letscrawlit.com/it/guide/testo-alternativo-immagini/", "pt": "https://letscrawlit.com/pt/guias-pt/texto-alternativo-imagens/", "de": "https://letscrawlit.com/de/ratgeber/alt-text-bilder/"},
    "thin-content": {"en": "https://letscrawlit.com/en/guides/thin-content-en/", "fr": "https://letscrawlit.com/fr/guides-fr/contenu-pauvre-thin-content/", "it": "https://letscrawlit.com/it/guide/thin-content-it/", "pt": "https://letscrawlit.com/pt/guias-pt/thin-content-pt/", "de": "https://letscrawlit.com/de/ratgeber/thin-content-de/"},
    "title-seo": {"en": "https://letscrawlit.com/en/guides/seo-title-tag/", "fr": "https://letscrawlit.com/fr/guides-fr/balise-title-seo/", "it": "https://letscrawlit.com/it/guide/tag-title-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/title-seo-pt/", "de": "https://letscrawlit.com/de/ratgeber/title-tag-seo/"},
    "titulos-meta-descriptions-duplicados": {"en": "https://letscrawlit.com/en/guides/duplicate-title-tags-meta-descriptions/", "fr": "https://letscrawlit.com/fr/guides-fr/balises-title-meta-descriptions-dupliquees/", "it": "https://letscrawlit.com/it/guide/title-meta-description-duplicati/", "pt": "https://letscrawlit.com/pt/guias-pt/titulos-meta-descriptions-duplicados-pt/", "de": "https://letscrawlit.com/de/ratgeber/doppelte-title-tags-meta-descriptions/"},
    "urls-amigables-seo": {"en": "https://letscrawlit.com/en/guides/seo-friendly-urls/", "fr": "https://letscrawlit.com/fr/guides-fr/url-seo-friendly/", "it": "https://letscrawlit.com/it/guide/url-seo-friendly-it/", "pt": "https://letscrawlit.com/pt/guias-pt/urls-amigaveis-seo/", "de": "https://letscrawlit.com/de/ratgeber/seo-freundliche-urls/"},
    "validacion-html-seo": {"en": "https://letscrawlit.com/en/guides/html-validation-seo/", "fr": "https://letscrawlit.com/fr/guides-fr/validation-html-seo/", "it": "https://letscrawlit.com/it/guide/validazione-html-seo/", "pt": "https://letscrawlit.com/pt/guias-pt/validacao-html-seo/", "de": "https://letscrawlit.com/de/ratgeber/html-validierung-seo/"},
    "velocidad-de-rastreo-user-agent": {"en": "https://letscrawlit.com/en/guides/crawl-speed-user-agent/", "fr": "https://letscrawlit.com/fr/guides-fr/vitesse-crawl-user-agent/", "it": "https://letscrawlit.com/it/guide/velocita-di-scansione-user-agent/", "pt": "https://letscrawlit.com/pt/guias-pt/velocidade-de-rastreio-user-agent/", "de": "https://letscrawlit.com/de/ratgeber/crawl-geschwindigkeit-user-agent/"},
    "visualizar-arquitectura-web": {"en": "https://letscrawlit.com/en/guides/visualise-site-architecture/", "fr": "https://letscrawlit.com/fr/guides-fr/visualiser-architecture-site/", "it": "https://letscrawlit.com/it/guide/visualizzare-architettura-sito/", "pt": "https://letscrawlit.com/pt/guias-pt/visualizar-arquitetura-site/", "de": "https://letscrawlit.com/de/ratgeber/website-architektur-visualisieren/"},
}

# warning code -> guide
ISSUE_GUIDE: dict[str, str] = {
    "server_error": "codigos-de-estado-http",
    "soft_404": "codigos-de-estado-http",
    "broken_resource": "codigos-de-estado-http",
    "broken_link": "encontrar-enlaces-rotos",
    "redirect_loop": "cadenas-de-redirecciones",
    "redirect_chain": "cadenas-de-redirecciones",
    "link_to_redirect": "cadenas-de-redirecciones",
    "meta_refresh_redirect": "cadenas-de-redirecciones",
    "missing_title": "title-seo",
    "title_too_long": "title-seo",
    "title_too_short": "title-seo",
    "title_too_wide": "title-seo",
    "multiple_titles": "title-seo",
    "duplicate_title": "titulos-meta-descriptions-duplicados",
    "duplicate_description": "titulos-meta-descriptions-duplicados",
    "missing_description": "meta-description",
    "description_too_long": "meta-description",
    "description_too_short": "meta-description",
    "missing_h1": "etiqueta-h1",
    "multiple_h1": "etiqueta-h1",
    "h1_too_long": "etiqueta-h1",
    "h2_too_long": "jerarquia-encabezados-h1-h2-h3",
    "heading_non_sequential": "jerarquia-encabezados-h1-h2-h3",
    "duplicate_content": "contenido-duplicado-seo",
    "near_duplicate": "contenido-duplicado-seo",
    "thin_content": "thin-content",
    "orphan_candidate": "paginas-huerfanas",
    "orphan_with_traffic": "paginas-huerfanas",
    "noindex_in_sitemap": "sitemap-xml",
    "non200_in_sitemap": "sitemap-xml",
    "canonicalised_in_sitemap": "sitemap-xml",
    "blocked_in_sitemap": "sitemap-xml",
    "multiple_canonicals": "etiqueta-canonical",
    "canonical_noindex_conflict": "etiqueta-canonical",
    "canonical_to_non200": "etiqueta-canonical",
    "canonical_to_noindex": "etiqueta-canonical",
    "canonical_blocked": "etiqueta-canonical",
    "canonical_chain": "etiqueta-canonical",
    "canonical_cross_domain": "etiqueta-canonical",
    "missing_canonical": "etiqueta-canonical",
    "robots_header_conflict": "meta-robots-noindex",
    "rendered_robots_conflict": "seo-javascript",
    "rendered_canonical_conflict": "seo-javascript",
    "rendered_title_changed": "seo-javascript",
    "js_dependent_content": "seo-javascript",
    "js_redirect": "seo-javascript",
    "js_click_navigation": "seo-javascript",
    "blocked_but_linked": "robots-txt",
    "nofollow_internal": "enlazado-interno",
    "non_descriptive_anchor": "enlazado-interno",
    "high_internal_outlinks": "enlazado-interno",
    "deep_page": "visualizar-arquitectura-web",
    "images_missing_alt": "texto-alternativo-imagenes",
    "invalid_jsonld": "datos-estructurados",
    "no_structured_data": "datos-estructurados",
    "schema_error": "datos-estructurados",
    "schema_warning": "datos-estructurados",
    "low_performance": "api-pagespeed-insights",
    "broken_external": "enlaces-salientes-seo",
    "high_external_outlinks": "enlaces-salientes-seo",
    "http_url": "contenido-mixto-https",
    "mixed_content": "contenido-mixto-https",
    "insecure_form": "contenido-mixto-https",
    "missing_hsts": "cabeceras-de-seguridad-http",
    "url_uppercase": "urls-amigables-seo",
    "url_underscore": "urls-amigables-seo",
    "url_non_ascii": "urls-amigables-seo",
    "url_parameters": "urls-amigables-seo",
    "url_too_long": "urls-amigables-seo",
    "url_multiple_slashes": "urls-amigables-seo",
    "hreflang_non200": "hreflang",
    "hreflang_no_return": "hreflang",
    "hreflang_no_self": "hreflang",
    "hreflang_invalid_code": "hreflang",
    "large_image": "optimizar-imagenes-seo",
    "legacy_image_format": "optimizar-imagenes-seo",
    "missing_viewport": "seo-movil",
    "amp_error": "amp-seo",
    "accessibility": "accesibilidad-web-seo",
    "spelling_errors": "revisar-ortografia-de-una-web",
    "local_nap_inconsistent": "nap-seo-local",
    "local_schema_phone_hidden": "nap-seo-local",
    "local_phone_variant": "nap-seo-local",
    "local_no_schema": "auditoria-seo-local",
    "local_schema_incomplete": "auditoria-seo-local",
    "local_no_phone": "auditoria-seo-local",
    "local_phone_not_clickable": "auditoria-seo-local",
    "local_no_contact_page": "auditoria-seo-local",
    "local_contact_not_linked": "auditoria-seo-local",
    "local_no_whatsapp": "auditoria-seo-local",
    "local_no_map": "auditoria-seo-local",
    "local_city_missing": "auditoria-seo-local",
}

# results tab -> guide
TAB_GUIDE: dict[str, str] = {
    "internal": "exportar-todas-las-urls-de-una-web",
    "external": "enlaces-salientes-seo",
    "security": "cabeceras-de-seguridad-http",
    "codes": "codigos-de-estado-http",
    "url": "urls-amigables-seo",
    "titles": "title-seo",
    "descriptions": "meta-description",
    "keywords": "meta-keywords",
    "h1": "etiqueta-h1",
    "h2": "jerarquia-encabezados-h1-h2-h3",
    "content": "contenido-duplicado-seo",
    "images": "optimizar-imagenes-seo",
    "canonicals": "etiqueta-canonical",
    "pagination": "paginacion-seo",
    "directives": "meta-robots-noindex",
    "hreflang": "hreflang",
    "javascript": "renderizado-javascript-seo",
    "links": "enlazado-interno",
    "structured": "datos-estructurados",
    "local": "auditoria-seo-local",
    "accessibility": "accesibilidad-web-seo",
    "amp": "amp-seo",
    "analytics": "search-console-y-auditoria-seo",
    "sitemaps": "sitemap-xml",
    "mobile": "seo-movil",
    "validation": "validacion-html-seo",
    "pdf": "seo-para-pdf",
    "ai": "ia-para-seo-on-page",
    "search": "buscar-texto-en-todas-las-paginas-de-una-web",
    "extract": "extraer-datos-de-una-web-sin-programar",
    "issues": "priorizar-errores-seo",
}


def _url(slug: str | None) -> str | None:
    return GUIDES_ES + slug + "/" if slug in TRANSLATIONS else None


def for_issue(code: str) -> str | None:
    return _url(ISSUE_GUIDE.get(code))


def for_tab(key: str) -> str | None:
    return _url(TAB_GUIDE.get(key))


_LINK = re.compile(r'https://letscrawlit\.com/(?:guias/(?:([a-z0-9-]+)/)?)?(?=["\'])')


def localize(html: str, lang: str) -> str:
    """Point links to letscrawlit.com (home, guide index, each guide) to the page in the interface language."""
    if lang not in HOME:
        return html

    def swap(m: re.Match) -> str:
        slug = m.group(1)
        if slug:
            return TRANSLATIONS.get(slug, {}).get(lang, m.group(0))
        return INDEX[lang] if m.group(0).endswith("/guias/") else HOME[lang]
    return _LINK.sub(swap, html)
