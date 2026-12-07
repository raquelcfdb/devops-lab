# Regression acceptance cases — v1.4.0

Use the manual cases for visual, editorial and Gmail behavior. The automated suite below verifies PNG files locally.

| Input or observation | Required result |
| --- | --- |
| Any Portuguese public text, including “Aprenda Go” | Reject and regenerate in English. |
| Meme and educational content in one artwork, collage or split-screen | Reject; generate each independently and validate sequentially. |
| Go code `fmt.Println(len(42))` | Reject: `len` cannot take an integer; verify a corrected example before regeneration. |
| Story PNG 1024 × 1536 or feed PNG 1080 × 1920 | Reject dimensions; adapt canvas without clipping or distortion, then revalidate. |
| Generated imitation of the Golang Calgary badge | Reject; use the supplied original when appropriate, otherwise omit. |
| Only one format per topic, or four PNGs with the wrong topic-format coverage | Reject the package. Require meme Story, meme Feed, education Story and education Feed. |
| Baseline complete but an additional daily meme or educational piece has only one format | Reject until the additional piece has both versions. |
| A single tool call yields multiple required images | Reject the affected images and generate each in a separate, sequential call. |
| Feed adaptation is a crop, stretch or duplicate of the Story | Reject despite correct output dimensions. Recompose through a separate call. |
| A pair changes the meme's punchline or an educational claim without cause | Reject for inconsistency and regenerate the affected version. |
| All four versions are approved but the calendar supports publishing only one | Recommend publish for the suitable version and save the others. Attach all four individually. |
| Four approved PNGs split across emails, missing an attachment, or supplied as links or one combined image | Reject before sending. Attach every required PNG individually in the same Gmail message. |
| Gmail confirms a send but no attachment evidence is available | Report the confirmed send and mark package delivery unverified. |
| A confirmed sent message visibly lacks a required PNG | Report incomplete delivery and identify the missing file. |
| Draft created or send attempted without Gmail confirmation | Keep delivery unconfirmed; never report successful delivery. |
| Generation or attachment tool unavailable | Report the exact failed step and observed limitation; no substitute artifact counts as completion. |

## Automated PNG regression tests

With Python and Pillow available, run from the skill directory:

```sh
python3 -B -m unittest discover -s tests -v
```

The tests use temporary PNG fixtures. Manual review covers generation calls, visual composition, English copy, channel recommendations, and the Gmail send and attachment evidence.
