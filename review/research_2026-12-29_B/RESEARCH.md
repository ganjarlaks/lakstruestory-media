# Footage research B, 29 Dec 2026 (16 stories, new owner rules of 14:54)

Method: archive.org advancedsearch + metadata + HTTP range test (downloadable = 206), Wikimedia Commons category pages (HTML), US-government and other hosts reachability. No large downloads, nothing rendered. All percentages are ESTIMATES from metadata, not frame-level measurements. Nothing circumvented.

## Rules applied (owner 29 Dec 14:54)
Footage may be mixed with stills; short stories may use 4 chapters (semi-biography, main story as hook); 480p accepted if colour and 1980s or later (B&W pre-1980 keeps the existing SD-waiver logic). Open question for the owner/parent: does the 70% rule now count stills as "real", or only moving footage? Both numbers are given below. Visual-match SOP still applies per sentence.

## Access findings (important)
- archive.org TV News Archive (tvarchive/tvnews): access-restricted, 401/403. Not usable (confirmed again on dozens of items).
- archive.org "mirrortube", "youtube-*", "altcensored", "social-media-video" collections = YouTube mirrors: excluded by rule.
- archive.org free-text search is dominated by those, plus third-party recordings of broadcasts (DVD-25 full matches, MTV, NFL, NBA, UFC, PBS/History/NatGeo docs, vhsvault tapes): these download fine but are copyrighted broadcaster material uploaded by third parties: HIGH Content ID risk, origin not the rights holder. Not counted as clean sources.
- Wikimedia Commons: category/file PAGES load (200) and list many public-domain/CC videos and stills, BUT every media download from upload.wikimedia.org and Special:FilePath returns HTTP 429 from this machine (retested after 45 s). Logged, not bypassed. Until that clears, Commons videos/stills cannot be fetched here; re-test later (or owner supplies files).
- Reachable and useful: archive.org US-gov items (NARA, e.g. gov.archives.li.87-41), archive.org PD-mark newsreels, en.kremlin.ru (CC BY 4.0), archives.gov JFK pages, senate.gov, hsgac.senate.gov, oversight.house.gov, obamawhitehouse.archives.gov, flickr.com/whitehouse pages (stills), cia.gov Abbottabad release index, icty.org, pna.gov.ph.
- Blocked/unusable: fema.gov 403, fbi.gov/vault 403, state.gov 403, defense.gov 403, loc.gov JSON 403, dvidshub (JS only, 202), webtv.un.org 406, getty 403, malacanang.gov.ph no connection, Commons API 429, trumpwhitehouse.archives.gov videos 404.

## Ranking (best buildable first)
| # | Story | Verdict | Strict moving footage (est.) | Footage + stills of the real subject (est.) | Distinct clean sources (est.) | Main risk |
|---|---|---|---|---|---|---|
| 1 | Lee Harvey Oswald | GO if SD waiver (B&W 1963) and stills count | 50-60% | 85-90% | 14-18 | footage thin for Marines/USSR/Texas Theatre; NARA/PD only |
| 2 | Osama Bin Laden | MARGINAL | 20-30% | 65-75% | 12-16 | no raid footage exists; 9/11 and Afghan footage is mostly network/third-party |
| 3 | Benjamin Netanyahu | MARGINAL (poor visual match for trials) | 35-45% (mostly US-gov diplomatic clips) | 70% | 12-15 | clips show him as PM, not the trials; Commons 429 |
| 4 | Donald Trump (Butler) | MARGINAL/NO-GO | 20-30% | 60% | 10-14 | Butler news footage is Getty/AP/network; White House PD video may embed third-party clips |
| 5 | Mohammed bin Salman (Khashoggi) | NO-GO today | 10-20% (kremlin.ru CC BY clips) | 50% | 8-10 | no Khashoggi/consulate footage; Aspen/PBS items are copyrighted |
| 6 | Naomi Campbell | NO-GO | 15-25% | 45% | 8-10 | testimony/dinner unfilmed or restricted; she is a witness story |
| 7 | Timothy McVeigh | NO-GO | 10-20% | 55% | 8-10 | PBS/tabloid recordings only; FEMA/FBI hosts blocked |
| 8 | Sean Combs | NO-GO | 5-10% | 30% | 5-8 | no cameras in federal court; CNN/news restricted |
| 9 | Chris Brown | NO-GO | <10% | 25% | 4-6 | MTV/BET only |
| 10 | Zidane | NO-GO | 60% on paper (full-match recordings) but not usable | n/a | 5-7 | FIFA/broadcaster material, near-certain Content ID (Maradona long was blocked) |
| 11 | Sepp Blatter | NO-GO | 0-6% | 20% | <8 | restricted news; mirrors |
| 12 | Conor McGregor | NO-GO | 0-10% usable | 25% | <8 | UFC material is the claim magnet |
| 13 | Prince Andrew | NO-GO | 5-10% | 30% | <8 | only a Daily Mail clip with an unreliable PD mark, 1986 wedding recording (BBC/ITV) |
| 14 | Air Jordan 1 | NO-GO | <5% | 20% | <6 | NBA/Nike; only a 1990 CBS playoff recording |
| 15 | Rolando Mendoza | NO-GO | <10% | 20% | <6 | only History/NatGeo programme uploads; pna.gov.ph stills only |
| 16 | Imam Samudra | NO-GO | 10% | 25% | <6 | funeral clip (3.4 min, unknown origin), Turkish news compilation; 2 Commons stills |

## Per-story evidence

### 1. Lee Harvey Oswald (best candidate)
Downloadable (206) and clean:
- gov.archives.li.87-41, "Murder of Lee Harvey Oswald, 11/24/1963", NARA, CC0, 199 s, 400x304/320x240, B&W.
- UniversalNewsreelVolume36Release9611-24-1963, Universal, PD mark, 403 s, 640x360 (whole newsreel; only the Oswald/Ruby/funeral parts match).
- JFKExhibitNumberEight19630816, "Lee Harvey Oswald, New Orleans 1963", US Secret Service, PD mark, 101 s, 644x480 (leafleting).
- Community interviews (Allen City TV: Eamon Kennedy, General Walker; Hugh Aynesworth 184 s 640x480, no licence stated): check licence before use.
Not usable: Zapruder film (copyright, claim risk), Periscope Film items (burned-in overlay), TV news.
Stills: Commons "Lee Harvey Oswald" has about 29 stills (media currently 429); archives.gov Warren Commission pages reachable for exhibit images and documents.
Note: previous gate found 45-55% strict; with stills for the Marines, USSR/Minsk, Texas Theatre, Warren hearings and funeral the footage+stills share reaches about 85-90%. The only honest blocker for 70% is whether stills count. B&W, so it needs the existing SD waiver logic.
4-chapter outline (hook = Ruby shooting, 24 Nov 1963): 1) Hook: the basement shooting and what the record shows. 2) Drifter years: Marines, USSR, Minsk, return (stills, documents, graphics). 3) New Orleans and Dallas: leafleting film, Walker, Book Depository, arrest (Secret Service film, stills). 4) Aftermath: Warren Commission and House Select Committee findings (NARA documents, hearing stills), what remains contested.

### 2. Osama Bin Laden (marginal)
Real: no footage of the raid exists; Situation Room photo and White House stills (flickr.com/photos/whitehouse reachable); Obama announcement is a US-government work (obamawhitehouse.archives.gov page loads, video mostly embed; Commons copy blocked by 429); CIA Abbottabad document release index reachable (documents, no clean video found); archive.org "Strike on Caves and Bunkers" 2001 (12 s PD); Soviet-Afghan propaganda film (Periscope, overlay); Democracy Now! 2011-08-18 (CC BY-NC-ND show, anchor footage only). Third-party off-air 9/11 recordings exist but are network material.
4 chapters (hook = night of 1-2 May 2011): 1) Hook: the announcement and the compound (stills, graphics). 2) Saudi youth to Afghan jihad (stills, Soviet-era film, documents). 3) Al-Qaeda to 9/11 (gov documents, limited footage). 4) The hunt and the raid (maps, CIA documents). Needs more footage research on US gov 9/11 and 1998 embassy-bombing material (DoJ/FBI hosts blocked).

### 3. Benjamin Netanyahu (marginal)
Commons "Videos of Benjamin Netanyahu" lists 23 videos; about 20 are PD-USGov White House/DoD clips at 960x540 (2017-2020, 2025) plus a 1998 Nairobi clip and a Channel 2 clip (CC BY-SA); media downloads blocked by 429 now. archive.org: ARTE/SWR documentaries are broadcaster content (third-party uploads). Courtroom footage of the trials: none found. Visual match for trial sentences would be stills, documents and graphics.
4 chapters (hook = 2019 indictment): 1) Hook indictment. 2) Rise: Entebbe family, UN years, 1996 election (stills; limited footage). 3) Cases 1000/2000/4000 (documents, graphics). 4) Trial and politics since (US-gov footage, stills).

### 4. Donald Trump, Butler (marginal / no-go)
Commons holds a White House PD video "July 13, 2024; The Day Trump Survived an Assassin's Bullet" (1920x1080, 91 s, author The White House, source YouTube; probably embeds third-party news clips: risk), plus rally videos under CC BY/CC BY-SA and a 1988 Pepsi commercial; media downloads blocked by 429. archive.org items are third-party recordings of broadcasts (Sim Topas 8.5 min, a 52 min "escorted off stage", Democracy Now! 2024-08-08, CNN debate recording): Content ID risk. Senate HSGAC and House Oversight hearing pages are reachable (hearing video hosting not verified; US-government works). Strict real moving footage of the event itself that is rights-clean is about 1-2 minutes.
Outline if attempted: hook Butler, 1980s NYC/Pepsi era, 2016 campaign, 2024 hearings and findings.

### 5-16 (short notes)
- MBS: kremlin.ru is reachable (CC BY 4.0) for MBS-Putin meetings; Khashoggi has 30 Commons stills; no consulate/Istanbul footage; Aspen Institute 2018 talk (copyrighted). Could reach 25-30% with kremlin.ru clips but the story needs Istanbul/Khashoggi visuals.
- Naomi: EU "Blood diamonds: the international response" (EuropeAid, 8 min, 480x360, reuse terms need checking), Journeyman 2000 mercenaries film (1080p, 32 min, copyrighted documentary upload), Democracy Now! 2003/2006 shows, only 8 Commons stills of her; SI Swimsuit VHS tapes (commercial). No footage of her.
- McVeigh: Commons has about 21+12 stills (FEMA/USACE style PD), 1995 DVD transfers of tabloid TV, PBS Waco/Ruby Ridge recordings (copyrighted), conspiracy documentaries (excluded). No courtroom video.
- Combs: Commons shows 9 stills plus three trial subcategories (courthouse photographs by one uploader, CC); no moving footage lawfully reachable.
- Chris Brown: only BET/MTV material and music videos.
- Zidane: Commons 12 stills and one pronunciation audio; archive.org full-match recordings are FIFA/broadcaster property.
- Blatter: no clean footage; Commons category had no videos.
- McGregor: UFC 229 clip (UFC) and RTE "Reeling in the Years" 2017 (RTE); Commons 63 stills (good for photos, no footage).
- Prince Andrew: Daily Mail 2010 clip (PD mark unreliable), BBC Frankie Boyle clip, 1986 wedding recording; Commons category empty.
- Air Jordan 1: no 1984-85 footage; 1990 NBA/CBS recording only.
- Mendoza: History Channel and NatGeo programme uploads only; Commons category missing.
- Samudra: 3.4 min funeral clip (426x320, origin unknown), Turkish news compilation, JI-related PD stills not found.

## Recommended order for slots from Wed 6 Jan
1. Oswald (Wed 6 Jan or sooner): only story with real rights-clean footage plus stills; needs the owner to confirm (a) stills count towards the real share and (b) the B&W SD waiver.
2. Bin Laden: only after more footage research (US gov 9/11/1998 material); otherwise graphics-led with PD stills.
3. Netanyahu: only as a stills/documents-led film; footage does not match trial sentences.
4. Hold or drop everything else; open-footage swap candidates from the earlier scan (Challenger, Mount St. Helens, Pearl Harbor, Apollo 13) remain better bets than Trump, MBS, Naomi, McVeigh, Combs, Chris Brown, Zidane, Blatter, McGregor, Andrew, Jordan, Mendoza, Samudra.
5. Re-test Wikimedia media downloads later (429 may be temporary); if they work, Netanyahu and Trump become more buildable but remain trial/attack-footage poor.
