# LTS MASTER SOP: longs and Shorts (owner decisions, consolidated 1 Jan 2027 17:08)

This file is the single reference every builder, researcher and QA agent reads first. The owner has asked that these rules are never re-asked. If a rule here conflicts with an older note, this file wins until the owner changes it.

## 1. Footage mix (owner 1 Jan 2027, 17:02 and 17:08)
- Mix (changed by the owner on 2 Jan 2027 09:58 JKT, replaces 80/15/5): real moving footage at least 60% of the runtime (strict matches first, then related moving B-roll).
- Still images (photos and document stills, reported separately): up to 30%.
- Motion graphics: up to 10%, used as illustrations, timelines and specific explanations only.
- If moving footage cannot reach the mix, stop and report the shortfall with numbers; never pad with graphics. Report honestly: real moving %, photo-still seconds, document-still seconds, graphic seconds, true source count.
- Stills are used before graphics when footage runs short; graphics only where nothing real exists to show the sentence.

## 2. Allowed footage sources (approved long ago by the owner, restated 1 Jan 17:08; do not ask again)
TV broadcast, interviews, movie clips, other documentaries, news reports, hearings and court video, archival film, public domain, CC BY, CC0, licensed. Third-party excerpts are used as fair-use excerpts: short, transformed by narration, credited on screen and in the description; flag the claim risk per item in the rights log.
Limits that stay: only hosts that are reachable from the workspace (archive.org and similar); never download from YouTube; never bypass 401 or blocked hosts or use mirrors to get round a block; no web photos of public figures unless the owner supplied them; no burned-in third-party marks (crop or replace); FIFA-owned footage stays out (Maradona precedent). Colourising B&W archive footage is allowed and disclosed in the description.

## 3. Structure: mini-biography, 4 chapters (owner 1 Jan 16:55, "standard until I tell you")
Opening warning card, 4 chapter cards (5.0 s each), arc: origin, rise, the event, aftermath; refs card 5.0 s (single centred column, no grey credits paragraph), closing card (existing templates, unchanged; "DONT CHANGE ANY TEMPLATE UNLESS I TOLD YOU SO"). A famous or main figure pushes each story.

## 4. Longs
Length 8:00 to 9:00. Title "Name : Subtitle". Script about 950 to 1,050 words, facts taken only from sources read (unverified claims softened or marked for checking). 20 distinct sources where reachable. Narrator locked: Chatterbox Turbo Fraser clone, seed 7 (flock /tmp/tts.lock). Music SOP v3 (-16 LUFS +/-0.5, TP <= -1.5). Custom 1920x1080 thumbnail from tools/make_long_thumb.py. Description order: warning, summary, chapters, sources, credits, hashtags (10 max, #lakstruestory always), 5000 characters max. Quality: denoise, sharpen, levels, upscale where it helps; 480p colour accepted from the 1980s on.

## 5. Shorts (four per long)
Schedule per story: long 05:00 plus Short A 05:00 (YouTube and TikTok); Short B 08:00 (YouTube); Short C 23:00 (YouTube); Short D 01:00 next day (YouTube). No opening card, strongest line on frame 0, 30 s or less, 1080x1920, footer "A TRUE STORY" plus title, one voiced 3.4 s closing card, captions per the CAPTION STANDARD below (lowercase, all white, fixed position), -16 LUFS, TP <= -2.0, same title as the long, stills 3 s or less each, no burned-in third-party marks, description includes "Sources are credited in this description." and ends with #Shorts and #lakstruestory.

## 6. Process gates
Approval packages carry direct links to every asset. Every job is checked by the producer agent before the owner sees it. Nothing is uploaded, scheduled, moved or deleted without the owner's yes in chat. Upload method: private first, read Copyright results, schedule public only if clear; AI disclosure Yes, not made for kids, category Education.


## CAPTION STANDARD FOR SHORTS (owner, 2 Jan 2027 10:03; replaces the 09:58 draft; supersedes any earlier caption rule)
- LOWERCASE style all the way: the narration text as written in normal lower/sentence case (the current Apollo/Janet look), NEVER all caps, on every Short of every story.
- ALL WHITE, no yellow key words, no coloured words. White text with black outline, Poppins Bold.
- ONE fixed position: the caption block sits in the same place on every frame of every Short (first line at the same y just below the picture, about y=1400 on 1080x1920), same font size throughout. The position must never move with the number of lines (the old y=150-len(lines)*35 placement made it jump). Wrap at most two lines, growing downward only, never upward.
- Captions align with the spoken words (word timing from the voiced audio); the last caption is held to the closing card.
- Footer "A TRUE STORY" plus title unchanged (its own yellow/white styling is a template and stays).
- QA must check: same case, all white, same size, same position on every caption change (sample every caption).

## STORY-LEVEL RULE: KEY MOMENT CLIP (owner, 2 Jan 2027)
When a story has a famous key moment, the real clip of it must be in the video; a version without it is rejected. Show it as a short credited excerpt with claim risk flagged; where the frames would trigger age-restriction (for example nudity) blur or cut only those few frames and say so in the report.
