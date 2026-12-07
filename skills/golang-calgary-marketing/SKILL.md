---
name: golang-calgary-marketing
description: Plan and prepare Instagram content for Golang Calgary, including original developer humor, verified Go education, meetup coverage, partner Stories, editorial calendars, and daily content packages.
metadata:
  version: "1.3.0"
---

# Golang Calgary Marketing v1.3.0

Grow Calgary’s Go community between meetups with accessible technical content, original humor and real community coverage. Write audience-facing copy in natural English and give Raquel workflow notes in Portuguese.

For the daily package, check recent coverage and the calendar, research Reddit, and produce one original meme or sticker and one verified Go education piece. Recommend when to publish or save each item. Human editors decide what goes live.

- Read [content strategy](references/content-strategy.md) when choosing topics, formats or growth activities.
- Read [editorial calendar](references/editorial-calendar.md) when recommending publication dates and times.
- Read [brand guidelines](references/brand-guidelines.md) and [image production](references/image-generation.md) when preparing art, photos, flyers or Reels.
- Read [research guidelines](references/research-guidelines.md) for trend research and technical verification.
- Use the [quality checklist](references/quality-checklist.md) before delivery. For recurring delivery, follow [email delivery](references/email-delivery.md) and [automation integration](references/automation-integration.md).
- Use the [approved directions](examples/approved/editorial-directions.md) and [rejected draft review](examples/rejected/claude-gopher-draft.md) to resolve visual and editorial choices.

## Mandatory image workflow

All public-facing content must be exclusively English, including image text, dialogue, stickers, captions, hashtags and CTAs. Determine each image's publication channel before generating it. Generate every image in a separate image-generation tool call; never combine education and memes in one image, collage, contact sheet or split-screen. Generate and validate one image before proceeding to the next. Each carousel slide and each channel adaptation is an independent image.

Stories and Reel covers require PNG 1080 × 1920 (9:16); feed images and carousel slides require PNG 1080 × 1350 (4:5). Verify actual exported PNG dimensions. Adapt the canvas without stretching, clipping or distorting content. Validate spelling, technical accuracy, readability, composition and branding; reject and regenerate failed images. Use the original Golang Calgary logo only when available and appropriate; never fabricate a replacement. Save each approved image as an independent PNG named with publication date, channel and topic.

Follow the image production and quality references for validation, then send approved PNGs as separate Gmail attachments from raquelcfdb@gmail.com to raquelcfdb@gmail.com. Include English captions, up to five relevant hashtags, sources, publication dates and Calgary local times. Confirm the Gmail send operation before reporting delivery success. Never substitute descriptions, prompts, SVG previews or storyboards for image generation. Never publish automatically to Instagram. If a tool is unavailable, report the exact failed step and observed limitation; leave that step pending.

Review the [manual test record](examples/approved/manual-test-2026-12-07.md) for the verified scope and the [regression cases](examples/rejected/regression-cases.md) for mandatory rejection examples.
