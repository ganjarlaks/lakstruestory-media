# Standard Shorts closing card (owner, 30 Dec 2026 13:58 JKT)
Owner supplied the card: ONE card holding the video title (white serif, 2 lines, short yellow underline), the LTS laurel logo and "Watch the full video at our channel", on black. Template screenshot: assets/templates/SHORTS_CLOSING_CARD_TEMPLATE_OWNER_2026-12-30.png.

Rule for all Shorts: content (hook on frame 0, no opening card, footer) -> this single closing card, 3.4 s, voiced line "Watch the full video at our channel", music bed continues. The separate silent 2.0 s title card is retired (it duplicated the title on this card). Total <= 30 s.
Code: tools/shorts_closing_card.py (closing_card(title, out_png)); same geometry as the Jack Ma v8 closing card (frame diff ~0.1 grey levels, codec noise only).
Rebuilt without the title card (cut-and-remux, audio and captions untouched): jackma_shorts_v9, sthelens_shorts_v4 (closing card replaced), maradona_shorts_v7 (closing card replaced).
