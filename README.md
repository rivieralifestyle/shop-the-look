# Shop the Look — link-in-bio shop (rebuilt 2026-11-30)

An influencer wears outfits, commenters ask where each piece is from, and
this site is the answer: the exact piece, linked to the listing that sells
it. Built for Ethan's Amazon Associates re-application, with one TikTok
Shop link where Amazon does not carry the piece.

Live: https://rivieralifestyle.github.io/shop-the-look/ — GitHub Pages,
served from the `gh-pages` branch of this repo (repo-first: deployments
come from the repository). The old Cloudflare Pages address still serves
the rejected November 26 version and is not used.

Model: Avery, for the TikTok account Curio Collective (@curio.collective3).
Look photos are generated images of Avery (face cropped out or hidden) and
are labeled as generated where they appear. Videos have music with text
overlay and no voice. Image workflow is the simple built-in generation
from the verified product photo plus an Avery reference, following the
Gen-Z Candid Formula (Golden Goose 04 — Video Prompts and Aesthetics).
No ComfyUI pipeline — that is for a different project.

## The rule that governs this site

The product in the photo must be the exact product linked. No
closest-match links, no Amazon search links presented as products, no
duplicate products sharing one link. If no exact listing exists, the
product is dropped — the knit was dropped on 2026-11-26 after hunts on
both Amazon and TikTok Shop found no exact listing.

## The ten products (all verified Nov 30, 2026)

| Product | Store | Price | Rating |
| --- | --- | --- | --- |
| Vans Sk8-Hi, Dark Gum Black | TikTok Shop (Vans official shop) | $56.00 | 4.6★ / 105 |
| FULLSOFT high-waisted leggings, 3-pack black | Amazon B083L9VBHQ | $21.24 | 4.3★ / 34,414 |
| VAFOLY cable-knit turtleneck dress, black | Amazon B0FK9WBMC1 | $39.99 | not verified |
| Trendy Queen oversized crew neck dress, grey | Amazon B0H6ZG48D2 | $43.99 | 1 rating |
| JewelryPalace 925 sterling silver bow ring | Amazon B06VVTF57X | $14.99 | 4.4★ / ~9,902 |
| essie nail polish, Blanc | Amazon B00GXVV07M | $10.00 | 4.4★ / ~4,718 |
| Trendy Queen oversized vegan leather jacket, black | Amazon B0CHBPHZ7J | $39.99 | 4.3★ / ~1,092 |
| ANRABESS ribbed fitted long-sleeve top, black | Amazon B0CYZTNNTR | $8.98 | 4.6★ / ~11,900 |
| BAGGU medium nylon crescent bag, black | Amazon B0DJB9QN25 | $56.00 | 4.8★ / ~1,485 |
| Amazon Essentials lace-up combat boots, black | Amazon B0D3XH88DS | $38.00 | 4.4★ / ~13,300 |

Three looks: Look 1 the night errand (jacket, top, leggings, boots, bag),
Look 2 the dress and the shoe (VAFOLY dress, leggings, high-tops, ring,
polish), Look 3 the grey one (Trendy Queen dress, leggings, high-tops,
bag, ring, polish). Capsule total $329.18.

The two dress photos are generated styling images, not photos of the
dresses — their pages link to the closest real dresses and say so plainly.
The shoe listing defaults to Black/White — the link must land on the Dark
Gum Black variant. The jacket and top listings must land on Black. The
BAGGU Amazon price must be confirmed as $56 at publish time.

## Files

- `gen.py` — the generator. Run `python3 gen.py`: writes index, 6
  collections, info, 10 product pages, 10 blog pages, blog index from one
  product list.
- `styles.css`, `site.js` — shared styling and behaviour (no cart, no
  newsletter; checkout happens on the listing per item).
- `assets/` — the product photos (real frames, listing photos, dress
  images, hand crops, generated look images). No meme-captioned frames,
  no wrong-shoe-variant frames.
- `blog-drafts/` — the ten published posts, in markdown, with sources
  (local only, not in the repo).

## Decisions still open (do not guess these)

1. Open pre-publish checks: (a) leggings listing photos — confirm no
   pocket seam on B083L9VBHQ; (b) ring link — confirm it lands on the
   1-Sterling Silver-Bow Ring variant, not a gold-plated one.
2. TikTok Shop affiliate: the shoe link earns commission only once the
   account is enrolled in TikTok Shop Affiliate (1,000 followers to
   self-apply; 5,000 is the exit from the 30-day pilot).

## Application sequence (once Ethan says go)

1. Apply to Amazon Associates listing this site's exact address
   (https://rivieralifestyle.github.io/shop-the-look/). Do NOT apply
   earlier — the 180-day clock starts on application.
2. Complete the tax interview and direct deposit.
3. Swap the site's plain Amazon links to tagged links via SiteStripe.
4. Post 1–2 TikTok videos a day pointing to link in bio; get 3 qualifying
   sales from real buyers (not his own orders) within 180 days.
