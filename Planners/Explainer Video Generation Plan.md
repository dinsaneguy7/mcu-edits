# Explainer Video Generation Plan

A production plan for turning the MCU Doomsday course scripts into finished explainer videos with an AI coding agent such as Claude Code. Version 1, 4 December 2026.

**Audience and goal:** the videos are not published. They are shown privately to one friend and one brother, and the goal is to hook the friend so he agrees to watch *Avengers: Doomsday*. That makes the opening videos the most important ones: they must be exciting, easy to follow and end on a reason to see Doctor Doom. A short pilot of the first one or two videos is worth making and testing on him before producing the full course.

## 1. Reference style: still to be confirmed

The reference is "Every Avengers Origin Explained" from the channel Truly Explained (31:38). It is a clip-based explainer: video clips are placed in order, line by line, to match the narration script, with graphics layered on top. Voice and music cannot be judged from still frames.

- **Script-matched clips:** each narration line has its own clip or image, such as a film clip for "gods of thunder" or a battle clip for "world needed saving", so the picture always shows what is being said.
- **Overlay graphics on the clips:** bold, condensed, all-caps keyword labels (FLYING SUITS, SOLDIERS, GENIUS, BILLIONAIRE, GOD OF THUNDER, KING T'CHALLA, EARTH'S MIGHTIEST HEROES) placed beside or over the footage.
- **Image-plus-label scenes:** a character still sits under or beside its label; some images are tilted for energy; a collage opens the video.
- **Flat icons and arrows:** a brain with an atom, a money bag, a people icon, an alarm clock, with red arrows showing change ("ordinary people into Earth's mightiest heroes").
- **Character badge:** a round portrait with the name ("Tony Stark") in the top-right corner while that character's section runs.
- **Full-frame film clips** appear between the labelled scenes (the Battle of New York, Tony in his lab).
- **Burned-in captions:** two lines of white text on a dark box at the bottom centre, with the narration shown word by word.
- **Chapters:** a section chip under the player ("Avengers origins overview", "Iron Man"), so the video is split by character.
- **Pace:** the visual changes about every 2 to 5 seconds, with a small presenter icon in the bottom-right corner.

**What this means for our pipeline:** the storyboard needs one visual per narration line (a clip, image or animated card), with the overlay label, icon and badge defined for each. The reference gets most of its visuals from film footage and official stills, which is the part most likely to draw copyright claims, and it is the part I can't help fetch in bulk. For our version, the clip slots can be filled with original animated scenes (illustrated characters, motion graphics, maps, timelines) and short identification clips from official trailers where needed.

## 2. Pipeline

1. **Script:** the course plan paper gives each video its topic; Claude writes the script in the chosen language.
2. **Storyboard:** Claude turns the script into a JSON file listing scenes, narration lines, on-screen text, asset ids and durations.
3. **Asset registry:** every image, clip, sound and font is logged with its source, licence and attribution before use.
4. **Voice:** a recorded human voice, or a text-to-speech service for Nepali, Hindi or English.
5. **Captions:** speech-to-text, then a human check.
6. **Render:** a script-driven editor (Remotion, or FFmpeg with MoviePy) reads the storyboard and builds the video.
7. **QA gate:** a checklist per video before export (asset licences, clip lengths, spelling, caption timing, runtime).

## 3. Agent skills to build

Each one is a reusable instruction file or script that Claude Code can run.

| Skill | Job |
| --- | --- |
| script-writer | Writes a video script from the course outline, in the chosen language and tone |
| storyboarder | Converts the script into the storyboard JSON |
| asset-registrar | Adds and checks rows in the asset registry; blocks any asset with no licence note |
| card-maker | Builds character cards, relationship maps and timelines from data |
| voice-and-captions | Generates the voice track and subtitle file |
| renderer | Builds the video from the storyboard and assets |
| qa-checker | Runs the pre-export checklist and reports problems |

## 4. Asset tiers

| Tier | What | Examples |
| --- | --- | --- |
| Safe | Original or free-licensed | Own illustrations and diagrams; public-domain art of gods (Raja Ravi Varma paintings, Greek vase art, Norse illustrations); free-licensed photos of real actors on Wikimedia Commons; stock backgrounds (Pexels, Pixabay, NASA); royalty-free music and sound effects |
| Fair-use risk | Short copyrighted material used with commentary | A few seconds of an official trailer or one frame under narration; a single comic cover or poster for identification |

This is not legal advice. Check with a lawyer who knows Nepali, Indian and YouTube rules before publishing.

## 5. Making viewers recognise characters

- **Character cards:** one consistent card per character: original stylised illustration, signature item, colour palette, one-line role, relationship arrows.
- **Identification clips:** 3 to 5 seconds from an official trailer, under narration, for the main characters only.
- **Side characters:** a still where one exists, otherwise the illustrated card.
- **Power Rangers, Ben 10, Bal Veer and others:** named by voice, shown with original icons, not their footage.
- **Memes:** recreated with original art rather than reusing film stills.

## 6. Working rules (practical heuristics, not legal limits)

- Keep each copyrighted clip to about 10 seconds or less, always with narration that explains or comments on it.
- Keep copyrighted footage to a small share of each video; the rest is original.
- Paraphrase dialogue; quote only a few words when needed.
- Log every asset in the registry with its source and licence.
- Because the videos are shown privately to two people and not published, platform claims and takedowns are not a practical concern; if that changes, re-check these rules before sharing them anywhere.

## 7. Open questions

1. What should the voice and music sound like? The reference frames do not show them.
2. Answered: private viewing only, for a friend and a brother, not published or monetised.
3. Original illustrator or AI-generated original art for the cards?
4. Human voice or text-to-speech, and in which language?
5. Remotion (web-based, good for cards and animation) or FFmpeg and MoviePy (simpler, good for cuts and captions)?

## 8. Missing-asset requests

When the agent cannot find a safe or licensed asset for a narration line, it does not guess or skip the line. It writes an **asset request** for you to collect, with enough detail that you can find the exact visual, sound or scene without watching the whole film. You decide where each asset comes from and are responsible for having the right to use it; the agent only logs it once you hand it over.

### What every request must say

| Field | What it holds |
| --- | --- |
| Request id | A short code, for example V07-L12-CLIP |
| Needed for | Video number, script line and the exact narration it supports |
| Type | Clip, still image, icon, background, dialogue audio, music or sound effect |
| What it must show | A plain description of the visual: who is in frame, what they are doing, where, mood, camera angle |
| Source suggestion | The film, show, trailer or comic and the scene to look for, described by what happens, not by quoting lines |
| Length and format | Clip length (for example 3 to 5 seconds), orientation, minimum resolution, file type |
| Audio | Whether the original sound is needed or muted, and any music or sound effect needed with it |
| Dialogue | The character, the moment in the story and the meaning of the line; a recording only if you need the original voice, kept very short |
| Safe alternative | The original illustration or stock image the agent will use if no real asset is supplied |
| Priority | Must have, nice to have or skip |
| Status | Requested, collected, verified or registered |

### Example request

- **Request id:** V07-L12-CLIP
- **Needed for:** Video 7, line 12: "gods of thunder"
- **Type:** Clip
- **What it must show:** the thunder god standing with lightning crackling around him, close or medium shot, dark stormy sky
- **Source suggestion:** the official trailer or the scene where he summons lightning
- **Length and format:** 3 to 5 seconds, 16:9, at least 1080p, MP4
- **Audio:** muted; the agent adds its own thunder sound effect
- **Safe alternative:** original illustrated card with a lightning effect
- **Priority:** nice to have

### Sound requests

- **Music:** mood, tempo, length, and a royalty-free source to look at; the agent never requests a specific copyrighted soundtrack.
- **Sound effects:** exactly what the sound is (a hammer strike, a suit powering up, a crowd gasp), how long, and where in the line it starts.

### How it runs

1. After the storyboard is written, the agent checks every line against the asset registry.
2. For each line with no safe asset, it generates a request and a safe-alternative placeholder, so the video still renders.
3. It groups the requests into one **asset shopping list** per video, sorted by priority, as a spreadsheet you can work through.
4. You collect and name the files by request id (for example V07-L12-CLIP.mp4) and put them in the video's asset folder.
5. The agent checks each file against its request (length, format, content), adds the registry row with the source and licence note, and re-renders with the real asset in place of the placeholder.
6. Any request left unfilled stays as the safe alternative, and the QA gate lists it before export.
