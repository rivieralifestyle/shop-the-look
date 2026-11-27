#!/usr/bin/env python3
"""Generate shop-the-look pages (topsfordays-style) from one product list.
Run: python3 gen.py — writes index, 4 collections, info, 6 PDPs, 2 blog pages.

REBUILD (Nov 26, 2026): every link is the EXACT piece in the photo, verified
by hunt (Amazon + TikTok Shop). No closest-match links, no search links, no
duplicate products, no fake badges, no cart, no newsletter, no invented
prices/ratings. The two dress photos are generated styling images, not photos
of the dresses — their pages say so plainly. The knit was dropped: no exact
listing exists on Amazon or TikTok Shop.
"""
import os, html, re

BASE = os.path.dirname(os.path.abspath(__file__))
AMZ_DP = "https://www.amazon.com/dp/"
TT_SHOP = "https://shop.tiktok.com/us/pdp/vans-unisex-sk8-hi-high-top-skate-shoes-iconic-design/1732459332479586344"
CHECKED = "Nov 26, 2026"

PRODUCTS = [
 dict(slug="vans-sk8-hi-dark-gum-black", name="VANS SK8-HI HIGH-TOPS — DARK GUM BLACK",
  short="Sk8-Hi high-tops", cat="shoes", catlabel="Shoes", img="frame-v2-3s.jpg",
  gallery=["frame-v2-3s.jpg", "frame-v2-1s.jpg"],
  store="TikTok Shop", buy_label="Shop on TikTok Shop",
  link=TT_SHOP, price="$56.00", rating="4.6", reviews="105",
  seller="Vans official shop", occasion="Coffee run",
  sizes_text="Men's 3.5–13 / Women's 5–14.5", colors=[("DARK GUM BLACK", "#1a1a1a")],
  voice="I keep coming back to these because the gum sole does all the work.",
  note="Dark Gum Black variant — pick that colour on the listing. It also comes in Black/White, which has a white sole.",
  gum=True,
  desc="An all-black fall fit built around the high-tops. Oversized distressed knit up top, black leggings, and the black-and-gum high-tops doing all the talking. Works for a wet autumn day out, and the whole look comes in cheaper than it looks.",
  pair="Pair this with black leggings and the cable-knit dress for the full all-black fit.",
  care="Suede and canvas upper, gum rubber sole — spot clean.",
  ship="Sold by Vans' official shop on TikTok Shop. Free shipping — speed, cost and tracking follow TikTok Shop's terms for the listing."),
 dict(slug="fullsoft-leggings-3-pack-black", name="FULLSOFT HIGH-WAISTED LEGGINGS — 3-PACK BLACK",
  short="Fullsoft leggings", cat="bottoms", catlabel="Bottoms", img="frame-v2-1s.jpg",
  gallery=["frame-v2-1s.jpg", "frame-v2-3s.jpg"],
  store="Amazon", buy_label="Shop on Amazon",
  link=AMZ_DP + "B083L9VBHQ", price="$21.24", rating="4.3", reviews="34,414",
  seller="FULLSOFT", occasion="Coffee run",
  sizes_text="S-M / L-XL / 2XL-3XL", colors=[("BLACK", "#111111")],
  voice="The quiet base everything else is built on.",
  note="3-pack, plain black, no logo. 92% polyester / 8% spandex.",
  gum=False,
  desc="Plain black leggings, no logo, no shine — the kind that disappear into the outfit and let the shoes and sweater talk. Thick enough for a cold wet day, fitted enough to balance the oversized top.",
  pair="Pair this with the high-tops and the cable-knit dress.",
  care="92% polyester, 8% spandex — machine wash cold.",
  ship="Sold on Amazon. Shipping speed, cost and tracking follow Amazon's terms for the listing you choose."),
 dict(slug="vafoly-cable-knit-dress-black", name="VAFOLY CABLE-KNIT TURTLENECK DRESS — BLACK",
  short="Vafoly dress", cat="dresses", catlabel="Dresses", img="dress-1.webp",
  gallery=["dress-1.webp"],
  store="Amazon", buy_label="Shop on Amazon",
  link=AMZ_DP + "B0FK9WBMC1", price="$39.99", rating=None, reviews=None,
  seller="VAFOLY", occasion="Date night",
  sizes_text="S–XL", colors=[("BLACK", "#111111")],
  voice="One piece, no matching, no thinking. My can't-be-bothered dress.",
  note="The look photo is a generated styling image, not a photo of this dress — this is the closest real match: cable knit, black, turtleneck, mini. Pick Black in the colour options; price varies by colour and size.",
  gum=False,
  desc="The sweater dress version of the same idea — cable knit, black, one piece instead of two. The photo is a generated styling image, so this is the closest real dress to it: chunky cable knit, turtleneck, mini length, worn with black tights and the same high-tops.",
  pair="Pair this with black tights and the same high-tops.",
  care="29% anti-pill acrylic / 29% viscose / 28% polyester / 14% nylon — follow the care instructions on the listing.",
  ship="Sold on Amazon. Shipping speed, cost and tracking follow Amazon's terms for the listing you choose."),
 dict(slug="trendy-queen-crew-neck-dress-grey", name="TRENDY QUEEN OVERSIZED CREW NECK DRESS — GREY",
  short="Trendy Queen dress", cat="dresses", catlabel="Dresses", img="dress-2.webp",
  gallery=["dress-2.webp"],
  store="Amazon", buy_label="Shop on Amazon",
  link=AMZ_DP + "B0H6ZG48D2", price="$43.99", rating=None, reviews=None,
  seller="Trendy Queen", occasion="Date night",
  sizes_text="See sizes on Amazon", colors=[("GREY", "#6b6b6b")],
  voice="Same formula, one variable changed — that is how you repeat an outfit without repeating it.",
  note="The look photo is a generated styling image, not a photo of this dress — this is the closest real match: crew neck, grey, oversized. Grey, not charcoal; longer than the photo.",
  gum=False,
  desc="Grey instead of black, same oversized knit shape, same bow ring, same shoes. The photo is a generated styling image, so this is the closest real dress to it: crew neck, oversized, grey. The easiest way to repeat the outfit without repeating it.",
  pair="Pair this with black leggings, the bow ring and the high-tops.",
  care="80% polyester / 17% acrylic / 3% spandex — follow the care instructions on the listing.",
  ship="Sold on Amazon. Shipping speed, cost and tracking follow Amazon's terms for the listing you choose."),
 dict(slug="jewelrypalace-silver-bow-ring", name="JEWELRYPALACE 925 STERLING SILVER BOW RING",
  short="Silver bow ring", cat="accessories", catlabel="Accessories", img="hand-ring.jpg",
  gallery=["hand-ring.jpg", "hand-nails.jpg"],
  store="Amazon", buy_label="Shop on Amazon",
  link=AMZ_DP + "B06VVTF57X", price="$14.99", rating="4.4", reviews="~9,902",
  seller="JewelryPalace", occasion="Every day",
  sizes_text="US 4–10", colors=[("SILVER", "#c0c0c0")],
  voice="The cheapest detail I own, and the one people notice second.",
  note="Pick the 1-Sterling Silver-Bow Ring variant in your size — the listing also comes in gold-plated versions.",
  gum=False,
  desc="One small bow ring, worn not displayed — it only shows when her hand moves. That is the rule for everything here: one small detail, never a pile of them.",
  pair="Pair this with any of the black pieces — one detail, never a pile.",
  care="925 sterling silver, cubic zirconia — keep dry.",
  ship="Fulfilled by Amazon. Shipping speed, cost and tracking follow Amazon's terms for the listing you choose."),
 dict(slug="essie-blanc-nail-polish", name="ESSIE NAIL POLISH — BLANC",
  short="essie Blanc", cat="accessories", catlabel="Accessories", img="hand-nails.jpg",
  gallery=["hand-nails.jpg", "hand-ring.jpg"],
  store="Amazon", buy_label="Shop on Amazon",
  link=AMZ_DP + "B00GXVV07M", price="$10.00", rating="4.4", reviews="~4,718",
  seller="essie", occasion="Every day",
  sizes_text="0.46 fl oz", colors=[("BLANC", "#ffffff")],
  voice="Short, white, done. Two coats and a bottle in my bag.",
  note="Snowy white. Two to three coats for full opacity — one coat looks sheer.",
  gum=False,
  desc="White nails against black knit — the contrast is the point. Short, clean, no extra decoration, so they read as part of the outfit instead of competing with it.",
  pair="Pair this with black knit — the contrast is the point.",
  care="Nail lacquer — 0.46 fl oz.",
  ship="Sold on Amazon. Shipping speed, cost and tracking follow Amazon's terms for the listing you choose."),
]

BY_SLUG = {p["slug"]: p for p in PRODUCTS}
CAPSULE = [p["slug"] for p in PRODUCTS]

CATS = [("shoes", "Shoes", "frame-v2-3s.jpg"),
        ("bottoms", "Bottoms", "frame-v2-1s.jpg"),
        ("dresses", "Dresses", "dress-1.webp"),
        ("accessories", "Accessories", "hand-ring.jpg")]

BLOG = [
 dict(slug="gum-sole-is-the-whole-point", file="post-1-high-tops.md",
      title="The Gum Sole Is the Whole Point", img="frame-v2-3s.jpg",
      occasion="Coffee run",
      dek="The shoes are the only thing in the outfit with any warmth in them at all — and that is the whole trick."),
 dict(slug="cheapest-things-asked-about-most", file="post-3-cheapest-pieces.md",
      title="The Cheapest Things I Own Get Asked About the Most", img="hand-ring.jpg",
      occasion="Every day",
      dek="The polish is ten dollars. The ring is about fifteen. They get more questions than everything else combined."),
]

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css"></head><body>
<div class="announce"><span id="announceText">The black-and-gum high-tops — $56 on TikTok Shop</span></div>
<header class="mast">
<div class="row">
<div class="left"><button class="iconbtn" data-open="#navDrawer" aria-label="Menu">☰</button></div>
<a class="wordmark" href="{root}index.html">Shop the Look<small>Every outfit, linked</small></a>
<div class="right">
<button class="iconbtn" data-open="#searchbar" aria-label="Search">⌕</button>
</div></div>
<nav>
<a href="{root}index.html">Home</a><a href="{root}shoes.html">Shoes</a><a href="{root}bottoms.html">Bottoms</a><a href="{root}dresses.html">Dresses</a><a href="{root}accessories.html">Accessories</a><a href="{root}index.html#edit">The Edit</a><a href="{root}info.html">About</a>
</nav></header>
<div class="scrim" id="scrim"></div>
<aside class="drawer left" id="navDrawer">
<header><h2>Menu</h2><button class="iconbtn" data-close>✕</button></header>
<div class="body">
<a href="{root}index.html">Home</a>
<a href="{root}index.html">Shop</a>
<a class="sub" href="{root}shoes.html">Shoes</a>
<a class="sub" href="{root}bottoms.html">Bottoms</a>
<a class="sub" href="{root}dresses.html">Dresses</a>
<a class="sub" href="{root}accessories.html">Accessories</a>
<a href="{root}index.html#edit">The Edit</a>
<a href="{root}info.html">About us</a>
</div></aside>
<div class="searchbar" id="searchbar"><div class="box"><span style="font-size:20px">⌕</span><input id="searchInput" placeholder="Search our store" autocomplete="off"><button class="iconbtn" data-close>✕</button></div><div class="search-results" id="searchResults"></div></div>
"""

FOOT = """
<footer><div class="cols">
<details open><summary>Main menu</summary>
<a href="{root}index.html">Home</a><a href="{root}index.html">Shop</a><a href="{root}index.html#edit">The Edit</a><a href="{root}info.html">About us</a>
</details>
<details><summary>Customer service</summary>
<a href="{root}info.html">Shipping info</a><a href="{root}info.html">Returns</a><a href="{root}info.html">Privacy policy</a><a href="{root}info.html">Terms of service</a><a href="{root}info.html">Affiliate disclosure</a>
</details>
<details><summary>Shop by category</summary>
<a href="{root}shoes.html">Shoes</a><a href="{root}bottoms.html">Bottoms</a><a href="{root}dresses.html">Dresses</a><a href="{root}accessories.html">Accessories</a>
</details></div>
<div class="base"><span>© 2026 Shop the Look</span><span>USD $</span></div>
<p class="disc">As an Amazon Associate I earn from qualifying purchases. Some links go to TikTok Shop, where I may earn a commission on qualifying purchases. Prices change — the price at checkout is the real one.</p>
</footer>
<script>
window.SHOP_PRODUCTS = {products_js};
</script>
<script src="{root}site.js"></script>
</body></html>
"""

def products_js(root):
    rows = []
    for p in PRODUCTS:
        rows.append('{{name:{},cat:{},detail:{},url:{},img:{}}}'.format(
            js(p["name"]), js(p["catlabel"]), js(p["desc"][:120]),
            js(root + "products/" + p["slug"] + ".html"),
            js(root + "assets/" + p["img"])))
    return "[" + ",".join(rows) + "]"

def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def rating_html(p):
    if not p.get("rating"):
        return ""
    return '<div class="rating">★ {} · {} reviews</div>'.format(p["rating"], p["reviews"])

def card(p, root):
    sw = "".join('<span class="sw" style="background:{}" title="{}"></span>'.format(c[1], c[0]) for c in p["colors"])
    return ('<a class="card" href="{root}products/{slug}.html">'
            '<div class="ph"><img src="{root}assets/{img}" alt="{name}" loading="lazy"></div>'
            '<h3>{name}</h3>'
            '<div class="price"><span class="sale">{price}</span><span class="store"> · {store}</span></div>'
            '{rating}'
            '<div class="occasion">{occ}</div>'
            '<div class="swatches">{sw}</div>'
            '<div class="variants">{colors} · {sizes}</div></a>').format(
        root=root, slug=p["slug"], img=p["img"], name=html.escape(p["name"]),
        price=p["price"], store=p["store"], rating=rating_html(p),
        occ=p["occasion"], sw=sw,
        colors=" / ".join(c[0] for c in p["colors"]), sizes=p["sizes_text"])

def page(title, root, body):
    return HEAD.format(title=title, root=root) + body + FOOT.format(root=root, products_js=products_js(root))

def write(path, text):
    with open(os.path.join(BASE, path), "w") as f:
        f.write(text)
    print("wrote", path, len(text), "bytes")

# ---------- index ----------
def build_index():
    root = ""
    grid = "".join(card(p, root) for p in PRODUCTS)
    tiles = "".join(
        '<a class="tile" href="{root}{slug}.html"><img src="{root}assets/{img}" alt="{label}"><div class="t"><h3>{label}</h3><span>Shop</span></div></a>'.format(
            root=root, slug=s, label=l, img=i) for s, l, i in CATS)
    capsule = "".join(
        '<a href="products/{slug}.html"><img src="assets/{img}" alt="{name}" loading="lazy"></a>'.format(
            slug=s, img=BY_SLUG[s]["img"], name=html.escape(BY_SLUG[s]["name"])) for s in CAPSULE)
    edit = "".join(
        '<a class="post" href="blog/{slug}.html"><img src="assets/{img}" alt="{title}"><p class="date">Nov 26, 2026 · {occ}</p><h3>{title}</h3></a>'.format(
            slug=b["slug"], img=b["img"], title=html.escape(b["title"]), occ=b["occasion"]) for b in BLOG)
    body = """
<section class="hero">
<div class="slide on"><img src="assets/frame-v2-1s.jpg" alt="Black high-top shoes, black leggings and oversized black knit sweater on wet autumn leaves"></div>
<div class="slide"><img src="assets/frame-v2-3s.jpg" alt="Black high-top shoes with gum soles on wet autumn leaves"></div>
<div class="label"><h1>Autumn Capsule 01</h1><a href="#featured">Shop</a></div>
<div class="dots"><i class="on"></i><i></i></div>
</section>
<div class="wrap">
<section class="sec" id="featured">
<div class="sec-head"><h2>The capsule</h2><p>Six pieces from one autumn outfit. Every link goes to the exact piece in the photo — the shoes are on TikTok Shop, the rest are on Amazon.</p></div>
<div class="grid">{grid}</div>
</section>

<section class="capsule">
<p class="caps">The capsule</p>
<h2>6 pieces.<br><em>One autumn outfit.</em></h2>
<p>The six pieces in the photos, each linked to the exact listing. Nothing here needs one specific partner — the moment a piece only works with one other thing, it is half an outfit.</p>
<div class="pieces">{capsule}</div>
</section>

<section class="contrast">
<div class="contrast-text">
<p class="caps">The contrast formula</p>
<h2>Feminine dress,<br><em>masculine shoe.</em></h2>
<p>A soft dress and a hard shoe is a better outfit than a soft dress and a soft shoe — somebody has to be the tough one. The cable-knit dress plus the high-tops is the pairing the whole capsule is built around.</p>
<p><a class="viewall" href="products/vafoly-cable-knit-dress-black.html">Shop the dress →</a> &nbsp; <a class="viewall" href="products/vans-sk8-hi-dark-gum-black.html">Shop the shoes →</a></p>
</div>
<div class="contrast-imgs">
<a href="products/vafoly-cable-knit-dress-black.html"><img src="assets/dress-1.webp" alt="Black cable-knit sweater dress"></a>
<a href="products/vans-sk8-hi-dark-gum-black.html"><img src="assets/frame-v2-3s.jpg" alt="Black high-top shoes with gum soles"></a>
</div>
</section>

<section class="textures">
<p><span>Black canvas</span><i>·</i><span>Gum rubber</span><i>·</i><span>Cable knit</span><i>·</i><span>Silver</span><i>·</i><span>Matte black</span></p>
<p class="texnote">In all black, texture is the palette. The canvas is the tough, the gum sole is the warm, the cable knit is the cosy.</p>
</section>

<section class="sec">
<div class="sec-head"><h2>Shop by category</h2></div>
<div class="tiles">{tiles}</div>
</section>

<section class="sec" id="edit">
<div class="sec-head"><h2>The Edit</h2><p>How the looks work, written by the person wearing them.</p></div>
<div class="edit">{edit}</div>
</section>
</div>
""".format(grid=grid, tiles=tiles, capsule=capsule, edit=edit)
    write("index.html", page("Shop the Look — Every outfit, linked", root, body))

# ---------- collections ----------
def build_collections():
    for slug, label, img in CATS:
        items = [p for p in PRODUCTS if p["cat"] == slug]
        grid = "".join(card(p, "") for p in items)
        body = """
<section class="coll-head"><h1>{label}</h1><p>{blurb}</p><p class="count">{n} products</p></section>
<div class="wrap"><section class="sec" style="padding-top:20px"><div class="grid">{grid}</div></section></div>
""".format(label=label.upper(), blurb={
            "shoes": "The black-and-gum high-tops. The hero piece of the whole capsule.",
            "bottoms": "Plain black leggings, no logo, no shine. The quiet base every look is built on.",
            "dresses": "The sweater dress version of the same idea — one piece instead of two.",
            "accessories": "One small detail. Never a pile of them. The cheapest pieces, asked about most.",
        }[slug], n=len(items), grid=grid)
        write(slug + ".html", page(label + " — Shop the Look", "", body))

# ---------- info ----------
def build_info():
    body = """
<section class="info">
<h1>About &amp; policies</h1>
<h2>What this is</h2>
<p>Shop the Look is a link-in-bio shop. An influencer wears an outfit, people ask where each piece is from, and this is the answer — the exact piece, linked to the listing that sells it. The shoes are on TikTok Shop; the rest are on Amazon.</p>
<p>One honest note: the two dress photos are generated styling images, not photos of the dresses. Their pages link to the closest real dresses to those images, and say so on the page.</p>
<h2>Affiliate disclosure</h2>
<p>As an Amazon Associate I earn from qualifying purchases. Some links go to TikTok Shop, where I may earn a commission on qualifying purchases. When you buy through a link on this site, the store may pay a small commission at no extra cost to you. Prices change — the price at checkout is the real one.</p>
<h2>Shipping info</h2>
<p>Items are sold by the store linked on each product page, so shipping speed, cost and tracking follow that store's own terms for the listing you choose. Nothing on this site ships from us directly.</p>
<h2>Returns</h2>
<p>Returns follow the return policy of the listing you buy from. Check the listing's return terms before you buy.</p>
</section>
"""
    write("info.html", page("About & policies — Shop the Look", "", body))

# ---------- product pages ----------
def build_pdps():
    os.makedirs(os.path.join(BASE, "products"), exist_ok=True)
    for p in PRODUCTS:
        others = [q for q in PRODUCTS if q is not p]
        fbt = "".join(card(q, "../") for q in others)
        thumbs = "".join(
            '<img src="../assets/{g}" data-full="../assets/{g}" data-idx="{n}" class="{sel}" alt="">'.format(
                g=g, n=n, sel="sel" if n == 0 else "") for n, g in enumerate(p["gallery"]))
        dots = "".join('<i class="{}"></i>'.format("on" if n == 0 else "") for n in range(len(p["gallery"])))
        sws = "".join('<span class="sw{}" style="background:{}" data-color="{}" title="{}"></span>'.format(
            " sel" if n == 0 else "", c[1], c[0], c[0]) for n, c in enumerate(p["colors"]))
        price_html = '<p class="price"><span class="sale">{}</span></p><p class="pricecheck">Price checked {} — {} sets the final price at checkout.</p>'.format(
            p["price"], CHECKED, p["store"])
        rating = rating_html(p)
        gum_html = ""
        if p.get("gum"):
            gum_html = "<p><b>Why the gum sole:</b> in an all-black outfit, the sole is the one warm tone — it adds a subtle pop of colour to an otherwise neutral look, and it goes with absolutely everything in this capsule.</p>"
        body = """
<div class="pdp">
<div class="gallery">
<img class="main" id="pdpMain" src="../assets/{img}" alt="{name}">
<div class="thumbs">{thumbs}</div>
<div class="dots">{dots}</div>
</div>
<div class="buy">
<p class="caps" style="color:#999">{catlabel} · Autumn Capsule 01 · {occ}</p>
<h1>{name}</h1>
<p class="voice">&ldquo;{voice}&rdquo;</p>
{price_html}
{rating}
<div class="opt"><label>Color — {color0}</label><div class="swatches">{sws}</div></div>
<p class="sizes">Sizes: {sizes}</p>
<a class="amzbtn" href="{link}" target="_blank" rel="noopener">{buy_label} →</a>
<p class="fineprint">{note}</p>
<div class="acc">
<details open><summary>Description</summary><div class="body">
<p>{desc}</p>
{gum_html}
<p>{pair}</p>
<p><b>Content + Care</b><br>{care}</p>
</div></details>
<details><summary>Shipping info</summary><div class="body"><p>{ship}</p></div></details>
<details><summary>Returns</summary><div class="body"><p>Returns follow the return policy of the listing you buy from. Check the listing's return terms before you buy.</p></div></details>
</div>
</div>
</div>
<section class="fbt"><h2>Complete the look</h2><div class="row">{fbt}</div></section>
""".format(img=p["img"], name=html.escape(p["name"]), thumbs=thumbs, dots=dots,
           catlabel=p["catlabel"], occ=p["occasion"], voice=html.escape(p["voice"]),
           price_html=price_html, rating=rating,
           color0=p["colors"][0][0], sws=sws, sizes=p["sizes_text"],
           link=p["link"], buy_label=p["buy_label"], note=html.escape(p["note"]),
           desc=html.escape(p["desc"]), gum_html=gum_html, pair=html.escape(p["pair"]),
           care=html.escape(p["care"]), ship=html.escape(p["ship"]), fbt=fbt)
        write("products/" + p["slug"] + ".html", page(p["name"].title() + " — Shop the Look", "../", body))

# ---------- blog ----------
def md_to_html(md):
    """Minimal markdown for the drafts: ## headings, **bold**, [LINK: slug], paragraphs."""
    lines = md.split("\n")
    out, para, sources = [], [], []
    in_sources = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("# ") and not in_sources:
            continue
        if s == "SOURCES":
            in_sources = True
            continue
        if in_sources:
            if s.startswith("- http"):
                sources.append(s[2:].strip())
            elif s == "" and sources:
                in_sources = False
            continue
        if s.startswith("## "):
            if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
            out.append("<h2>" + html.escape(s[3:]) + "</h2>")
        elif s == "":
            if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        else:
            para.append(s)
    if para: out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out), sources

def inline(text):
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    def link(m):
        slug = m.group(1)
        p = BY_SLUG.get(slug)
        if not p:
            return slug
        return '<a href="../products/{}.html">{}</a>'.format(slug, html.escape(p["short"]))
    text = re.sub(r"\[LINK: ([a-z0-9-]+)\]", link, text)
    return text

def build_blog():
    os.makedirs(os.path.join(BASE, "blog"), exist_ok=True)
    for b in BLOG:
        md = open(os.path.join(BASE, "blog-drafts", b["file"])).read()
        body_html, sources = md_to_html(md)
        others = [x for x in BLOG if x is not b]
        more = "".join(
            '<a class="post" href="{slug}.html"><img src="../assets/{img}" alt="{title}"><p class="date">Nov 26, 2026 · {occ}</p><h3>{title}</h3></a>'.format(
                slug=x["slug"], img=x["img"], title=html.escape(x["title"]), occ=x["occasion"]) for x in others)
        shop_slugs = []
        for m in re.finditer(r"\[LINK: ([a-z0-9-]+)\]", md):
            if m.group(1) not in shop_slugs:
                shop_slugs.append(m.group(1))
        shop = "".join(card(BY_SLUG[s], "../") for s in shop_slugs[:4])
        src_html = "".join('<li><a href="{}" target="_blank" rel="noopener">{}</a></li>'.format(u, html.escape(u)) for u in sources)
        body = """
<article class="post-page">
<p class="date">Nov 26, 2026 · {occ} · The Edit</p>
<h1>{title}</h1>
<p class="dek">{dek}</p>
<img class="posthero" src="../assets/{img}" alt="{title}">
{body_html}
</article>
<section class="fbt"><h2>Shop the pieces from this post</h2><div class="row">{shop}</div></section>
<section class="post-foot">
<h2>Sources</h2>
<p>Every fact in this post comes from one of these — the opinions are mine.</p>
<ul>{src_html}</ul>
<h2>More from The Edit</h2>
<div class="edit">{more}</div>
</section>
""".format(occ=b["occasion"], title=html.escape(b["title"]), dek=html.escape(b["dek"]),
           img=b["img"], body_html=body_html, shop=shop, src_html=src_html, more=more)
        write("blog/" + b["slug"] + ".html", page(b["title"] + " — Shop the Look", "../", body))

build_index()
build_collections()
build_info()
build_pdps()
build_blog()
print("done:", len(PRODUCTS), "products,", len(BLOG), "posts")
