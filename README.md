# Shop the Look — link-in-bio shop (rebuilt 2026-11-26)

An influencer wears outfits, commenters ask where each piece is from, and
this site is the answer: the exact piece, linked to the listing that sells
it. Built for Ethan's Amazon Associates re-application, with one TikTok
Shop link where Amazon does not carry the piece.

Live: https://shop-the-look-elf.pages.dev/ — deployed from this repo via
Cloudflare Pages (repo-first: no direct uploads).

## The rule that governs this site

The product in the photo must be the exact product linked. No
closest-match links, no Amazon search links presented as products, no
duplicate products sharing one link. If no exact listing exists, the
product is dropped — the knit was dropped on 2026-11-26 after hunts on
both Amazon and TikTok Shop found no exact listing. Full audit + rules:
`REVAMP-BRIEF.md`.

## The six products (all verified Nov 26, 2026)

| Product | Store | Price | Rating |
| --- | --- | --- | --- |
| Vans Sk8-Hi, Dark Gum Black | TikTok Shop (Vans official shop) | $56.00 | 4.6★ / 105 |
| FULLSOFT high-waisted leggings, 3-pack black | Amazon B083L9VBHQ | $21.24 | 4.3★ / 34,414 |
| VAFOLY cable-knit turtleneck dress, black | Amazon B0FK9WBMC1 | $39.99 | not verified |
| Trendy Queen oversized crew neck dress, grey | Amazon B0H6ZG48D2 | $43.99 | 1 rating |
| JewelryPalace 925 sterling silver bow ring | Amazon B06VVTF57X | $14.99 | 4.4★ / ~9,902 |
| essie nail polish, Blanc | Amazon B00GXVV07M | $10.00 | 4.4★ / ~4,718 |

The two dress photos are generated styling images, not photos of the
dresses — their pages link to the closest real dresses and say so plainly.
The shoe listing defaults to Black/White — the link must land on the Dark
Gum Black variant.

## Files

- `gen.py` — the generator. Run `python3 gen.py`: writes index, 4
  collections, info, 6 product pages, 2 blog pages from one product list.
- `styles.css`, `site.js` — shared styling and behaviour (no cart, no
  newsletter; checkout happens on the listing per item).
- `assets/` — the six product photos (real frames + dress images + hand
  crops). No meme-captioned frames, no wrong-shoe-variant frames.
- `blog-drafts/` — the two published posts, in markdown, with sources.
- `REVAMP-BRIEF.md` — the 59-problem audit of the rejected version, the
  rules extracted from the Golden Goose playbooks, and the rebuild plan.

## Decisions still open (do not guess these)

1. Persona name / TikTok handle — not named here on purpose. The new
   faceless AI-girl account is separate from Avery (Army persona, different
   project); do not reuse Avery's name, face, or images for this site.
2. Open pre-publish checks: (a) leggings listing photos — confirm no
   pocket seam on B083L9VBHQ; (b) ring link — confirm it lands on the
   1-Sterling Silver-Bow Ring variant, not a gold-plated one.
3. TikTok Shop affiliate: the shoe link earns commission only once the
   account is enrolled in TikTok Shop Affiliate (1,000 followers to
   self-apply; 5,000 is the exit from the 30-day pilot).

## Application sequence (once Ethan says go)

1. Apply to Amazon Associates listing this site's exact address
   (https://shop-the-look-elf.pages.dev/). Do NOT apply earlier — the
   180-day clock starts on application.
2. Complete the tax interview and direct deposit.
3. Swap the site's plain Amazon links to tagged links via SiteStripe.
4. Post 1–2 TikTok videos a day pointing to link in bio; get 3 qualifying
   sales from real buyers (not his own orders) within 180 days.
