KREATORS CLAN — BRAND KIT v1.0 / 2026

Open "Kreators Clan Brand Guidelines.html" in any browser (works offline,
single self-contained file).

EDITING
  Edit "Kreators Clan Brand Guidelines (Pure HTML).html" (links to assets/),
  then rebuild the self-contained copy:  python3 build-standalone.py

CLIENT PRESENTATION
  "Kreators Clan Brand Presentation.pdf"  23 landscape 16:9 slides of the
  brand book, for presenting to clients. Rebuild after editing the slides
  (presentation/deck.html) or the guidelines:
      python3 presentation/build-presentation.py
  The slides pull panels from the Pure HTML guidelines by line number
  ({{L start-end}} in deck.html), so check them if the guidelines change.

ASSETS (assets/)
  kc-halftone-ink.svg    Halftone dot accent (also -pink, -yellow).
                         Occasional, never default. Static work: subtle,
                         one small patch at ~15-25% opacity in a corner.
                         Main use is motion: the Halftone Mask transition.

BRAND CORE (section 00)
  Design language  Maximalist brutalism: maximal in colour, type and energy;
                   brutal (raw, visible grid, flat, hard shadows) in structure.
  Archetype        Everyman 70% (primary, "the Clan-mate") + Jester 30%
                   (secondary, "the Spark"). Mantra: ONE OF US. JUST LOUDER.
                   Never joke about money.

POSTER EFFECTS (section 04, "The Collage Kit") — every poster is built in
  4 layers: 1 Anchor (Archivo Black headline) · 2 Argument (ransom chips,
  Space Mono tags, stamp) · 3 Debris (torn-paper cutouts, tape, colour
  blocks, scribbles) · 4 Glue (one grain overlay, multiply, low opacity).
  Effects: torn paper, photocopy, halftone cutout, riso misprint, tape,
  ransom chips, stamp, scribble. Dose: torn paper + grain always, plus 2–3
  more. Not us: blackletter, occult engravings, sepia, AI-smoothed collage.

MOTION (section 09) — transitions are opaque brand graphics that mask the cut
  Signature: Halftone Mask, Package Drop, Burst. Accent: Sticker Slap, Paper
  Tear, Type Punch, Grid Snap. Quick: Flash Frame, Misprint, hard cut.
  Graphics stepped at 12fps ("on 2s"). Never dissolves, slides or blur.

CHARACTER CUTOUTS (section 05) — torn white paper edge, B&W on a flat brand
  colour block, tilted ±2–6°, hard ink shadow. Colour scrap only for the hero
  object (food/product/payout).

LOGO SVGs (assets/logos/) — pure vector, text outlined (no fonts needed),
transparent background. Use these for print, web and video.
  wordmark/kc-wordmark-{color,black,white}.svg   Horizontal wordmark
  stacked/kc-stacked-{color,black,white}.svg     Primary stacked logo
  stacked/kc-stacked-color-ondark.svg            Colour, white bursts, for dark bg/photos
                                                 (kc-stacked-color has ink bursts: light bg)
  mark/kc-mark-{color,black,white}.svg           Brand mark (3 stacked collab packages)
  mark/kc-mark-color-ondark.svg                  Colour, paper bursts, for dark bg
  app-icon/kc-app-icon.svg                       Mark on yellow rounded tile, 1024
  app-icon/kc-app-icon-maskable.svg              Full-bleed yellow square, no corners,
                                                 mark inside 80% safe circle (Android/PWA)
  app-icon/kc-favicon.ico                        Favicon, 16/32/48
  color = full colour · black = monochrome · white = reversed (dark bg)

  PNG exports of every logo sit next to the SVGs in png/ subfolders,
  transparent background, rendered from the SVGs:
  <lockup>/png/kc-<lockup>-<variant>-{1024,2048,4096}w.png   (width in px)
  app-icon/png/kc-app-icon-{1024,512,192,180,32,16}.png     (square, rounded tile)
  app-icon/png/kc-app-icon-maskable-{1024,512,192}.png      (maskable, purpose "maskable")

REFERENCE (assets/reference/) — internal only, not brand photography
  kc-reference-collab-packages.png  AI-generated (ChatGPT) concept image of
                                    the mark as real collab packages. For
                                    moodboards and briefing a real shoot;
                                    never publish it as a real photo.

PHOTOS (assets/photos/) — reference imagery for section 05 Photography
  Free under the Unsplash License (unsplash.com/license).
  kc-photo-gimbal.jpg    Sudhakar Chandra   unsplash.com/photos/TcoDBN8CUWA
  kc-photo-vlogger.jpg   Aejaz Memon        unsplash.com/photos/4Va7749L8TQ
  kc-photo-selfie.jpg    ling hua           unsplash.com/photos/cLCtjEogSV8
  kc-photo-food.jpg      Joyanto Joy        unsplash.com/photos/UpvqupPhPeY
  kc-photo-clan.jpg      Sanket Mishra      unsplash.com/photos/GcTyAog4f-I
  kc-photo-product.jpg   Nasim Keshmiri     unsplash.com/photos/rNVeliXw2ak

COLOURS
  Kreators Yellow  #FFD21C  RGB 255 210 28   CMYK 0 18 89 0
  Clan Pink        #FF3F86  RGB 255 63 134   CMYK 0 75 47 0
  Trust Blue       #1A73F5  RGB 26 115 245   CMYK 89 53 0 4
  Fresh Green      #00C875  RGB 0 200 117    CMYK 100 0 42 22
  Hustle Orange    #FF8A00  RGB 255 138 0    CMYK 0 46 100 0
  Paper            #F4F4F0  RGB 244 244 240  CMYK 0 0 2 4
  Ink Black        #111111  RGB 17 17 17     CMYK 0 0 0 93
  Alert Red        #FF3B30  RGB 255 59 48    CMYK 0 77 81 0    UI only: error fills,
                                                               delete buttons (ink text)
  Alert Red Deep   #C4161C  RGB 196 22 28    CMYK 0 89 86 23   UI only: error text and
                                                               borders on light bg
  Logo-only shades (#0045BB, #0F5FE0, #DC1258, #EC2C74, #EDB900, #D9A400 ...)
  are part of the logo artwork. Never use them in UI or layouts.

INTERFACE (section 10) — tokens for light + dark mode, buttons (default,
  hover, pressed, focus, disabled, destructive), inputs (default, focus,
  error, disabled). Focus ring: 3px Trust Blue, both modes. Radius 0.

SHIPPING IN AN APP
  Ship:  assets/logos/ (SVGs, icons incl. maskable, favicon), halftone SVGs.
  Never: assets/photos/ (Unsplash, reference only), assets/reference/
         (AI-made, internal), either Brand Guidelines HTML (~7 MB). Keep
         them out of public/ and app bundles.

TYPE
  Logo     Luckiest Guy (Astigmatic), stretched tall and condensed, outlined
           in the logo files. Logo only: never type the logo out, never
           use it for headlines or copy.
  Display  Archivo Black
  Body     Archivo (400–700)
  Utility  Space Mono (400/700)
  All free on Google Fonts.

MINIMUM SIZES
  Wordmark  96px digital / 35mm print
  Mark      28px digital / 8mm print
