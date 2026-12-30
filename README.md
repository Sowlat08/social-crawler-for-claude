# Social Crawler

**Paste a video link. Get a list of what was useful in it, and find out if it's true.**

You save a reel because it names five tools or shows a clever trick. Then you never watch it again, or you follow it and find out half of it was wrong.

Social Crawler is a plugin for Claude Code. It goes through the video for you and saves what matters in a folder on your computer.

## What it does

1. **Crawl:** reads the speech and the on-screen text, then lists the tools, prices, places, steps and tips, each with a timestamp and a snapshot.
2. **Fact-check, if you want it:** looks for the original source behind each claim and saves a dated report. Quick is the default. Deep looks for at least three independent sources for each key claim.
3. **Turn it into a skill, if you want it:** when a video teaches something you could repeat, it drafts a Claude skill from it. It checks the facts, improves the weak parts and tests the draft first.

After each crawl it suggests one of these and asks you. It won't install a skill without your yes.

## What you need

- **Claude Code**, which comes with paid Claude plans but not the free one.
- **Python 3.10 or newer**, and **ffmpeg**:
  - Windows: `winget install Gyan.FFmpeg`
  - Mac: `brew install ffmpeg`
  - Linux (Debian or Ubuntu): `sudo apt install ffmpeg`
- **Two Python packages**, for downloading and transcribing:
  `python -m pip install --user yt-dlp faster-whisper`
- **The [watch-video](https://github.com/MarcinSufa/claude-watch-video) plugin** by Marcin Sufa. Social Crawler uses it to get the frames and the transcript.

All of these extras are free. The crawling, checking and testing count toward your Claude usage limits. Deep fact-checks and skills use the most.

## Install

In Claude Code, type these one at a time:

```
/plugin marketplace add MarcinSufa/claude-watch-video
```
```
/plugin install watch-video@claude-watch-video
```
```
/plugin marketplace add Sowlat08/social-crawler-for-claude
```
```
/plugin install social-crawler@social-crawler-for-claude
```

Then start a new session.

## Use it

Paste a link and say what you want:

- `crawl this <link>`
- `crawl these and look for free tools <link> <link>`
- `is this true? <link>`
- `make a skill from the last video I crawled`

It's made for YouTube, TikTok, Instagram, Facebook, X and other sites that yt-dlp supports. It also takes video files from your computer.

## Where things are saved

Everything goes in `Documents/social-crawler` in your home folder. To use another folder, set an environment variable called `SOCIAL_CRAWLER_DIR` to its path.

Each video gets its own folder, with `items.md` as the main file. All your fact-checks are listed in `fact-checks.md`.

## Good to know

- **It never uses your logins or cookies.** Private posts won't work, and some sites block downloads. You can download the video yourself and give it the file.
- **Downloaded videos belong to the people who made them.** Keep them for your own use, and check the site's rules.
- **It can still be wrong.** Transcripts mishear words and sources can be out of date. Check anything about health, money or legal matters yourself.
- **Skill tests use made-up situations.** They come from [Skill Check](https://github.com/Sowlat08/skill-check-for-claude), and passing them doesn't prove a skill is safe.
- **It's an early version.** So far it has only been used on Windows.

## Licence

MIT. See [LICENSE](LICENSE).
