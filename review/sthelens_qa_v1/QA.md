# QA v1 - "Harry Truman : Mount St. Helens Eruption" (first QA, not yet seen by owner)

Checked: review/sthelens_long_v1 (1080p mp4, TITLE, DESCRIPTION, SHOT_LEDGER, NOTES, music_B preview, thumbnail), review/sthelens_shorts_v1 (shortA, shortB, mkshort.py, NOTES).
Method: ffprobe, full decode, ebur128 with true peak, blackdetect/frame grabs at card boundaries, contact sheets every 4 s (long) and 1.5 s (Shorts), faster-whisper transcript of the final mix (small.en) for sentence-to-picture timing, archive.org metadata queries. The long was sampled every 4 s, not frame by frame. No transcript timing was taken from the builder's ledger alone.

## VERDICT: FIX FIRST (not ready for the owner)
Technically clean and the story is strong (real Truman audio, real radio, Carter, ranger; 6 real-sound moments), but 5 blocking items: wrong chapter timestamps in the description, burned-in credit tags on two generic LOC stills, visual-match failures (generic or wrong-person pictures on named people), Shorts framing/caption style off the Lennon numbers, and a references card that lists a source that was apparently not used. Rights risk is the main business risk (see section 6).

## 1. Technical
| Item | Result |
|---|---|
| Long duration 483.5 s = 8:03.5, 1920x1080 30 fps, AAC 48k stereo; video and audio durations equal | PASS (inside 8:00-9:00) |
| Full decode, long / Short A / Short B | PASS, 0 errors |
| Long loudness | PASS: -16.0 LUFS, LRA 5.1, true peak -5.9 dBFS (builder had no TP reading; measured) |
| Short A | PASS: 24.5 s, 1080x1920, -16.0 LUFS, TP -1.8 dBFS |
| Short B | PASS: 26.83 s, 1080x1920, -16.1 LUFS, TP -1.6 dBFS (only 0.1 dB inside the -1.5 limit; lower the limiter ceiling to -2.0 on rebuild) |
| Opening card | PASS: 0 to 4.87 s (5.0 s with fade), contains the content warning (see 2) |
| Chapter cards | PASS: 5.03 s each, at 38.8, ~103, 259.7, 356.2 s |
| Closing card 473.5-478.5 s, references card 478.5-483.5 s | closing PASS (5.0 s). References card 5.0 s with 12 lines of ~11 px text: PASS on length rule, FAIL on readability. Rule says "may be longer if needed": give it 8-10 s (length stays under 9:00) and larger type |
| Real hook after opening card | PASS: Truman interview picture from 4.87 s. His voice already starts at 0.0 under the card ("that's my life"), which works |

## 2. Description, title, thumbnail
| Item | Result |
|---|---|
| Title "Harry Truman : Mount St. Helens Eruption", Title Case, "Name : Subtitle" | PASS |
| Order: warning, summary, chapters, sources, credits, hashtags | PASS |
| 8 hashtags, #lakstruestory present; length ~1.8k chars (<5000) | PASS |
| States Harry R. Truman is not the president | PASS |
| **Chapter timestamps** | **FAIL (blocking).** Description says 0:38 / 1:41 / 4:16 / 5:50 / 7:45. Cards in the file are at 0:39 / ~1:43 / 4:20 / 5:56 / 7:53 (closing). Last two are 6 s and 8 s off; YouTube chapters would land mid-shot. Narration after each card confirms the cards are right (ch3 line "At 8:32" at 4:23.9, ch4 "Within 15 minutes" at 6:01.3), so fix the description: 0:00 Opening, 0:39 The Man on the Lake, 1:43 The Mountain Wakes, 4:20 Sunday Morning, 5:56 What The Mountain Left, 7:53 Closing and references. (Re-measure after any re-cut.) |
| Content warning on opening card and in description (deaths in eruption, real disaster footage, no victims) | PASS. Card text is legible. "No victims are shown" holds on the 4 s sampling; spot-check the final cut before saying it |
| Credits truthful | PASS mostly: Kevin MacLeod "Heart of Nowhere" CC BY 4.0 with link; archive footage "no licence is claimed"; portrait "photographer and licence unknown" is honest but is itself a risk (used in video 11 s and thumbnail; the glass in it shows a Coca-Cola logo, minor). "Narration: Fraser voice (AI voice clone)" fine |
| Sources list vs actually used | **FAIL**, see 4: the description says USFS film + KIMA + Keeper + KSPS + Huber; the on-screen references card additionally lists "NARA Eruption of Mount St. Helens, 1980 (Seattle and Portland TV stations)" (archive.org gov.archives.arc.13364, 1331 s) as a separate item, but the ledger uses only the USFS film. The USFS clip is the same file as NARA arc.13504 "This Place in Time" (1984; both 1378 s), not arc.13364. Listing a source not used is padding. Either use arc.13364 (recommended, CC0) or drop the line |
| Thumbnail (1920x1080, portrait, "A TRUE STORY / Harry Truman / He Refused To Leave") | PASS: readable, real portrait, no placeholder. "Harry Truman" alone could be read as the president; the portrait and title subtitle disambiguate |

## 3. Long: burned-in tags and logos
- **FAIL (blocking):** two LOC stills carry burned-in caption tags: 0:56-1:03 "Troopship at dock, about 1918. Illustration only; not the Tuscania. Library of Congress" and 1:04-1:11 "Prohibition raid, New York, 1920s. Illustration only. Library of Congress". Rule: no burned-in source/credit tags. They are also generic stand-ins (see 5).
- No third-party station bugs, tickers, lower-thirds or watermarks seen in the sampled footage (KIMA/KSPS/USFS/Keeper). Chapter and closing cards are our own.

## 4. Sources
Distinct real moving originators actually on screen: **5** (USDA Forest Service "Mount St. Helens" film [= NARA arc.13504 "This Place in Time", 1984], KIMA-TV via Blackhawk "Eruption! St. Helens Explodes" VHS, Otto Sieber "Keeper of the Fire", KSPS-TV "Life With St. Helens", James D. Huber 8 mm Colfax). Huber is only 3.5 s in the ledger. Stills/other: owner portrait (1), 2 LOC photos, Natural Earth map data. Reference-only entries (USGS, HistoryLink, Wikipedia, CBS, Scientific American) are research, not footage; do not count them as 20.
Target of 20 reachable sources: **not met and more were reachable.** An archive.org search for 1980-1985 St. Helens movies returns 16 items; at least these distinct ones are not used: NARA arc.13364 "Eruption of Mount St. Helens, 1980" (US Forest Service, TV-station footage, CC0), "Mount Saint Helens - A Week in the News" (Tapeset, Pacific Northwest TV news compilation, 1980-05-18), KCPQ and KOMO one-year-later programs (1981, retrospective only), Obremski 1981 8 mm, IMAX "La Erupcion", youtube-mirror PublicResourceOrg copies. Realistic gain: about 3 to 5 more distinct moving originators (13364, Week in the News, KOMO/KCPQ for the aftermath, Obremski), not 20. No evidence 20 exist for this story; do not pad. The builder claim "reference-only adds about 8 more" is not footage.
Never-reuse: not checked against ASSET_REGISTRY in this QA (producer to confirm; Spokane/Columbia/ash clips may overlap other disaster longs).

## 5. Visual-match audit (narration time from the final mix transcript; picture from contact sheets)
PASS (picture is the very thing said):
- 0-16 hook: Truman interview audio on his face. 16-27 "mountain lost 1,300 feet ... 57 died" over the real KIMA slide/plume. 27-32 "His name was Harry Truman ... innkeeper" on the owner portrait. 78-85 lodge, cabins aerial. 105-118 earthquake/steam and ash eruption (Keeper). 118-128 seismograph drum, crater aerial. 192-216 Truman and deputy at the lodge with real sound. 217-242 Truman porch audio (intelligible, ASR confirmed). 244-258 NatGeo/children trip and last plea (reasonable). 275-298 landslide, blown-down forest, steam aerial; real ham-radio audio over the eruption 299-322. 340-352 Spirit Lake with debris/logs. 361-374 ash column, dark horizon, Colfax ashfall. 376-388 bridge with debris, flooded valley, Columbia dredge. 406-421 Carter statement over aerial. 424-434 niece sentence on Truman's face. 434-447 snow-covered lodge, log-covered lake. 448-458 ranger on site pointing at where the lodge was (real sound).
FAIL / weak:
1. **A2-A3, 0:49-1:11 (blocking):** "his troopship was torpedoed off Ireland" and "smuggled liquor / hid from gangsters" are shown with a generic 1918 troopship photo (labelled "not the Tuscania") and a generic New York Prohibition raid photo. Generic b-roll, violates the visual-match SOP, plus burned-in tags (see 3). Replace with our own timeline graphic or the existing map, or drop the Prohibition clause (it is "by his own telling" anyway). Stills would then be about 3.5% (portrait only).
2. **B2, 2:07-2:44 (high):** "Among the people watching was David Johnston" at 127 s shows a woman in a helmet and sunglasses (2:12), then ~26 s of a near-static aerial plume under Johnston's own voice; Johnston himself appears only at about 2:44 (164 s) for the last 14 s of his speech. Viewer is told Johnston is the man and sees someone else. Cut so Johnston's on-camera shot comes first when he is named, or lead with a different Johnston picture. Also reduce the long near-static aerial hold (2:16-2:42).
3. **B3, 3:00-3:12 (medium):** red-zone is a 10.5 s text-only card repeating the narration. The builder says no footage exists; roadblock/deputy/closure-sign footage is in the same KIMA/USFS material (3:12 already shows a "No entry" style sign), so the graphic is not justified as the only picture. Use real roadblock footage or at least a red-zone map and shorten to about 6 s.
4. **A1/A2/A3 maps, 0:44-0:55, 1:12-1:18 (low):** US-map graphic for birth in West Virginia (10.5 s, near static) and Spirit Lake 1926. Justified (no real moving picture of 1896 or of 1926 exists), but the 10.5 s hold is long; shorten to about 6 s and show the family move once. Total graphics ~34 s (7.0%): acceptable once the red-zone card is shortened.
5. **A5, 1:28-1:40 (medium):** cats appear at ~88 s, roughly 10 s before "his cats, by one count sixteen" (~98 s); a smiling Truman is on screen while Edna's death is narrated. Re-time the cats to the cat line.
6. **C4, 5:24-5:36 (medium):** "Six miles north, at Coldwater Two, David Johnston was on watch ... Vancouver, Vancouver" is over generic mountain flank/crater footage. There is no Johnston or Coldwater picture. USGS public-domain photos of Johnston at Coldwater II and of the post exist (USGS/CVO library) and were not tried; at least add a map graphic showing the post six miles from the crater.
7. **D3, 6:28-6:44 (medium):** "Reid Blackburn ... Robert Landsburg shielded his film" is over generic aerial devastation and a helicopter (6:28 shows a helicopter during the shipping-channel line). No picture of either photographer. Use USGS photos (Blackburn's buried car and gear are USGS images) or a text card with names; do not keep generic aerial.
8. **C1, 4:24-4:35 (medium, builder flag confirmed):** the B&W KSPS clip of a tall plume over an intact cone is used for "At 8:32 ... the entire north face began to slide". The north-face slide is not visible in it and the date/event is unverified (could be an earlier eruptive episode). Replace with the color KIMA/USFS slide footage already used at 4:36, or verify the KSPS clip source caption.
9. **D1 detail (low):** "Yakima ... Spokane went black" shown with Colfax ashfall 8 mm; acceptable as eastern Washington ashfall but the place is not named on screen.
10. **Hook face (low):** the interview in the hook shows a man in a red cap; Truman wears a green cap everywhere else. The audio self-identifies ("a part of Truman"), so probably correct, but confirm the KIMA clip caption.
11. **Johnston ID:** builder flag stands; the on-camera man (blue beanie, snow) is named only by the USFS narration. Acceptable if that narration says so; ask the video-editor to note the USFS timestamp in the ledger.
Percentages (ledger plus clip block, my arithmetic): cards 30 s (6.2%), graphics ~33.5 s (6.9%), stills ~26 s (5.4%; portrait 11 s, two LOC 15 s), real moving ~394 s (81.5%). Strict (excluding the items above where the picture is generic or wrong, about 40-45 s) still about 72-74%: **PASS >=70% but only narrowly**. Stills 5.4% PASS (<=10%).
Real-sound moments: Truman hook, Johnston on camera, porch, ham radio eruption audio, Carter, ranger = 6: PASS (>=4). Note the ham-radio voices 4:59-5:22 are unattributed (not Johnston); narration right after names Johnston's own message, so wording is safe, but add "a ham radio operator" to avoid viewers assuming it is Johnston.

## 6. Facts and wording
PASS on: 57 dead; Truman 83 (b. 30 Oct 1896); Sunday 18 May 1980, 8:32 am, M5.1; summit lost ~1,300 ft; 230 sq mi blast; ~0.67 cu mi slide; M4.2 on 20 March and first eruption in over a century; red zone 30 April; Carter over-flight three days later; Columbia channel 40 to 14 ft; 27 bridges; ash to 80,000 ft; Johnston's "Vancouver, Vancouver, this is it" framed as "His last radio message was"; Johnston's remains never recovered; Reid Blackburn / Robert Landsburg. Pronunciation: "Reid" is correctly said "Reed" (the builder's flag is a false alarm; ASR "Reed" is right). Landsburg said "Landsburg" (ASR with a prompt confirmed), Toutle "Tootle" and Cowlitz "Cow-lits" are correct. Contested claims are framed as record: "by his own telling", "he said", "No one can say exactly how Harry Truman died", "remembered more".
To check:
- **Lodge debris depth:** script says "estimated hundred and fifty feet" (an unprompted ASR pass heard "250", with a vocabulary prompt it heard "hundred and fifty"; listen at 5:50) and the real ranger audio at 7:36 says the lodge is "down about 300 feet". The two numbers contradict inside the video. Either say "an estimated 150 to 300 feet" or cut the ranger's number.
- "Blast of at least 300 mph": defensible but USGS gives higher peak speeds; keep "at least".
- Memorial service "in Longview on 15 June", National Geographic helicopter on 14 May to schoolchildren in Oregon, Shirley Rosen quote: taken from the builder's research (HistoryLink/CBS); not independently verified in this QA. Producer to confirm the sources before publish.
- Description line "By his own telling, the mountain was his home and he would not leave it": fine.

## 7. Content ID / rights risk
Seconds on screen per ledger plus real-sound blocks (estimate): USFS/NARA film ~105 s + (public domain, CC0 label on NARA; low risk); KIMA via Blackhawk VHS ~72 s + hook 12 s + porch 25 s + Carter 12 s = ~120 s (commercial VHS distributor, 240p TV capture: **medium-high**, manual or automated claim likely; Blackhawk is a known claimant); Keeper of the Fire (1980 commercial documentary, Otto Sieber/Northwest Media) ~55 s + radio/other: **medium-high**; KSPS (PBS station) ~22 s: **medium**; Huber 8 mm 3.5 s (home movie, posted to archive.org with the family's consent per metadata): low. Net: roughly 200 s of third-party TV/documentary captures. A claim on a monetization-target channel can block revenue or trigger a strike dispute. Mitigations: (a) swap eruption and aftermath coverage to NARA arc.13364 (CC0) and USFS where possible; (b) keep KIMA only where Truman himself speaks (no substitute exists, commentary/documentary use), each clip short and with narration over; (c) get the owner's fair-use/waiver decision recorded for this video (owner said waivers approved on 29 Dec; confirm they cover this title); (d) do not schedule the video until a private upload shows no Content ID match.

## 8. Shorts (A 24.5 s, B 26.8 s; owner version: no opening card, hook at frame 0, footer, 3.4 s voiced closing)
| Item | A | B |
|---|---|---|
| Length <=30 s; 1080x1920 30 fps; decode clean | PASS | PASS |
| Hook at frame 0 | PASS: Truman's face with his real voice and caption "THAT'S MY LIFE." | PASS: "FIFTY-SEVEN PEOPLE DIED." over eruption |
| Same title as long, footer "A TRUE STORY" + title | PASS | PASS |
| Yellow key words | PASS | PASS |
| Closing 3.4 s card with voice "Watch the full video at our channel" (Fraser clone) | PASS: card and voice present; last-word level within about 2 dB of the first word (0.25 s windows). Whether the take is Chatterbox B (tts/out/SHORT_CL.wav) was not verifiable | PASS (same) |
| Loudness, true peak | PASS | PASS, tight (-1.6) |
| **Framing and font = Lennon numbers** | **FAIL:** picture is a 4:3 band (about y 400-1160) between blurred copies of the picture, not picture y0-1344 crop-to-fill with solid black below; caption bed is blurred picture, not black | same FAIL |
| **Captions: Poppins Bold 95.3 white, no outline, max 2 lines** | **FAIL:** built in PIL at 68 px with a 3 px black outline and up to 3 lines ("AT 8:32 ON SUNDAY MORNING, AN EARTHQUAKE STRUCK." takes 3) | same FAIL |
| Engagement / cliffhanger | Good: real Truman voice hook, Spirit Lake, "Harry Truman did not.", then the slide. Ends on the slide, then call to the long | Good "57 died" hook, old man told to leave, Johnston on watch, "Vancouver, Vancouver, this is it." Strong cliffhanger |
| Visual match | Mostly fine. 19-21 s "the entire north face began to slide" shows a man waving his arms (KIMA 264 s), not the slide. Fix: use the slide clip | **Medium:** "David Johnston was on watch, six miles north" shows the beanie man (OK if USFS narration identifies him), but "Vancouver, Vancouver, this is it" (19.6-23.4 s) plays over a calm aerial of the volcano with a small plume, before the eruption. Show the eruption or use the real ham-radio clip; and 13-19 s keeps the same speaking shot for 6 s |
| Other | Closing card text "Watch the full video / at our channel" only; no title/icon (the owner on 29 Dec suggested showing the title card before the closing narration; apply if that is the current direction) | same |
| Credit line | none; the real-audio Truman clip has no grey credit line. Add "Harry Truman, KIMA-TV 1980" style line only if the owner wants it on Shorts | Johnston clip same |
Also: B has a 0.4 s blank-caption gap at 1.9-2.3 s (fine) and uses the same eruption shot as the A hook family; different footage mix per owner rule is satisfied (A: Truman voice, B: radio/Johnston).

## 9. Music
Bed A "Heart of Nowhere" (Kevin MacLeod, CC BY 4.0), credit line correct, level fine under narration at -16 LUFS final. Bed B preview "Long Note Four" is provided for owner choice; owner said music is up to the team, so pick A unless a rights check on B differs. PASS.

## FIX LIST (priority order)
1. Rewrite description chapters to the real card times (0:39, ~1:43, 4:20, 5:56, 7:53); re-measure after the re-cut.
2. Remove the two burned-in LOC tags and replace both generic stills (troopship, Prohibition) with our own timeline graphic/map or drop the clauses.
3. B2: put Johnston on camera when he is named; trim the near-static 26 s aerial; re-time cats (A5).
4. Replace generic pictures for Johnston at Coldwater (C4) and the two photographers (D3) with USGS PD photos or a map/name card; drop the helicopter at the shipping-channel line.
5. Replace the B&W KSPS clip under "At 8:32 ... north face began to slide" or verify it.
6. Red-zone card: shorten to ~6 s and back it with real roadblock footage or a map.
7. Refs card: remove or actually use NARA arc.13364; lengthen to 8-10 s and enlarge text so it can be read.
8. Resolve 150 vs 300 ft contradiction (narration vs ranger).
9. Rights: replace KSPS/Keeper/KIMA eruption B-roll with NARA arc.13364/USFS CC0 where possible; private upload Content ID test before scheduling; record owner's waiver for this title.
10. Shorts A and B: rebuild to Lennon framing (picture y0-1344, black below), Poppins Bold 95.3 no outline, 2 lines max; fix A 19-21 s shot; B radio line over eruption or real radio audio; TP ceiling -2.0.
11. Add "ham radio operator" wording or on-screen note for the unattributed radio voices; confirm facts marked "to check" in section 6.

## Open points for the owner (after fixes)
- Slot: builder proposes Thu 14 Jan 2027 08:00 JKT (no other date checked here; owner earlier said they do not mind the Jack Ma date; this slot is not approved).
- Nothing is scheduled; title, hashtags, time need the owner's explicit yes.
