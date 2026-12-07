# Daily automation integration

The DevOps Git repository is the official editorial source. Start at [SKILL.md](../SKILL.md) in the chosen commit and read its linked references and assets from the same revision.

## Current access

The hosted **Golang Calgary — Conteúdo diário** automation is attached to the “Golang Intagram” chat. On 2026-12-07, its saved prompt contained inline editorial rules and its configuration showed no explicit environment with repository access. No run was verified reading the Git skill. The inline text is a legacy fallback whose alignment with the current commit is unverified. The local checkout can be ahead of the remote because maintenance does not push.

## Connect and verify

1. Use a local executor with authorized read access to the DevOps checkout, or an already authorized read-only Git connection to the intended remote branch. Publish local commits to that branch only with separate authorization. Keep the routine's schedule, chat, Gmail account and human editorial approval flow.
2. In a dry run, record the resolved commit SHA and read `skills/golang-calgary-marketing/SKILL.md` and a linked reference from that exact revision. Confirm the reported SHA and content against Git. Test asset access separately where the run needs original logos or images.
3. After the read succeeds, replace the embedded editorial copy with a short instruction to read the Git skill on each run. Keep schedule and delivery settings in the automation. If the read fails, report the unavailable revision and follow the chat delivery fallback in [email delivery](email-delivery.md).

If the hosted executor cannot read Git directly, a future authorized integration can generate a read-only snapshot from a chosen commit and label it with that SHA. Verify the snapshot against the source before use. Apply editorial corrections in Git and regenerate the snapshot from it. Maintenance reports a sync only after it verifies which revision the content run actually consumed.
