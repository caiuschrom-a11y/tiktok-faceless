# tiktok-faceless — TikTok-specific faceless content factory

We already have `yt-faceless` and `yt-shorts` for YouTube. TikTok needs
its own pipeline because the platform optimizes differently:

- **Aspect ratio**: 9:16 vertical (same as YT Shorts, but stricter on
  letterboxing)
- **Hook timing**: TikTok needs the hook in the first 1.5 seconds
  (YouTube tolerates 3-5)
- **Audio**: TikTok's algo heavily rewards trending sounds; YouTube
  doesn't care
- **Captions**: TikTok requires captions baked into the video (not
  uploaded separately) for organic reach
- **Length**: 15-60s sweet spot vs YouTube Shorts' 30-60s

## What it does

For each niche (history, finance tips, science facts, life hacks):

1. Qwen drafts 5-10 short scripts/day
2. ElevenLabs voices the script (multiple voice profiles per channel)
3. Stock B-roll matched to script beats (Pexels / Storyblocks)
4. FFmpeg assembles vertical 9:16 video with auto-burned captions and
   overlay text
5. TikTok Business API uploads + schedules
6. Posts at peak time per niche (data per timezone)

## Pricing

| Tier | Price | What |
|---|---|---|
| Single channel | $99/mo | 30 videos/mo on 1 channel |
| Multi-channel | $299/mo | 5 channels, 30 videos/each |
| Agency | $999/mo | 25 channels, 30 videos/each, white-label |

## Why this exists separately from `yt-faceless`

- TikTok uploads have hard rate limits (5 videos/day/account)
- TikTok suppresses cross-posted YouTube content (different fingerprint)
- TikTok creators monetize via Creator Fund + Sub gifts + TikTok Shop —
  different from AdSense
- The hook-and-pacing optimization is platform-specific

## Channels (default niches)

- **Tax loopholes seniors miss** — finance, big TikTok appetite
- **History in 60 seconds** — broadly viral
- **3 things rich people quietly do** — money/lifestyle
- **Daily life hacks** — evergreen
- **Geopolitics in 60s** — niche but engaged

## Distribution / sales

- Direct to creators who want to scale 1 → 5 channels
- Agency white-label for SMB social-media managers
- TikTok Creator Fund + Sub gifts revenue split for ourselves on side
  channels we operate

## Order

https://openclaw-revenue.vercel.app/products/tiktok-faceless
