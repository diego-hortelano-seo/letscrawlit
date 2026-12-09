"""Faults found by a consultant on a real site (WordPress + WPML, blog on HubSpot), checked by hand on the live pages."""
from app import insights
from app.analysis import analyze, is_tracking_redirect
from app.extract import parse_html
from app.urlutil import normalize, same_url

BASE = "https://example.com"
LONG = " ".join(["palabra"] * 120)


def _parse(body, head=""):
    return parse_html(f"<html lang='es'><head><title>Una página</title>{head}</head><body>{body}</body></html>",
                      BASE + "/p")


def _page(path, **kw):
    p = {"url": BASE + path, "status_code": 200, "content_type": "text/html", "title": f"Título suficientemente largo {path}",
         "meta_description": f"Descripción única {path}", "h1": [f"H1 {path}"], "canonical": BASE + path,
         "word_count": 300, "content_hash": f"hash{path}", "structured": {"jsonld_count": 1}}
    p.update(kw)
    return p


def test_h1_inside_page_builder_wrappers_is_found():
    # HubSpot: every module sits in «hs_cos_wrapper_widget» and the text of the H1 in a <span>
    hubspot = ("<div class='hs_cos_wrapper hs_cos_wrapper_widget hs_cos_wrapper_type_module'>"
               "<h1><span id='hs_cos_wrapper_name' class='hs_cos_wrapper hs_cos_wrapper_meta_field'>Cómo elegir</span></h1></div>")
    assert _parse(hubspot)["h1"] == ["Cómo elegir"]
    # Elementor: «elementor-widget elementor-widget-heading»
    elementor = ("<div class='elementor-element elementor-widget elementor-widget-heading'><div class='elementor-widget-container'>"
                 "<h1 class='elementor-heading-title'>Reformas en Gijón</h1></div></div>")
    assert _parse(elementor)["h1"] == ["Reformas en Gijón"]
    # real widgets of the frame are still left out
    assert _parse("<div class='cart-drawer'><h1>Tu carrito</h1></div><h1>Producto</h1>")["h1"] == ["Producto"]


def test_teaser_articles_are_not_the_content_of_the_page():
    teasers = "<section><article><h3>Entrada relacionada</h3><p>Resumen corto.</p></article></section>"
    one = _parse("<div class='post'><h1>Uno</h1><p>" + LONG + " primero</p></div>" + teasers)
    two = _parse("<div class='post'><h1>Dos</h1><p>" + LONG + " segundo distinto</p></div>" + teasers)
    assert one["content_hash"] != two["content_hash"]
    assert one["extra"]["content_area"].startswith("body")
    # a real article (most of the text) is still the content area
    post = _parse("<article><h1>Post</h1><p>" + LONG + "</p></article><footer>Pie</footer>")
    assert post["extra"]["content_area"] == "article"


def test_canonical_with_and_without_percent_encoding_is_the_same_url():
    assert same_url(BASE + "/cómo-elegir", BASE + "/c%C3%B3mo-elegir")
    assert same_url(BASE + "/c%c3%b3mo", BASE + "/c%C3%B3mo")
    assert not same_url(BASE + "/a", BASE + "/b") and not same_url(None, BASE + "/a")
    page = _page("/c%C3%B3mo-elegir", canonical=BASE + "/cómo-elegir", rendered=1,
                 rendered_canonical=BASE + "/c%C3%B3mo-elegir")
    codes = {i.code for i in analyze([page], [], [], (), BASE + "/c%C3%B3mo-elegir")}
    assert "rendered_canonical_conflict" not in codes and "canonicalised" not in codes


def test_cta_tracking_redirects_are_not_links_to_fix():
    cta = BASE + "/cs/c/?cta_guid=abc&signature=def&placement_guid=ghi"
    assert is_tracking_redirect(cta) and not is_tracking_redirect(BASE + "/blog/")
    pages = [_page("/"), _page("/cs/c/?cta_guid=abc&signature=def&placement_guid=ghi", status_code=307,
                               content_type=None, redirect_target="https://hubspot.example/landing")]
    links = [{"source_url": BASE + "/", "target_url": cta, "kind": "a", "internal": True, "nofollow": False}]
    issues = analyze(pages, links, [], (), BASE + "/")
    assert not any(i.code == "link_to_redirect" and i.url == cta for i in issues)


def test_redirects_do_not_count_as_pages_in_the_health_summary():
    pages = [{"url": f"{BASE}/p{i}", "content_type": "text/html", "status_code": 200} for i in range(3)]
    pages += [{"url": f"{BASE}/cs/c/?cta_guid={i}", "content_type": None, "status_code": 307} for i in range(20)]
    h = insights.health(pages, [], [], pages[0]["url"])
    assert h["urls"] == 3 and h["clean_urls"] == 3


def test_accented_urls_have_one_spelling():
    want = "https://example.com/c%C3%B3mo-elegir?q=ni%C3%B1o"
    for raw in ("https://example.com/cómo-elegir?q=niño",
                "https://example.com/c%c3%b3mo-elegir?q=ni%c3%b1o",
                "https://example.com/c%C3%B3mo-elegir?q=ni%C3%B1o"):
        assert normalize(raw) == want
    assert normalize("/cómo elegir", "https://example.com/") == "https://example.com/c%C3%B3mo%20elegir"
    assert normalize("https://example.com/a%2Fb?x=1&y=%7e") == "https://example.com/a%2Fb?x=1&y=%7E"
    assert normalize("https://example.com/100%-real") == "https://example.com/100%-real"
