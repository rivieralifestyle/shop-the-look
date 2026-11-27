# Shop the Look — Revamp Brief

**Date:** Nov 26, 2026 (evening)
**Live site:** https://shop-the-look-elf.pages.dev/ (deployment 2b2d52c8)
**Verdict:** The site is not a real shop. The photos do not match the links, the catalogue is padded from 7 products to 10, the commerce is theatre (fake badges, fake newsletter, a cart with no checkout, sizes that do not exist), and the content references a video that is not on the site. Rebuild from the rules below. Nothing ships with a known mismatch in it.

---

## 1. The rules (Golden Goose playbooks — what actually transfers to Amazon)

Read from Playbook 01 and Playbook 02 in full. Folders 02 — Tips and Tricks and 03 — Product Research are **empty** — no logging discipline exists yet for this project.

- **Rule 7 — the product in the photo must be the exact product you link.** Both playbooks build everything from a screenshot of the *actual* product, with the product name pasted in and the product image as the generation reference. There is no "closest match" step anywhere. Linking a different variant as the pictured item breaks the core rule: the exact product does the selling.
- **Rule 8 — the aesthetic must match the product.** Fall shoe, fall leaves. This is the one rule the current site follows.
- **Rules 1–5 — product selection filters (TikTok Shop only, do not transfer literally).** Playbook 02: ad spend bare minimum $1,000 in the last 7 days, growth at least 100, creators maximum 200, sort by spend highest to lowest, take the top 10. Amazon has no brand-ad-spend engine pushing your link, so these numbers cannot be checked on Amazon. The transferable version: pick products with proven demand — in stock, buyable (featured offers exist), real ratings/reviews, correct colour/size variant.
- **Rule 9/10 — one video per product, basic and replicable.** 10 short basic videos a day, one per product. The current site has long written blog posts and a static catalogue with no video-per-product engine — the mechanism the playbooks say does the work is absent.
- **Rule 13 — do not fully automate with AI** (Playbook 02 reverses Playbook 01). Full AI automation gets accounts banned; hire a human virtual assistant at $5/hour via Magic, not Upwork. A VA runs 5–7 accounts.
- **Rule 17 — log every pick in the folder, never only in chat.** Each product logged in 03 — Product Research with its graph, commission, and ad spend; posts and results in 05 — Accounts, Posting and Results; flaw fixes in 02 — Tips and Tricks.
- **Correction:** Playbook 02 says 5,000 followers to qualify for TikTok Shop Affiliate. The official policy (checked Nov 25) says 1,000 followers is the entry to self-apply; 5,000 is the exit from the 30-day pilot.

## 2. The problems — full audit (59)

### Home
1. Hero image has a TikTok caption baked in: "For that price?? 😍🖤" across the middle. The store's hero is a meme screenshot, not a product photo. Same image is the Noelle product photo.
2. "Best sellers" heading with BEST SELLER / NEW badges. Nothing has ever sold — no Associates account, no orders, no reviews. Badges are invented.
3. "7 pieces. 10 looks. 30+ outfits." is padding, not math. 7 distinct items, 3 listed twice. No outfit combinations are shown anywhere, so "30+ outfits" is invented. "Every top works with every bottom" is vacuous — one top, one bottom, each listed twice.
4. "View all" under Best sellers links to shoes.html, not a full collection.
5. "Saved to the board" tile "Fall capsule wardrobe" links to shoes.html — a capsule board landing on two shoe listings.
6. No prices on the home grid. All 10 cards say "Shop on Amazon →" with no price. Only 2 of 10 products anywhere show a price.
7. "Sign up and save" newsletter is fake. The form shows "Thanks — you are on the list" but stores nothing (front-end only, confirmed in site.js). It promises "the pieces she wears before they sell out" while collecting nothing.
8. No social presence. Footer and nav drawer say "Instagram · TikTok" as dead text, not links. No handle, no name, no face, no contact email. Only contact method is "ask in the video comments" on a video that is not on the site.

### Shoes / Tops / Bottoms categories
9. Two listings for the same shoe. Noelle and Sloane are the same black high-tops, both linking to the identical Amazon listing (B0FLN3527H), differentiated only by photo crop, name, and occasion tag.
10. "Sizes S / M / L" on shoes. Shoes are sold in US shoe sizes, not S/M/L — on cards, product pages, size picker, and cart ("Size M").
11. Two listings for the same sweater. Aria and Ella are the same oversized distressed knit, same Amazon link (B0DGWW2NHG), same $54.99, different frames of the same shoot.
12. Two listings for the same leggings. Lena and Freya are the same black leggings, same Amazon link (B09XMT5Q82), different frames.

### Dresses category
13. The two dresses are from a different shoot than the rest of the capsule. Knit/leggings/shoe photos are video frames of one person on one wet street; both dress photos are AI-generated images with different lighting, a different street, and visible blonde hair at the top of the Mira shot. The "one capsule, one day" story breaks on sight.

### All product pages (template-wide)
14. 10 products are really 7. Noelle/Sloane, Aria/Ella, Lena/Freya are duplicated pairs sharing one Amazon link each. Catalogue padded by 43%.
15. "Frequently bought together" recommends the product's own twin. Every rail shows the first four other products in list order, so Noelle's rail includes Sloane and Aria's includes Ella. No purchase data — the label is fabricated.
16. "True to size / Fitted / Modeled in size Small" on every product, including shoes, ring, and nail polish. Nonsense for a ring ("modeled in size Small") and for polish.
17. "Shipped by Amazon · Easy returns" on every product, unverified. The linked listings are third-party sellers (Vans work-shoe listing, Aelfric Eden, FULLSOFT, VAFOLY, PINKPIN). Nothing verifies Fulfilled-by-Amazon status for any of them.
18. Size selection is theatre. Size buttons and "Add to cart" force a size pick, but the Amazon link carries no size — the selection goes nowhere. The cart is a localStorage toy with no checkout; the drawer only offers "Continue shopping."
19. "Ask a question" accordion is a dead end. "Ask in the comments on the video" — no video and no TikTok handle anywhere on the site.

### Noelle shoes
20. Photo shoe is not the linked shoe. Photo: classic canvas Vans Sk8-Hi (black canvas, white sidestripe, gum sole). Link (B0FLN3527H): "Sk8-Hi Made for the Makers Slip Resistant Shoe – Series III" — a suede work shoe with a slip-resistant outsole. The fine print admits it is the work version; the visitor still cannot buy the shoe in the photo.
21. No price. "Price shown on Amazon" — no price was ever verified for this listing.
22. The shoes change between photos across the site. Hero/v2 frames show the classic Sk8-Hi (no white midsole); v3 frames on Aria, Ella, Freya, and Lena pages show a visibly different shoe with a thick white midsole band and a round white ankle logo patch; the Charlotte photo shows the same shoe with black laces instead of white. The site sells all of these as one product.

### Sloane shoes
23. The "gum-sole close-up" is not one. Main photo (frame-v2-3s.jpg) is a dark, distant shot where one shoe is half-hidden behind a leaf pile and the gum sole is barely visible.
24. Same wrong-variant link, no price, S/M/L sizing as Noelle.

### Aria knit
25. Photo knit is not the linked knit. Photo: fine ribbed knit with frayed/distressed holes and tears. Link (B0DGWW2NHG): Aelfric Eden "90s Vintage Cable Knit" — chunky cable knit with a diamond/braided pattern. Different knit pattern entirely: ribbed-and-ripped vs cable. The mismatch is the whole garment, not just the hem.
26. The linked ASIN may default to red. The crawled listing snippet shows "Color: Red" selected; the black colourway of this sweater is tracked under different ASINs (B0BJTX8M7F, B0BJTZ52SY). A visitor may land on a red sweater.
27. $54.99 rests on third-party snippets, not the live Amazon page. Trackers show the same sweater selling as low as $38.49. "Price checked Nov 26, 2026" overstates how verified it is.

### Ella knit
28. Same knit mismatch and same link/price as Aria, for the same sweater photographed from behind. Two product pages, one garment, one wrong link.

### Lena leggings
29. The linked leggings listing may be unbuyable. The Amazon crawl for the exact listing (B09XMT5Q82, Black 2 Pack, Large-X-Large) shows "Price: No featured offers available" — no buy box.
30. Wrong size scheme. Site says "Sizes S / M / L"; the listing sells S-M, L-XL, 2XL-3XL. The S/M/L picker does not exist on the listing.
31. Gallery cross-contamination. Second gallery photo (look-back.jpg) shows the white-midsole variant of the shoe, not the classic shoe in the main photo — one product page shows two different shoes.

### Freya leggings
32. Same leggings, same possibly-dead link, same wrong sizes as Lena.
33. The main photo is a buttocks-forward rear shot. Framed on the seat, not the garment. Reads as body-focused, not product-focused — and the copy leans into it ("the back view is the one you actually see") rather than fixing it.

### Mira dress
34. Gallery shows the wrong colour. Colour swatch is BLACK, but gallery photo 2 is dress-2.webp — the charcoal/grey dress, a different product.
35. The photo is AI-generated, not a photo of the dress. The dress was never photographed on the person in the capsule; blog and PDP copy present it as "the dress from the photos" and "worn here," which it is not.
36. Turtleneck mismatch (flagged, unverifiable from the photo). The linked VAFOLY listing is a turtleneck; the photo is shot from behind and shows no turtleneck. The listing contradicts its own length (title says midi, details say mini).

### Charlotte dress
37. The link is an Amazon search, not a product. It opens a search for "oversized mock neck knit sweater dress women grey" — but the photo dress is a crewneck, not a mock neck. The search returns mock-neck dresses that do not look like the photo.
38. Gallery shows the wrong colour again. Gallery photo 2 is the black Mira dress on a page selling CHARCOAL.
39. The ring changes colour in this photo. The bow ring in dress-2.webp reads gold; the site sells it as SILVER and the hero photo shows it silver. Same "outfit," different metal.
40. No price, no real listing. The least real product on the site.

### Bella ring
41. The product photo barely shows the product. Main image (accessory-ring.jpg) is a blurry 400×400 crop that is mostly leggings; the ring is a few pixels wide in the top-left corner. A visitor cannot see what they are buying.
42. The linked ring is gold-plated with pink stones; the site sells it as silver. PINKPIN (B0D33BPPLB) is "18K Gold Plated S925 Sterling Silver" and its description emphasizes "the versatile pink color" / pink cubic zirconia. Site swatch says SILVER. The default variant a visitor lands on is the pink/gold one.
43. "Size ONE SIZE" is wrong. The listing is a fixed ring size (size 5 on the crawled variant; others 6, 7, 8). No one-size option exists.
44. "Content + Care: Alloy — keep dry" contradicts the listing, which claims S925 sterling silver. The site's own copy disagrees with the product it links to.
45. Gallery photo 2 is the wrong product (the nails crop).

### Ivy polish
46. The product photo barely shows the product. Main image (accessory-nails.jpg) is a blurry 420×420 crop that is mostly leggings; the white nails are a tiny sliver at the top-left edge.
47. The link is an Amazon search, not a product. It opens a search for "essie Blanc nail polish" because the ASIN (B00GXVV07M) was never corroborated. The visitor has to find the right shade themselves.
48. "Size ONE SIZE" and "Size + Fit: One size" on nail polish. Polish has no size. Template junk.
49. Gallery photo 2 is the wrong product (the ring crop).
50. The blog's claim about the ring contradicts the polish. Blog post 3 says the ring is "the cheapest thing I'm wearing" and "cost less than lunch" — but the site shows no price for the ring, and the polish (roughly $9–10) is cheaper than the ring ($12.99). The claim is unverifiable on the site and wrong on the numbers.

### Blog — gum sole post
51. The post references a video that is not on the site. "The first comment on the video…" / "I shot that video standing on wet pavement…" — no video, no TikTok link, no comments anywhere. The reader cannot see the thing the whole post is about.
52. The "ealry" typo aside points at nothing. "The first video says 'ealry.' I know." The typo frame was removed from the site; the hero image says "For that price??" with no typo. The joke lands on something the reader cannot see.
53. The post's hero image is the meme-captioned frame (look-01-frame-price.jpg).

### Blog — one knit post
54. "Way two: as a dress" describes a look with no photo. The knit worn on its own with black tights "is a dress" — the site has no photo of the knit worn as a dress. The only dress photos are the two AI-generated cable-knit dresses, a different garment.
55. The capsule math in the post does not describe this capsule. It cites "three bottoms, five tops, four layering pieces — twelve pieces, sixty combinations" for a hypothetical capsule; this capsule has one top and one bottom, each listed twice. The "ten looks" framing is the duplicate listings, not ten looks.

### Blog — cheapest pieces post
56. The post's central claim cannot be checked and is wrong on price (see #50). It also says "the ring is second, ahead of the sweater" in comments — there are no comments anywhere on the site, so the ranking is asserted, not shown.

### Info page
57. The page contradicts the product pages. "This is the answer — the exact piece, in the category where you would actually look for it" and the footer disclosure "Most links go straight to the Amazon listing for that piece." In reality 2 of 10 links are searches, and of the 8 direct links the shoes (wrong variant), the knit (wrong knit, possibly wrong default colour), the ring (wrong finish), and the leggings (possibly no offers) are not the piece in the photo. At most half the links are arguably the pictured item.
58. "Most Amazon fashion items can be returned within 30 days" is invented reassurance, not a checked fact for these listings — the same paragraph admits returns "follow the return policy of the Amazon listing you buy from."

### Reference-site rules not followed (topsfordays)
59. The reference site's trust mechanics are all missing: no struck-through list price + sale price + "Save $X" badge on any card, no star ratings or review counts anywhere (the CSS has a `.stars` class that nothing renders), no real size options, no free-shipping threshold, no sold-out states. The site copied the look (white background, black text, tracked caps, portrait cards) but none of the commerce signals that make the reference feel like a real store.

## 3. Ranked top 5 worst problems

1. **The photos do not match the links — on the hero product most of all.** Photo shoe is a classic canvas Sk8-Hi; link is a suede slip-resistant work shoe. Photo knit is ribbed-and-ripped; link is a chunky cable knit (and may default to red). Photo ring is silver; link is gold-plated with pink stones. The shoes visibly change between frames.
2. **10 products are 7, and the site knows it.** Three duplicated pairs with identical Amazon links, "Frequently bought together" rails recommending each product's own twin, and a "30+ outfits" claim built on the duplicates.
3. **The hero and main product photo is a meme screenshot.** "For that price?? 😍🖤" baked into the image, used as homepage hero and Noelle product photo.
4. **Sizes are wrong everywhere and the cart is a dead end.** Shoes in S/M/L, ring "ONE SIZE" (listing is size 5), polish "ONE SIZE," "Modeled in size Small" on a ring and a polish bottle, a size picker that feeds nothing, a cart with no checkout.
5. **The store looks fake.** No prices on 8 of 10 products, no reviews, invented NEW/BEST SELLER badges, a newsletter that stores nothing, dead social links, no name, no contact, and PDP galleries showing the wrong colour/product.

## 4. The rebuild plan

1. **Catalogue: 7 real products, not 10.** Collapse the three duplicate pairs into one product each (one shoe, one knit, one leggings). Remove NEW/BEST SELLER badges. Remove "30+ outfits" and the capsule-math claims; replace with the honest combinations actually shown.
2. **Exact-match links only — or the product does not ship.** For each of the 7, verify the exact Amazon listing for the exact item in the photo (same model, same colour, same variant, featured offers present, buyable). If the exact item cannot be verified on Amazon, it is dropped from the shop — no closest-match links, no search links presented as products, no caveat notes. The research will decide which of the 7 survive; the two dresses (AI-generated images, never photographed) are the most likely drops.
3. **Kill the fake commerce.** Remove the cart entirely (checkout is on Amazon; a localStorage cart with no checkout is theatre). Remove size pickers where sizes do not exist (ring, polish); shoe sizes become real US sizes. Remove "Frequently bought together" (no purchase data) — replace with an honestly labelled "Complete the look" editorial pairing. Remove "Shipped by Amazon · Easy returns" unless Fulfilled-by-Amazon is verified per listing. Remove "Modeled in size Small" template text. Remove the newsletter until it is wired to a real list. Remove dead Instagram/TikTok text until a real handle exists.
4. **Photos: one shoe, one story.** Hero must be a clean frame with no baked-in caption. Galleries show only the product on that page (no wrong-colour second photos, no wrong-product crops). The white-midsole shoe variant frames are not mixed with the classic shoe — one shoe, only its frames. Ring and nails crops must actually show the product, or those products are dropped.
5. **Blogs rewritten to match reality.** Posts must not reference a video that is not on the site — either the actual TikTok video is linked/embedded, or the references are cut. Fix the "cheapest thing" claim against verified prices. Fix the capsule math. Cut the "ealry" aside unless the typo frame is visible.
6. **Trust signals from the reference, done for real.** Verified prices on cards where verified, real star ratings and review counts from the listings, struck-through list price where a real sale price exists, real size options, free-shipping line only where the listing supports it.
7. **Log every pick (Rule 17).** Each surviving product logged in Golden Goose 03 — Product Research with ASIN, price, rating, offers status, and why it matches the photo. The mismatch lesson written into 02 — Tips and Tricks.

## 5. The deployment blocker — read this before the rebuild starts

**The rebuild will NOT be deployed by direct upload.** Ethan's standing rule (Nov 26, recorded in MEMORY.md): long-term correct, no shortcuts — repository first, then Cloudflare Pages connected to that repository, deployments from the repository, work through GitHub issues and pull requests. Do not direct-upload to work around a missing repository or a failed install — stop at the blocker, name it exactly, and wait for Ethan to fix the install.

**The blocker right now:** the Muse GitHub App install on the rivieralifestyle account. Ethan said "should be good" at 4:23 PM Nov 26, but the app still cannot see the account — creating a repo still returns 403 "Resource not accessible by integration." Until that install lands on the right account, no repository can be created and no repo-connected deployment can happen. The rebuild can be built and previewed locally, but going live waits on the install fix.

## 6. Decisions needed from Ethan

1. **The two dresses** (AI-generated images, never photographed on the person): drop them from the shop, or keep them in some other form?
2. **Products with no exact Amazon listing:** drop them from the shop, or keep the photo as a look only (not shoppable)?
3. **Site up or down while rebuilding?** The live site currently has fake badges, a fake newsletter, and mismatched links.
4. **Persona name + TikTok handle:** still unknown. The site needs a real name and handle for the bio, social links, and contact — without them the social text stays dead.
