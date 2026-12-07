# Daily automation integration

The Git repository is the sole editorial source. Start at [SKILL.md](../SKILL.md) and read required linked references and assets from the same commit. Do not maintain a parallel editorial ruleset in the automation prompt.

## Verified configuration — 2026-12-07

The existing hosted **Golang Calgary — Conteúdo diário** automation, ID `Automation_69a0a9a1262c8191a8c6172d5e5a3229`, reads public `raquelcfdb/devops-lab`, branch `main`. Its saved prompt resolves the full SHA via the GitHub commits API (or the first From line of main.patch), then reads raw SKILL.md and required references pinned to that SHA. Failed reads leave the package pending.

During this update, the legacy inline v1.2 editorial block was removed using the automation update tool; a subsequent read confirmed the saved prompt. Schedule, chat, account and other settings were preserved. Generation and delivery rules now belong in Git. This configuration verification does not prove that a scheduled run consumed v1.3.0.

## Publication and consumption evidence

On 2026-12-07, `git fetch origin` succeeded and the checkout initially matched origin/main with no local changes. The GitHub API resolved published main to `b2099e7044a0280fbe605ef06e9170f4211cef9c`. SKILL.md, image-generation.md and email-delivery.md were successfully read through raw GitHub URLs pinned to that SHA. The published skill was v1.0.1. This checks public endpoint access from the maintenance environment, not the hosted automation executor.

Version 1.3.0 is a local update until published to the intended remote branch. No push was performed. Do not claim v1.3.0 synchronization or scheduled consumption from a saved prompt, reachable endpoint or local files alone. The latest recorded hosted run inspected during this update did not report a consumed Git SHA; it reported PNG generation and Gmail delivery as incomplete. The separately user-reported successful manual test is documented in the examples and is not proof of scheduled consumption.

## Verify after publication

1. Publish the reviewed skill revision to the intended branch only with authorization. Resolve its full commit SHA and check SKILL.md reports v1.3.0 at that revision.
2. From the hosted execution environment, read SKILL.md and every reference needed for the run using that exact SHA. Verify original asset access separately. Record version, SHA and references actually read; compare them with Git.
3. Confirm a dry read or scheduled run consumed that SHA before reporting synchronization. Do not generate or send content merely to check repository access.
4. If the hosted executor cannot read Git, report the exact failed step. An authorized integration may generate a read-only snapshot of the complete skill and required assets, identified by source SHA and verified against Git. Edit rules in Git and regenerate the snapshot rather than maintaining another ruleset.

Follow [email delivery](email-delivery.md) for observed generation or delivery limitations. Never infer Gmail success from a scheduler's completed status.
