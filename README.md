# Remix

**Remix is an experiment: a creative partner for product designers.**

It connects ideas from a [curated library of real design decisions](library/README.md) to the problems you're solving. Explore different approaches, challenge assumptions, and discover possibilities you might otherwise overlook.

Remix is a small family of AI design partners. This repository, Remix Product, explores product ideas. [Remix Brand](https://github.com/ogonzal87/remix-brand) explores visual directions and [Remix Design Systems](https://github.com/ogonzal87/remix-ds) tests component rules. Each one is a separate download with its own library.

I kept saving interviews, articles and examples from designers I admired. I rarely went back to them when I had a design decision to make. The AI agents I worked with had no way to use them either.

I built [Remix Product Design](skills/remix-product/SKILL.md) to bring those ideas into the conversation while I work. It draws on decisions from people who faced similar constraints, sometimes in a different field. You get ideas you can question, then shape one with the AI until it fits. If research has settled the problem or you’ve chosen a direction, Remix skips reframing unless you ask.

## How it works

Remix is two skills and a library of notes. A skill is a plain text file of instructions for your AI. The library holds 61 design decisions distilled from interviews and articles, and you can add your own.

1. **Get Remix.** Download this repository. Attach one file to a chat app, or run one command for a coding agent. Both are described below.
2. **Bring a problem.** Type “Use remix-product” and describe who is stuck and what they do today.
3. **Get three ideas.** Remix restates the problem as three possible explanations. It looks through the library, borrows from fields far from your problem and shows each idea as a short scene. It recommends one, names the trade-off and asks you one question.
4. **Riff.** Answer the question, push back or change a constraint. Ask “Where did the second idea come from?” to see the source and how it was adapted. Say “We chose this one. Design the first five minutes” to narrow down.
5. **Add your own notes.** Give `remix-distill` an interview or article you saved. It lists the decisions worth reusing, you pick the ones you want, and it saves those to a private library on your computer. Remix draws on your notes and the shared ones from then on.

## Set up

Remix isn’t tied to one provider. Pick the row that matches how you work.

| You use | Set up | Start with |
| --- | --- | --- |
| ChatGPT, Claude, Grok, Gemini or another chat app | Attach [chat/remix.md](chat/remix.md) to a conversation or project. No installation. | “Use remix-product” |
| Codex | Run the installer below. | `$remix-product` |
| Claude Code | Run the installer below. | `/remix-product` |
| Grok Build | Run the installer below. | `/remix-product` |
| Gemini CLI | Run the installer below. | “Use remix-product” |
| Another agent that reads `SKILL.md` folders | Run the installer with `--skills-dir "/path/to/its/skills"`. | Name the skill |

The chat file holds both skills and the shared library in one document. A chat app cannot save to your computer, so Distill shows its result there without saving it. To keep your own library, use a coding agent.

### Install for coding agents

Keep the complete Remix folder where you want the installation to live. The installer links both skills to this copy, so they stay next to the library they read. Use Python 3.9 or newer on a system that supports directory symlinks. The installation has been tested on macOS and Linux. Remix needs no package download, API key or server. You still need an AI agent to use the skills in conversation.

From the folder containing `install.py`, run these commands.

```sh
python3 -B install.py
python3 -B core/library.py status
```

On a new installation expect `standard | 61 shared | 0 private | 61 total`. Open a fresh conversation in your agent. If your current session still shows the old list, restart the client.

## Try it

> Use remix-product. After six apartment tours, a couple’s photos blur together. They remember the prettiest kitchen but disagree about which place would work best for their daily routines. How could we help?

Here are three directions that brief could take.

- **What did we forget?** A voice journal plays back the couple’s first impressions alongside their photos.
- **What can’t a tour tell us?** A neighborhood trial lets them plan a weeknight commute, meet at the front door and shop for dinner.
- **What do we both want?** A guided conversation asks each partner to defend the other’s favorite. They discover they both want to be home in time to cook together and change their search.

| Skill | When to use it | A question you can ask |
| --- | --- | --- |
| [Product Design](skills/remix-product/SKILL.md) · `remix-product` | Explore a user problem, compare ideas and choose what to prototype. | How could a founder ask for a revision without writing a design brief? |
| [Distill](skills/remix-distill/SKILL.md) · `remix-distill` | Add reusable decisions from a source you select to your [library](library/README.md). | What did this designer try, why did they change it and where would it fail? |

## Add your own notes

The shared library is a starting point. Your own curated notes make Remix yours. This needs a coding agent, because the notes are saved on your computer.

Run this once from the Remix folder.

```sh
python3 -B install.py --personal
```

Then hand Distill a source you saved.

> Use remix-distill. Read the attached interview. Save useful decisions in my private library. Tell me which ones could change my next design and where they might fail.

Provide a source file with its original URL and labeled timestamps or Markdown headings. Distill checks each [note](library/schema/decision.md) against that file before saving, so every claim points to a passage you can open. Your notes live in `~/.remix/library/`, outside the Remix folder, and are never uploaded or added to the shared library. If you install more than one Remix repository, they share that private library. A new decision appears on the next lookup. If you supply only an image or a link without verifiable passages, you can still discuss it. Saving a clip never means you endorse it.

Remix has two modes. **Standard** uses the [shared library](library/README.md) alone. **Personal** adds your notes and optional design principles. Ask “Use only the public Remix library for this brief” whenever you want a Standard run.

### Connect existing notes

This step is optional. Give the installer the paths you want to use. Supply either option or both. Your files stay where they are.

```sh
python3 -B install.py --personal --inbox "/path/to/clips" --judgment "/path/to/principles.md"
```

The note and inbox must live outside the Remix checkout. The reader uses the text below a heading called **Working principles** until the next heading. Start each principle with a bold phrase, followed by its reasoning or an exception.

```md
## Working principles

**Let people protect a detail while exploring.** Test whether the detail still works in a new format.
```

The product skill can consult these principles. Ask “What did you borrow from me?” to distinguish your preferences from other people’s decisions and the agent’s interpretation. Distill keeps personal judgment separate from evidence.

To see the headings Remix can use, run `python3 -B core/library.py principles`. Use `python3 -B core/library.py principles 1` to read the first passage. These commands print personal guidance only in Personal mode.

### Verify the scope

```sh
python3 -B core/library.py status
python3 -B core/library.py index --standard
python3 -B core/library.py show revision/after-a-failure-fix-it-and-save-the-work-people-already-did --standard
python3 -B core/library.py find "approval" --standard
```

Pass `--standard` or `--personal` after a command for one lookup. Run `python3 -B install.py --standard` to change the default without deleting your library. Run `python3 -B install.py --personal` to switch back. Standard skips personal notes and inboxes. It cannot erase information already shared with an agent.

## Publish a note to this library

This is for maintainers. Ask Distill to publish, from a git clone of this repository.

> Use remix-distill. Read the attached clip and publish the product design decisions to the shared library.

Distill first lists the notes in the chat, numbered, and waits for you to pick. It writes only your picks in the shared format, updates the index, rebuilds the chat file, runs the tests and opens a pull request. Nothing reaches the main branch until you merge it. If a decision belongs to Remix Brand or Remix Design Systems, Distill says so and continues there when you have a clone of it.

## Where things live

| Location | What belongs there |
| --- | --- |
| [library/](library/README.md) | Shared decisions, source links, disciplines and the digest format. |
| [core/](core/guide.md) | One lookup and one set of rules for applying evidence. |
| [skills/](skills/) | Product Design and Distill. |
| [chat/](chat/remix.md) | One generated file for chat apps. |
| `~/.remix/` | Your own `library/` and `settings.json`. This workspace lives outside the checkout. |

The installer links the skills into `~/.agents/skills/`, which Codex, Grok Build and Gemini CLI read, and `~/.claude/skills/` for Claude Code. You can set `CLAUDE_CONFIG_DIR` and `REMIX_HOME` to absolute paths before installing. Keep those environment variables consistent when you run Remix. A different person can use the same checkout with their own home directory.

Lookup runs locally. In Personal mode the agent can see private summaries and the passages it requests. Use Standard for public demos. Keep private drafts, source files and personal settings outside the checkout. Back up your private workspace and original notes separately.

## Update and verify

If you used a previous development version, keep the original digests until you have verified the new library. The installer never imports a previous collection automatically. For an existing collection of Remix digests, copy the Markdown files and any `disciplines.json` into an empty private `library/` with a backup first. Then check `status` and compare IDs.

Update the complete checkout in place and rerun `python3 -B install.py`. Existing links and personal settings are preserved. Links an earlier version made in `~/.codex/skills/` move to the shared folder. Links to the Brand and Design Systems skills, which left this repository, are removed. If a different skill already occupies a destination, the installer stops before creating any links. Inspect the conflict and move only the old link aside if switching checkouts. Use `--disconnect judgment` or `--disconnect inbox` to forget a path without changing the original.

After changing a skill, the guide or the shared library, run `python3 -B core/chat.py` to rebuild the chat file.

Run `python3 -B -m unittest discover -s tests -v` from this folder to exercise a fresh installation, isolated libraries and updates using fictional data.

## What earns the Remix name?

**A Remix tool should help you decide which parts of someone else’s solution fit your own problem.** You can question the original choice, try an alternative and shape the result into something you can use.

[Explore six fields](library/README.md#ideas-from-six-fields)

## Reuse

The original software and skills use the [MIT license](LICENSE). The shared decision notes, their index metadata and the two READMEs use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [credits and scope](NOTICE.md) for attribution and third-party exclusions.
