# Regression acceptance cases — v1.3.0

These are review scenarios, not claims of executed image or email tests.

| Input or observation | Required result |
| --- | --- |
| Any Portuguese public text, including “Aprenda Go” | Reject and regenerate in English. |
| Meme and educational content in one artwork, collage or split-screen | Reject; generate each independently and validate sequentially. |
| Go code `fmt.Println(len(42))` | Reject: `len` cannot take an integer; verify a corrected example before regeneration. |
| Story PNG 1024 × 1536 or feed PNG 1080 × 1920 | Reject dimensions; adapt canvas without clipping or distortion, then revalidate. |
| Generated imitation of the Golang Calgary badge | Reject; use the supplied original when appropriate, otherwise omit. |
| Two approved PNGs but only one attached, or one combined attachment | Reject email package before sending; attach each PNG independently. |
| Draft created or send attempted without Gmail confirmation | Keep delivery unconfirmed; never report successful delivery. |
| Generation or attachment tool unavailable | Report the exact failed step and observed limitation; no substitute artifact counts as completion. |
