# vibe-skills

![vibe-skills social card](images/social-preview.png)

25 skills from [claude-skills](https://github.com/kevin-burns/claude-skills), packaged as a
plugin for [Mistral Vibe Code](https://docs.mistral.ai/vibe/code). They cover writing, CV and
job applications, planning, Postgres capacity, Terraform, Terragrunt and Azure, reports,
diagrams and images.

A skill is a folder with a `SKILL.md` file, sometimes with scripts and reference files. You do
not call a skill by name. When your request matches a skill's description, Vibe loads the skill
by itself. You can also start one by hand with `/vibe-skills:<name>`, for example
`/vibe-skills:pg-capacity`.

On 2026-12-10, all 25 skills loaded in the Code mode of Vibe Desktop, and the scripts that Vibe
tried ran from the installed plugin.

This is an independent project. It is not made by Mistral AI, and Mistral AI does not endorse
it.

## Install

You need Vibe Code (the CLI, or Vibe Desktop in Code mode), `git`, and Python 3. Some skills
also run their scripts with [`uv`](https://docs.astral.sh/uv/).

> Install the plugin at `~/.vibe/plugins/vibe-skills` exactly. The skills find their scripts at
> this path.

1. Make the plugins folder:

   ```sh
   mkdir -p ~/.vibe/plugins
   ```

2. Clone this repository into it:

   ```sh
   git clone https://github.com/kevin-burns/vibe-client-skills.git ~/.vibe/plugins/vibe-skills
   ```

3. Start a new Vibe Code session.
4. Run `/plugins`. Make sure that `vibe-skills` is in the list.
5. Run `/skills`. Make sure that 25 skills show, and that none is under "Failed to load".

To update, run `git -C ~/.vibe/plugins/vibe-skills pull`. Then start a new session.

To uninstall, delete the `~/.vibe/plugins/vibe-skills` folder.

### Where the plugin works

- **Local Code sessions** load the plugin: the CLI, and Vibe Desktop when it runs the session
  on your machine.
- **Remote Code sessions** run in a cloud sandbox. They do not see a folder on your machine.
- **Vibe Work** does not read local plugin folders. Work keeps its skills in your account.

Each session uses a copy of the plugin that it makes when it starts. A change to the files
reaches only the sessions that start after the change. In the CLI, `/reload-plugins` also
loads the change. Vibe Desktop has no such command.

## The skills

| Area | Skill | What it does |
|---|---|---|
| Writing | [`clear-and-human`](skills/clear-and-human) | Writes, reviews or rewrites prose so that it reads like a person wrote it. Has an STE mode for procedures. |
| | [`readability`](skills/readability) | Finds where a reader loses the thread of a draft, and gets a second, fresh reading. |
| | [`hook-and-human`](skills/hook-and-human) | Writes or reviews marketing copy that stays human. |
| CV and jobs | [`cv-and-human`](skills/cv-and-human) | Tailors a CV or a LinkedIn profile for applicant tracking systems and recruiter search. |
| | [`cv-evidence-base`](skills/cv-evidence-base) | Recovers evidence that is not on a CV, and finds the roles a person is credible for. |
| | [`cv-cover-letter`](skills/cv-cover-letter) | Drafts a cover letter that makes only claims the applicant's own records support. |
| Planning | [`frontier-rounds`](skills/frontier-rounds) | Interviews you in rounds until a design is settled. |
| | [`spec-ready`](skills/spec-ready) | Checks that a plan is ready, then writes the PRD and the spec. |
| | [`spec-to-tickets`](skills/spec-to-tickets) | Turns a spec into prioritised, vertical slices to build. |
| | [`adr-author`](skills/adr-author) | Writes an architecture decision record that names exactly what it decides. |
| | [`business-plan`](skills/business-plan) | Builds a business plan, a one-page summary and an investor pitch from an idea. |
| Databases | [`pg-capacity`](skills/pg-capacity) | Checks whether a Postgres database has enough connections, with Little's Law. |
| Cloud and IaC | [`terraform-registry`](skills/terraform-registry) | Looks up modules and resource attributes in the Terraform Registry. |
| | [`tofu-registry`](skills/tofu-registry) | Looks up modules, providers and resources in the OpenTofu Registry. |
| | [`terragrunt-skill`](skills/terragrunt-skill) | Generates, validates, reviews and debugs Terragrunt 1.x configurations. |
| | [`azadvertizer`](skills/azadvertizer) | Looks up Azure Policy, RBAC and Entra roles and API permissions offline, from AzAdvertizer's data. |
| Docs and data | [`source-snapshot`](skills/source-snapshot) | Fetches a page or an API result once and keeps a pinned copy in the repository. |
| | [`markdown-converter`](skills/markdown-converter) | Converts PDF, Office, HTML and other files to Markdown. |
| | [`report-builder`](skills/report-builder) | Builds a single-page HTML report or dashboard from data. |
| | [`ux-audit`](skills/ux-audit) | Audits a web page for usability and accessibility. |
| Images and diagrams | [`excalidraw-diagram`](skills/excalidraw-diagram) | Makes Excalidraw diagrams that show an argument. |
| | [`nano-banana-pro-json`](skills/nano-banana-pro-json) | Generates and edits images with Google's Nano Banana models. |
| | [`social-image-prep`](skills/social-image-prep) | Resizes an image for LinkedIn, Bluesky, Reddit and other platforms. |
| | [`convert-to-webp`](skills/convert-to-webp) | Converts images to WebP. |
| Travel | [`travel-planning`](skills/travel-planning) | Turns a trip request into a day-by-day plan with a budget. |

When a skill needs an API key or a command-line tool, its `SKILL.md` says so.

## How the port works

I write the skills for Claude Code, in [claude-skills](https://github.com/kevin-burns/claude-skills).
A script, `skill-porter.py`, copies them here and changes only what Vibe needs. It changes
paths to point at the installed plugin, and it changes Claude tool names to Vibe tool names.
It flags what needs a person to decide. The script keeps hand fixes as patches, so a new port
applies them again. `SOURCES.json` records the source commit of each skill, so a stale copy shows up.
The details are in [`docs/MAINTAINING.md`](docs/MAINTAINING.md).

## Licence

MIT, the same as claude-skills. See [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md). Skills
that wrap an external tool credit it in their own **Provenance** section.
