# Footage pre-gate scan, 29 Dec 2026 (metadata level)

Method: archive.org advancedsearch + metadata API (access-restricted flag, resolution, duration, collection, licence), plus status checks on other hosts. No frames were sampled and no downloads beyond metadata, so the percentages below are estimates, not measurements. Rule applied: TV News Archive items, `access-restricted-item`, YouTube/CNN/INA mirrors (mirrortube, altcensored, uploader re-posts of TV) and conspiracy-channel uploads do not count. SD items below 480p are marked.

Host check (status codes): reachable = dvidshub.net, loc.gov, catalog.archives.gov, images-api.nasa.gov, csb.gov, upload.wikimedia.org (direct files), archive.org. Blocked/limited and NOT circumvented: uscg.mil 403, fema.gov 403, ntsb.gov 302 (exhibits empty before), Wikimedia API 429. Note: csb.gov's Deepwater Horizon animation is a YouTube embed only (YouTube is blocked), dvidshub.net search needs JavaScript, and the NARA catalog API returned an HTML page, so none of those could be listed here.

## A. Remaining batch-4 stories

| Story | Verdict | Est. strict footage | Usable sources | Main risk | Best reachable items |
|---|---|---|---|---|---|
| Monica Seles | NO-GO | <10% | ~3 | Only 1993 local-news item is access-restricted; match footage is WTA/broadcaster-owned | WMAR_NEWSB_017_026_DIG (restricted, not usable) |
| Amy Winehouse | NO-GO | <10% | ~2 | Label and BBC/ITV rights; hits are MTV music-video collections | none usable |
| Ellen DeGeneres | NO-GO | <5% | ~1 | NBC/Warner; hits are TV-news items (restricted) | none usable |
| Benjamin Netanyahu | NO-GO | <5% | ~1 | No cameras in most hearings; hits are conspiracy uploads | none usable |
| Prince Andrew | NO-GO | <10% | ~2 | BBC Newsnight and network rights; hits are conspiracy/mirror uploads | none usable |
| Mohammed bin Salman | NO-GO | <10% | ~2 | News-agency/TV material only (restricted TV News Archive) | none usable |
| Air Jordan 1 | NO-GO | <10% | ~1 | NBA/Nike rights; archive search returned nothing | none |
| Timothy McVeigh / Oklahoma City | NO-GO | 10-20% | ~4 | PBS American Experience item is restricted; "A Noble Lie" is a third-party conspiracy documentary; VHS transfers are recorded network TV | none clean |
| Rolando Mendoza (Manila bus) | NO-GO | <10% | ~3 | 127 s BBC clip at 360p and History/NatGeo documentaries (copyright) | 20100825Bbc-PhilippinePoliceStormsManilaBusHijack (360p, BBC) |
| Imam Samudra (Bali bombings) | NO-GO | <5% | ~1 | Nothing relevant; hits are unrelated | none |
| Donald Trump (Butler) | NO-GO | <20% | ~3 | Recent network footage, certain claims; the 17 min 1080p "LIVE" upload has unclear origin and the C-SPAN items are TV News Archive (restricted) | live-president-trump-in-butler-pennsylvania-2024-07-13 (origin unknown), 000-satutrday-13-jul-2024-attempted-assasination... (53 s) |
| Conor McGregor (Khabib brawl) | NO-GO | 0% usable | ~0 | UFC/Zuffa; archive.org uploads are pirate full-fight copies, Content ID certain | none usable |
| Osama Bin Laden (the raid) | NO-GO | <10% | ~1 | No raid footage exists; hits are conspiracy collections | none |
| James Bulger | NO-GO | <5% | ~0 | Mersey Police/ITV material; hits are TV-news and horror-film items | none |
| Mike Williams (Deepwater Horizon) | MARGINAL (fails 70% rule as is) | 35-50% | ~12-16 | Real rig-fire/escape footage is not available at 480p+ on reachable hosts; only congressional hearings (public domain) and NASA satellite clips; CSB animation is YouTube-only | gov.house.hbs.hrs06RES1324_100610.1 and .2 (hearing, 480p), gov.house.hbs.hrs02JUD2141_100527.1 and .2, gov.house.hbs.hrs01E_C2123_100527b, org.c-span.294062-1, org.c-span.293924-1, nasa-satellites-capture-growing-oil-spill-M6i1eKW8M6Q, DeepwaterHorizonFire (public domain, 134 s, only 240-304p) |

Reading: 14 of 15 are NO-GO for the same reason as the seven earlier failures. Their footage sits in TV-news items we cannot download or in label/league/network content. Only the Deepwater Horizon story has any public-domain base (US congressional hearings), and Williams' own testimony would need to be located in them (not verified here).

## B. Swap candidates with a public-domain footage base (metadata only, owner decides)

| Candidate | Verdict | Est. strict footage | Usable sources | Main risk | Best reachable items |
|---|---|---|---|---|---|
| Challenger disaster 1986 | GO | 70-85% | 12-20 | NASA material is public domain; check broadcaster logos on news clips | ChallengerAccidentandInvestigation (480p, 45 min), 51-L_challenger_investigation, ChallengerDisaster (stock footage) |
| Mount St. Helens 1980 (Harry Truman / David Johnston) | GO | 70-80% | 10-16 | Mostly NARA/USGS films, some sources short | gov.archives.arc.13504, gov.archives.arc.13364 (both NARA, 480p) |
| Pearl Harbor 1941 newsreels | GO | 70%+ | 12-20 | Newsreels are public domain; some have SD softness | NewsPara1942, BattleOfMidway and similar US Navy/newsreel items |
| Apollo 13 | GO | 75%+ | 15-20 | Not a scandal story; fits "true story" brand loosely | gov.archives.arc.1155023 (NARA, 480p), MercuryGeminiApolloHdResourceReel, HoustonWeveGotAProblem |
| Hindenburg 1937 | MARGINAL | 60-75% | ~8-12 | Only a few minutes of original footage plus radio; thin for 8 min | hindenberg_explodes (prelinger), SF145 (Herb Morrison sound, stock footage) |
| Patty Hearst / SLA | MARGINAL | 40-60% | ~6-10 | One 1080p KCRA reel (Sacramento archive); needs more sources | casacsh_000084 |
| Jonestown 1978 | MARGINAL | 40-60% | ~6-10 | Port Kaituma footage originates from NBC; Content ID risk and graphic-footage warning | jonestownvideo01 (210 s, 480p) |
| Watergate / Nixon | MARGINAL | 50-70% | ~8-12 | Senate hearing film not confirmed on reachable hosts | gov.archives.arc.48638 (NARA, 480p) |
| Hiroshima / US Army films | MARGINAL | 70%+ | ~8-12 | USAF items are 360p, below the 480p limit, needs SD waiver | USAF-11071, USAF-11003, USAF-11010 |
| Lindbergh 1927 | MARGINAL | 60-70% | ~6-10 | Short material; kidnapping part has no footage | Lindberg1927 (prelinger, 7 min) |
| Tacoma Narrows bridge | NO-GO for length | ~100% | ~6 | Only about 2-4 min of footage exists | Tacoma-Narrows_Bridge_Collapse, SF121 |

## C. Suggested slot order if the owner wants to keep 70%

Open slots: Wed 6 Jan, Fri 8 Jan, Sat 9 Jan, Sun 10 Jan, Mon 18 Jan, Wed 20 Jan (plus the later NO-GO days). First choices to propose to the owner, in order: Challenger 1986, Mount St. Helens 1980, Pearl Harbor, Apollo 13. Run a full per-story gate (frame sampling, count of distinct sources, logos) before any build; this scan does not replace it.
