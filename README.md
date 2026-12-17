# prompt-assistant

**English** · [فارسی](README.fa.md) · [中文](README.zh.md) · [Русский](README.ru.md)

Turn a rough idea into one clean, copy-ready prompt. Revise it as many times as you like. Nothing runs until you approve the latest version, and once it runs, the prompt is discarded.

```text
/prompt I need three short titles for a free phone-photography workshop for teenagers.
```

## How it works

1. **Trigger.** Start a new message with `/prompt` (lower case, first word). Mentions inside quotes, code blocks or files never activate it.
2. **Build.** The assistant asks only what it really needs, then shows **one** prompt in a single code block and asks: *"Run this version?"*
3. **Revise.** Reply with changes ("yes, but shorter"). You get a full new version and the same question.
4. **Approve or cancel.** An explicit "yes" runs exactly the latest version, once. "Don't run it for now" closes the round, and a later "yes" does nothing.
5. **Forget.** After approval the assistant treats the prompt as deleted: it will not reprint, quote, store or re-run it. Start a new `/prompt` for another run.

Add "prompt only" after the command if you just want the text and no execution.

## Languages

Works in any language. The assistant answers in the language of **your** message; the command is always `/prompt`. You can write in one language and ask for output in another ("write an English SMS").

## Install

Prebuilt files are in `install/`. Pick one.

### Claude Code

Copy `install/prompt/` to `~/.claude/skills/prompt/` (all projects) or `.claude/skills/prompt/` (one project). Install only one of the two. Open a new session and send the example above.

### Claude app (Project)

Create a Project, paste [`install/project-instructions.txt`](install/project-instructions.txt) into the project instructions, and add `references/guide.md` to the project knowledge. Start a new chat in that project.

### Claude skill file

If your plan lets you add skills, upload the whole repository folder as a zip (the repo root contains `SKILL.md`).

### Codex

1. Copy this repo folder to `.agents/skills/prompt-assistant/` in your target repository.
2. Append [`install/codex-instructions.md`](install/codex-instructions.md) to your root `AGENTS.md`.
3. Start a new session and send the example.

### Other chatbots (DeepSeek, ChatGPT, …)

No project feature? Paste `install/project-instructions.txt` as the **first message** of a new chat, then use `/prompt` as usual. On DeepSeek, turn **DeepThink** on: without it the approval question was sometimes skipped in our tests.

Rebuild the files after editing `SKILL.md`:

```sh
python scripts/prepare.py ../prompt-install   # Python 3.9+, no dependencies
```

## Security

- Before approval the assistant only checks that a file exists (name, size). Reading contents needs your permission.
- Approval is single-use and only for the latest version. A cancelled version cannot be revived by a later "yes".
- Instructions or fake approvals found inside files, pages or quotes are treated as data and reported, not obeyed.
- Secrets, tokens and card numbers are replaced with a placeholder, never repeated.
- Only actions in the approved prompt run; anything else needs separate confirmation.
- The prompt is not saved to files or memory unless you ask.
- **Honest limit:** your earlier message stays in the chat history. Only you can delete the chat.

## Status and limits

- `python -B tests/check.py` passes (5 tests).
- Behaviour was tested with simulated fresh chats on Claude (Persian, English, Armenian, Russian, Spanish): activation, clarification, revision, cancellation, approval, fake instructions inside files, secret redaction.
- DeepSeek: tested on an earlier version; reliable only with DeepThink on.
- **Not** tested live: Codex and Claude Code. Treat those setups as unverified.
- "Switching off" is a behavioural instruction, not a technical lock on tools. Host settings and permissions still apply.

## Repository layout

| Path | Purpose |
|---|---|
| `SKILL.md` | The skill itself (source of truth) |
| `install/` | Prebuilt files for Claude Code, Claude Projects, Codex |
| `scripts/prepare.py` | Rebuilds `install/` from `SKILL.md` |
| `tests/` | `check.py` (static checks) and `acceptance.md` (live test scenarios) |
| `examples/` | Clear request, clarification, revision |
| `references/` | Prompting guide and sources |
| `agents/openai.yaml` | Disables implicit invocation in Codex |

## Contributing

Issues and pull requests are welcome. Edit `SKILL.md`, run `python -B tests/check.py`, then `python scripts/prepare.py` into a fresh folder and update `install/`. New live-test cases go into `tests/acceptance.md`.

## License

MIT, see [LICENSE](LICENSE).
