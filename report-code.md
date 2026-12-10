# Vibe Skills porting report

Command: `skill-porter.py adr-author azadvertizer business-plan clear-and-human convert-to-webp cv-and-human cv-cover-letter cv-evidence-base excalidraw-diagram frontier-rounds hook-and-human markdown-converter nano-banana-pro-json pg-capacity readability report-builder social-image-prep source-snapshot spec-ready spec-to-tickets terraform-registry terragrunt-skill tofu-registry travel-planning ux-audit --force --report report-code.md`
Target: Vibe Code
Destination: `/Users/kevinburns/Developer/vibe-skills`

Line numbers refer to the **source** files.

| skill | files copied | files skipped | ✅ mechanical | ⚠ judgement | ❌ unportable-as-is | 📄 scripts |
|---|---|---|---|---|---|---|
| adr-author | 7 | 16 | 4 | 2 | 0 | 2 |
| azadvertizer | 3 | 6 | 4 | 5 | 0 | 1 |
| business-plan | 6 | 2 | 0 | 2 | 0 | 1 |
| clear-and-human | 12 | 5 | 7 | 1 | 0 | 3 |
| convert-to-webp | 1 | 0 | 1 | 0 | 0 | 0 |
| cv-and-human | 14 | 3 | 0 | 25 | 0 | 2 |
| cv-cover-letter | 3 | 1 | 0 | 13 | 0 | 0 |
| cv-evidence-base | 8 | 8 | 0 | 13 | 0 | 0 |
| excalidraw-diagram | 49 | 1 | 0 | 0 | 0 | 4 |
| frontier-rounds | 2 | 0 | 2 | 1 | 0 | 0 |
| hook-and-human | 3 | 1 | 2 | 9 | 0 | 0 |
| markdown-converter | 2 | 1 | 1 | 0 | 0 | 0 |
| nano-banana-pro-json | 6 | 1 | 25 | 4 | 0 | 1 |
| pg-capacity | 5 | 1 | 5 | 0 | 0 | 1 |
| readability | 4 | 2 | 2 | 14 | 0 | 1 |
| report-builder | 4 | 4 | 3 | 4 | 0 | 1 |
| social-image-prep | 1 | 0 | 1 | 1 | 0 | 0 |
| source-snapshot | 3 | 2 | 4 | 9 | 0 | 1 |
| spec-ready | 11 | 16 | 2 | 5 | 0 | 6 |
| spec-to-tickets | 9 | 28 | 1 | 6 | 0 | 3 |
| terraform-registry | 3 | 8 | 3 | 5 | 0 | 1 |
| terragrunt-skill | 39 | 37 | 6 | 14 | 0 | 6 |
| tofu-registry | 6 | 1 | 4 | 2 | 0 | 3 |
| travel-planning | 2 | 1 | 0 | 3 | 0 | 0 |
| ux-audit | 2 | 4 | 1 | 0 | 0 | 0 |

## adr-author

**✅ Translated mechanically**
- `SKILL.md` L2: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L39: path: ~/.claude/skills -> ~/.vibe/plugins/vibe-skills/skills/skills
- `SKILL.md` L99: path: $HOME/.claude/skills/adr-author -> ~/.vibe/plugins/vibe-skills/skills/adr-author
- `SKILL.md` L99: path: $HOME/.agents/skills/adr-author -> ~/.vibe/plugins/vibe-skills/skills/adr-author

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L22: frontier-rounds: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L157: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `adr-author/scripts/check_record.py` — reads argv paths (--adr-dir, --against, --baseline, --cached, --confirmed, --exclude-standard, --intended, --json, --others, --repo, --sources); stdout only; third-party imports: records — verify available in sandbox or pip install
- `adr-author/scripts/records.py` — reads argv paths; stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `references/amend.md`, `references/example-adr.md`, `references/writing-guide.md`, `scripts/check_record.py`, `scripts/records.py`
Files skipped: `evals/README.md`, `evals/build_fixtures.py`, `evals/evals.json`, `evals/make_routing_cases.py`, `evals/reader-grader.md`, `evals/routing.json`, `evals/run_cases.sh`, `tests/test_build_fixtures.py`, `tests/test_check_record.py`, `tests/test_compare.py`, `tests/test_publish_gate.py`, `tests/test_records.py`, `tests/test_review_fixes.py`, `tests/test_routing_cases.py`, `tests/test_skill_contract.py`, `tests/test_sources.py`

## azadvertizer

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L111: path: ~/.claude/skills/azadvertizer -> ~/.vibe/plugins/vibe-skills/skills/azadvertizer
- `SKILL.md` L129: path: $HOME/.claude/skills/azadvertizer -> ~/.vibe/plugins/vibe-skills/skills/azadvertizer
- `SKILL.md` L137: path: $HOME/.claude/skills/azadvertizer -> ~/.vibe/plugins/vibe-skills/skills/azadvertizer

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L57: terragrunt-skill: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L58: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase
- `SKILL.md` L216: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L285: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase
- `SKILL.md` L285: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `azadvertizer/scripts/azadvertizer.py` — reads argv paths (--cache-dir, --fields, --force, --limit, --max-age-days, --name, --offline, --offset, --only, --refresh, --split, --where); writes argv-specified files; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `scripts/azadvertizer.py`
Files skipped: `evals/eval.json`, `evals/fixtures/polPolsetRole.json`, `evals/fixtures/polPolsetRole.meta.json`, `evals/fixtures/vscodeIndex.json`, `evals/fixtures/vscodeIndex.meta.json`, `evals/grade.py`

## business-plan

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L30: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L149: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `business-plan/scripts/financials.py` — reads argv paths; stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `pyproject.toml`, `references/section-guides.md`, `scripts/financials.py`, `uv.lock`
Files skipped: `evals/evals.json`, `tests/test_financials.py`

## clear-and-human

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L5: frontmatter: allowed-tools (Read, Write, Edit, Grep, Glob, AskUserQuestion) dropped; Claude tool names, and Vibe does not enforce the key
- `README.md` L174: path: ~/.claude/skills/clear-and-human -> ~/.vibe/plugins/vibe-skills/skills/clear-and-human
- `README.md` L175: path: ~/.claude/skills/clear-and-human -> ~/.vibe/plugins/vibe-skills/skills/clear-and-human
- `README.md` L176: path: ~/.claude/skills/clear-and-human -> ~/.vibe/plugins/vibe-skills/skills/clear-and-human
- `README.md` L177: path: ~/.claude/skills/clear-and-human -> ~/.vibe/plugins/vibe-skills/skills/clear-and-human
- `SKILL.md` L125: path: ~/.claude/skills/clear-and-human -> ~/.vibe/plugins/vibe-skills/skills/clear-and-human

**⚠ Needs agent judgement (Phase 2)**
- `references/channels.md` L42: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `clear-and-human/scripts/fidelity_check.py` — reads argv paths (--json, --names); stdout only; stdlib only, runs under plain python3
- `clear-and-human/scripts/register_report.py` — reads argv paths (--against, --baseline, --json, --stance); stdout only; stdlib only, runs under plain python3
- `clear-and-human/scripts/ste_check.py` — reads argv paths (--json, --kind); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `WRITING_CONTEXT.md`, `references/ai-patterns.md`, `references/channels.md`, `references/elements-of-style.md`, `references/provenance.md`, `references/self-check.md`, `references/ste-mode.md`, `scripts/fidelity_check.py`, `scripts/register_report.py`, `scripts/ste_check.py`
Files skipped: `evals/README.md`, `evals/evals.json`, `tests/test_fidelity_check.py`, `tests/test_register_report.py`, `tests/test_ste_check.py`

## convert-to-webp

**✅ Translated mechanically**
- `SKILL.md` L3: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`
Files skipped: (none)

## cv-and-human

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L79: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L79: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L90: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L91: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L67: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L181: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L193: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L203: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L308: Haiku: Claude model name; drop or genericise for Vibe
- `references/deslop-cv.md` L9: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L19: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L23: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L23: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L25: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L96: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L116: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/deslop-cv.md` L118: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/linkedin-profile.md` L375: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/linkedin-profile.md` L376: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/measured-scorer.md` L62: markdown-converter: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/measured-scorer.md` L87: Haiku: Claude model name; drop or genericise for Vibe
- `references/measured-scorer.md` L100: haiku: Claude model name; drop or genericise for Vibe
- `references/red-team.md` L54: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase
- `references/red-team.md` L116: Haiku: Claude model name; drop or genericise for Vibe
- `references/worked-example.md` L52: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `cv-and-human/scripts/ats_adversarial_loop.py` — reads argv paths (--cv, --min-successful, --out, --runs, --scorer-cmd); writes argv-specified files; stdlib only, runs under plain python3
- `cv-and-human/scripts/li_profile_check.py` — reads argv paths (--json); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `pyproject.toml`, `references/ats-mechanics.md`, `references/deslop-cv.md`, `references/linkedin-profile.md`, `references/measured-scorer.md`, `references/parseability-checklist.md`, `references/red-team.md`, `references/regional-formats.md`, `references/worked-example.md`, `scripts/ats_adversarial_loop.py`, `scripts/li_profile_check.py`, `uv.lock`
Files skipped: `evals/evals.json`, `tests/test_li_profile_check.py`, `tests/test_skill_contract.py`

## cv-cover-letter

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L75: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L85: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L86: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L99: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L110: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L119: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L122: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L15: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L119: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L140: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L162: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L173: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L179: cv-evidence-base: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `README.md`, `SKILL.md`, `references/evidence.md`
Files skipped: `evals/grade.py`

## cv-evidence-base

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L60: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L70: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L77: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L89: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L90: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L90: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L92: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L97: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L131: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L133: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L136: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L136: hook-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L299: cv-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `README.md`, `SKILL.md`, `assets/action-ledger-template.md`, `assets/evidence-base-template.md`, `pyproject.toml`, `references/archetypes.md`, `references/question-bank.md`, `uv.lock`
Files skipped: `evals/evals.json`, `evals/fixtures/alex-doyle-action-ledger.md`, `evals/fixtures/alex-doyle-cv.md`, `evals/fixtures/nontech-cv.md`, `evals/fixtures/sandra-action-ledger.md`, `evals/fixtures/sandra-evidence-base.md`, `evals/fixtures/sandra-session2-answers.md`, `tests/test_skill_contract.py`

## excalidraw-diagram

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `excalidraw-diagram/references/render_excalidraw.py` — reads argv paths (--output, --scale, --width); writes argv-specified files; stdlib only, runs under plain python3
- `excalidraw-diagram/references/scripts/place_icon.py` — reads argv paths (--anchor, --diagram, --icon, --icon-json, --label, --library, --scale); writes argv-specified files; stdlib only, runs under plain python3
- `excalidraw-diagram/references/scripts/split_library.py` — reads argv paths; writes argv-specified files; stdlib only, runs under plain python3
- `excalidraw-diagram/references/scripts/vendor.sh` — reads argv paths; stdout only; stdlib only, runs under plain python3

Files copied: `.gitignore`, `README.md`, `SKILL.md`, `references/color-palette.md`, `references/design-patterns.md`, `references/element-templates.md`, `references/examples/README.md`, `references/examples/cicd-pipeline.excalidraw`, `references/examples/cicd-pipeline.png`, `references/examples/oauth-authcode-flow.excalidraw`, `references/examples/oauth-authcode-flow.png`, `references/json-schema.md`, `references/libraries/README.md`, `references/pyproject.toml`, `references/render_excalidraw.py`, `references/render_template.html`, `references/scripts/build.mjs`, `references/scripts/place_icon.py`, `references/scripts/split_library.py`, `references/scripts/vendor.sh`, `references/using-icons.md`, `references/uv.lock`, `references/vendor/VERSION`, `references/vendor/bundle.lock.json`, `references/vendor/fonts/Assistant/Assistant-Bold.woff2`, `references/vendor/fonts/Assistant/Assistant-Medium.woff2`, `references/vendor/fonts/Assistant/Assistant-Regular.woff2`, `references/vendor/fonts/Assistant/Assistant-SemiBold.woff2`, `references/vendor/fonts/Cascadia/CascadiaCode-Regular.woff2`, `references/vendor/fonts/ComicShanns/ComicShanns-Regular-279a7b317d12eb88de06167bd672b4b4.woff2`, `references/vendor/fonts/ComicShanns/ComicShanns-Regular-6e066e8de2ac57ea9283adb9c24d7f0c.woff2`, `references/vendor/fonts/ComicShanns/ComicShanns-Regular-dc6a8806fa96795d7b3be5026f989a17.woff2`, `references/vendor/fonts/ComicShanns/ComicShanns-Regular-fcb0fc02dcbee4c9846b3e2508668039.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-349fac6ca4700ffec595a7150a0d1e1d.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-3f2c5db56cc93c5a6873b1361d730c16.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-41b173a47b57366892116a575a43e2b6.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-623ccf21b21ef6b3a0d87738f77eb071.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-a88b72a24fb54c9f94e3b5fdaa7481c9.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-b9dcf9d2e50a1eaf42fc664b50a3fd0d.woff2`, `references/vendor/fonts/Excalifont/Excalifont-Regular-be310b9bcd4f1a43f571c46df7809174.woff2`, `references/vendor/fonts/Liberation/LiberationSans-Regular.woff2`, `references/vendor/fonts/Lilita/Lilita-Regular-i7dPIFZ9Zz-WBtRtedDbYE98RXi4EwSsbg.woff2`, `references/vendor/fonts/Lilita/Lilita-Regular-i7dPIFZ9Zz-WBtRtedDbYEF8RXi4EwQ.woff2`, `references/vendor/fonts/Nunito/Nunito-Regular-XRXI3I6Li01BKofiOc5wtlZ2di8HDIkhdTA3j6zbXWjgevT5.woff2`, `references/vendor/fonts/Nunito/Nunito-Regular-XRXI3I6Li01BKofiOc5wtlZ2di8HDIkhdTQ3j6zbXWjgeg.woff2`, `references/vendor/fonts/Nunito/Nunito-Regular-XRXI3I6Li01BKofiOc5wtlZ2di8HDIkhdTk3j6zbXWjgevT5.woff2`, `references/vendor/fonts/Nunito/Nunito-Regular-XRXI3I6Li01BKofiOc5wtlZ2di8HDIkhdTo3j6zbXWjgevT5.woff2`, `references/vendor/fonts/Nunito/Nunito-Regular-XRXI3I6Li01BKofiOc5wtlZ2di8HDIkhdTs3j6zbXWjgevT5.woff2`, `references/vendor/fonts/Virgil/Virgil-Regular.woff2`
Files skipped: `references/tests/test_bundle_fetch.py`

## frontier-rounds

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L5: frontmatter: allowed-tools (Read, Grep, Glob, AskUserQuestion, Agent) dropped; Claude tool names, and Vibe does not enforce the key

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L44: haiku: Claude model name; drop or genericise for Vibe

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `README.md`, `SKILL.md`
Files skipped: (none)

## hook-and-human

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L5: frontmatter: allowed-tools (Read, Write, Edit, Grep, Glob, AskUserQuestion) dropped; Claude tool names, and Vibe does not enforce the key

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L11: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L13: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L25: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L35: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L37: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L68: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L70: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L74: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/channels-marketing.md` L28: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`, `references/channels-marketing.md`, `references/frameworks.md`
Files skipped: `evals.json`

## markdown-converter

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`, `references/python-api.md`
Files skipped: `evals/evals.json`

## nano-banana-pro-json

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L19: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `README.md` L23: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `README.md` L28: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L17: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L28: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L58: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L75: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L127: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L133: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L186: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L199: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L216: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L268: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L290: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L304: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L310: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L329: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L336: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L346: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `SKILL.md` L356: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `references/infographics-diagrams.md` L59: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `references/logo-brand-identity.md` L90: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `references/product-marketing.md` L58: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json
- `references/product-marketing.md` L72: path: ~/.claude/skills/nano-banana-pro-json -> ~/.vibe/plugins/vibe-skills/skills/nano-banana-pro-json

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L103: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L118: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/infographics-diagrams.md` L16: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/infographics-diagrams.md` L85: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `nano-banana-pro-json/scripts/generate_image.py` — reads argv paths (--api-key, --aspect-ratio, --filename, --input-image, --json-config, --model, --photorealistic, --prompt, --quality, --resolution, --style-preset, --webp); stdout only; PEP 723 inline deps: google-genai>=1.0.0, pillow>=10.0.0 — sandbox: pip install them, run with python3

Files copied: `README.md`, `SKILL.md`, `references/infographics-diagrams.md`, `references/logo-brand-identity.md`, `references/product-marketing.md`, `scripts/generate_image.py`
Files skipped: `tests/test_model_choice.py`

## pg-capacity

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L86: path: $HOME/.claude/skills/pg-capacity -> ~/.vibe/plugins/vibe-skills/skills/pg-capacity
- `README.md` L210: path: ~/.claude/skills -> ~/.vibe/plugins/vibe-skills/skills/skills
- `SKILL.md` L48: path: $HOME/.claude/skills/pg-capacity -> ~/.vibe/plugins/vibe-skills/skills/pg-capacity
- `SKILL.md` L48: path: $HOME/.agents/skills/pg-capacity -> ~/.vibe/plugins/vibe-skills/skills/pg-capacity

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `pg-capacity/pg_capacity.py` — reads argv paths (--allow-privileged-role, --dsn-env, --env-file, --extra-reserved, --interval, --json, --keepalive, --latency-ms, --max-connections, --poll, --pool, --rate, --reserved, --superuser-reserved); stdout only; PEP 723 inline deps:  — sandbox: pip install them, run with python3

Files copied: `.gitignore`, `README.md`, `SKILL.md`, `pg_capacity.py`, `references/platforms.md`
Files skipped: `tests/test_pg_capacity.py`

## readability

**✅ Translated mechanically**
- `README.md` L19: path: $HOME/.claude/skills/readability -> ~/.vibe/plugins/vibe-skills/skills/readability
- `SKILL.md` L41: path: $HOME/.claude/skills/readability -> ~/.vibe/plugins/vibe-skills/skills/readability

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L28: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L22: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L75: general-purpose: Claude agent type; Vibe Code spawns a generic subagent or a custom one
- `SKILL.md` L76: sonnet: Claude model name; drop or genericise for Vibe
- `SKILL.md` L99: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L140: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L141: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L143: ghost-publish: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L146: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L156: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L89: sonnet: Claude model name; drop or genericise for Vibe
- `references/evidence.md` L95: check.sh: host repo pipeline script; port it too or drop the reference
- `references/evidence.md` L96: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L126: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `readability/scripts/cohesion_report.py` — reads argv paths (--json, --terms, --top); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `references/evidence.md`, `scripts/cohesion_report.py`
Files skipped: `evals/evals.json`, `tests/test_cohesion_report.py`

## report-builder

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L30: path: ~/.claude/skills/report-builder -> ~/.vibe/plugins/vibe-skills/skills/report-builder
- `SKILL.md` L40: path: $HOME/.claude/skills/report-builder -> ~/.vibe/plugins/vibe-skills/skills/report-builder

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L114: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L115: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L116: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L120: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `report-builder/scripts/render.py` — reads argv paths (--data, --out, --template, --title); writes argv-specified files; PEP 723 inline deps: jinja2>=3.1 — sandbox: pip install them, run with python3

Files copied: `README.md`, `SKILL.md`, `assets/report-template.html.j2`, `scripts/render.py`
Files skipped: `evals/evals.json`, `evals/fixtures/spend.json`, `evals/fixtures/tests.csv`, `evals/grade.py`

## social-image-prep

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L86: nano-banana-pro-json: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`
Files skipped: (none)

## source-snapshot

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L94: path: ~/.claude/skills/source-snapshot -> ~/.vibe/plugins/vibe-skills/skills/source-snapshot
- `SKILL.md` L104: path: $HOME/.claude/skills/source-snapshot -> ~/.vibe/plugins/vibe-skills/skills/source-snapshot
- `SKILL.md` L106: path: $HOME/.claude/skills/source-snapshot -> ~/.vibe/plugins/vibe-skills/skills/source-snapshot

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L10: WebFetch: Claude tool name; Vibe Code's equivalent is not documented, rephrase
- `README.md` L33: markdown-converter: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L82: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L13: WebFetch: Claude tool name; Vibe Code's equivalent is not documented, rephrase
- `SKILL.md` L20: WebFetch: Claude tool name; Vibe Code's equivalent is not documented, rephrase
- `SKILL.md` L20: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L20: c7search: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L42: markdown-converter: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L141: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `source-snapshot/scripts/snapshot.py` — reads argv paths (--content-type, --format, --have, --md, --out, --pinned-version, --retrieved-at); writes argv-specified files; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `scripts/snapshot.py`
Files skipped: `evals/eval.json`, `evals/grade.py`

## spec-ready

**✅ Translated mechanically**
- `SKILL.md` L2: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L54: path: ~/.codex/sessions -> ~/.vibe/plugins/vibe-skills/skills/sessions

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L9: Haiku: Claude model name; drop or genericise for Vibe
- `README.md` L64: Opus: Claude model name; drop or genericise for Vibe
- `SKILL.md` L85: adr-author: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L87: use-linearis: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L93: Haiku: Claude model name; drop or genericise for Vibe

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `spec-ready/hooks/guard.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `spec-ready/scripts/check_sources.py` — reads argv paths (--spec); stdout only; stdlib only, runs under plain python3
- `spec-ready/scripts/gate.py` — reads argv paths (--answer, --answers, --answers-from, --item, --out, --proposals, --quote, --reason, --repo, --turn); writes argv-specified files; third-party imports: items, transcripts, verifiers — verify available in sandbox or pip install
- `spec-ready/scripts/items.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `spec-ready/scripts/transcripts.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `spec-ready/scripts/verifiers.py` — reads argv paths (--disable-slash-commands, --model, --no-session-persistence, --output-format, --setting-sources, --strict-mcp-config, --system-prompt, --tools); stdout only; third-party imports: items, transcripts — verify available in sandbox or pip install

Files copied: `README.md`, `SKILL.md`, `hooks/guard.py`, `references/boundary-questions.md`, `references/prd-template.md`, `references/spec-template.md`, `scripts/check_sources.py`, `scripts/gate.py`, `scripts/items.py`, `scripts/transcripts.py`, `scripts/verifiers.py`
Files skipped: `evals/README.md`, `evals/build_fixtures.py`, `evals/evals.json`, `evals/make_routing_cases.py`, `evals/routing.json`, `evals/run_cases.sh`, `tests/test_build_fixtures.py`, `tests/test_check_sources.py`, `tests/test_gate.py`, `tests/test_guard.py`, `tests/test_items.py`, `tests/test_publish_gate.py`, `tests/test_routing_cases.py`, `tests/test_skill_contract.py`, `tests/test_transcripts.py`, `tests/test_verifiers.py`

## spec-to-tickets

**✅ Translated mechanically**
- `SKILL.md` L2: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L17: spec-ready: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L43: Opus: Claude model name; drop or genericise for Vibe
- `SKILL.md` L31: spec-ready: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L84: use-linearis: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/rules.md` L46: spec-ready: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/tickets-format.md` L28: spec-ready: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `spec-to-tickets/scripts/check_tickets.py` — reads argv paths (--quote, --rule, --slice, --tickets, --turn); writes argv-specified files; third-party imports: spec_ready_link, tickets_md — verify available in sandbox or pip install
- `spec-to-tickets/scripts/spec_ready_link.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `spec-to-tickets/scripts/tickets_md.py` — reads argv paths; stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `references/dsdm.md`, `references/rules.md`, `references/tickets-format.md`, `references/worked-example.md`, `scripts/check_tickets.py`, `scripts/spec_ready_link.py`, `scripts/tickets_md.py`
Files skipped: `evals/README.md`, `evals/build_fixtures.py`, `evals/evals.json`, `evals/fixtures/breakdown-horizontal.md`, `evals/fixtures/breakdown-rota.md`, `evals/fixtures/dictation/prd.md`, `evals/fixtures/dictation/readiness.json`, `evals/fixtures/dictation/spec.md`, `evals/fixtures/issues/001-dictation-end-to-end.md`, `evals/fixtures/issues/002-hotkey.md`, `evals/fixtures/issues/003-spoken-punctuation.md`, `evals/fixtures/rota/prd.md`, `evals/fixtures/rota/spec.md`, `evals/make_routing_cases.py`, `evals/routing.json`, `evals/run_cases.sh`, `tests/test_build_fixtures.py`, `tests/test_checks.py`, `tests/test_cli.py`, `tests/test_heading_forms.py`, `tests/test_layers_from.py`, `tests/test_publish_gate.py`, `tests/test_review_fixes.py`, `tests/test_routing_cases.py`, `tests/test_skill_contract.py`, `tests/test_specifics.py`, `tests/test_t4_fixes.py`, `tests/test_tickets_md.py`

## terraform-registry

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L41: path: $HOME/.claude/skills/terraform-registry -> ~/.vibe/plugins/vibe-skills/skills/terraform-registry
- `SKILL.md` L41: path: $HOME/.agents/skills/terraform-registry -> ~/.vibe/plugins/vibe-skills/skills/terraform-registry

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L96: source-snapshot: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L154: source-snapshot: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L172: source-snapshot: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L212: source-snapshot: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L214: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `terraform-registry/registry_helper.py` — reads argv paths (--block, --cache-dir, --data-source, --fields, --filter, --format, --host, --limit, --max-age-hours, --namespace, --offline, --provider, --refresh, --version); writes argv-specified files; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `registry_helper.py`
Files skipped: `evals/eval.json`, `evals/fixtures/cache/v1_modules_Azure_avm-res-keyvault-vault_azurerm.json`, `evals/fixtures/cache/v1_modules_example-deprecated_network_google.json`, `evals/fixtures/cache/v1_modules_search__limit=5&provider=aws&q=vpc.e5ea5396dc3e.json`, `evals/fixtures/cache/v1_modules_terraform-aws-modules_eks_aws_21.30.2.json`, `evals/fixtures/cache/v1_modules_terraform-google-modules_network_google.json`, `evals/grade.py`, `tests/test_registry_helper.py`

## terragrunt-skill

**✅ Translated mechanically**
- `SKILL.md` L2: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L197: path: ~/.claude/skills -> ~/.vibe/plugins/vibe-skills/skills/skills
- `README.md` L216: path: ~/.claude/skills -> ~/.vibe/plugins/vibe-skills/skills/skills
- `SKILL.md` L485: path: ~/.claude/skills/terragrunt-skill -> ~/.vibe/plugins/vibe-skills/skills/terragrunt-skill
- `SKILL.md` L490: path: ~/.claude/skills/terragrunt-skill -> ~/.vibe/plugins/vibe-skills/skills/terragrunt-skill
- `SKILL.md` L495: path: ~/.claude/skills/terragrunt-skill -> ~/.vibe/plugins/vibe-skills/skills/terragrunt-skill

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L165: c7search: sibling skill not ported to vibe-skills; adjust reference
- `README.md` L165: c7search: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L172: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L174: c7search: sibling skill not ported to vibe-skills; adjust reference
- `README.md` L174: c7search: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L386: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/advanced-examples.md` L289: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/advanced-examples.md` L342: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/advanced-examples.md` L390: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/best-practices.md` L155: dev-fleet: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/best-practices.md` L960: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/error-patterns.md` L379: check.sh: host repo pipeline script; port it too or drop the reference
- `references/error-patterns.md` L2050: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/hcl-blocks.md` L1090: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `terragrunt-skill/scripts/detect_custom_resources.py` — reads argv paths (--format); stdout only; stdlib only, runs under plain python3
- `terragrunt-skill/scripts/make_banner.py` — reads argv paths (--check, --svg-only); writes argv-specified files; stdlib only, runs under plain python3
- `terragrunt-skill/scripts/preflight.py` — reads argv paths (--strict, --version); stdout only; stdlib only, runs under plain python3
- `terragrunt-skill/scripts/run_ci_checks.sh` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `terragrunt-skill/scripts/scan_pre10.py` — reads argv paths (--all, --path, --terragrunt-flag, --terragrunt-quiet); stdout only; stdlib only, runs under plain python3
- `terragrunt-skill/scripts/validate.sh` — reads argv paths (--help, --strict-mode); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `images/banner.svg`, `images/banner.svg.tmpl`, `images/banner.webp`, `images/social-preview.png`, `images/two-accounts-many-regions.excalidraw`, `images/two-accounts-many-regions.webp`, `references/advanced-examples.md`, `references/architecture-patterns.md`, `references/azure-backend.md`, `references/best-practices.md`, `references/cicd.md`, `references/cli-reference.md`, `references/error-patterns.md`, `references/functions.md`, `references/hcl-blocks.md`, `references/scale-and-performance.md`, `scripts/detect_custom_resources.py`, `scripts/make_banner.py`, `scripts/preflight.py`, `scripts/run_ci_checks.sh`, `scripts/scan_pre10.py`, `scripts/validate.sh`, `templates/backends/aws-s3-backend-advanced.hcl`, `templates/backends/aws-s3-backend.hcl`, `templates/backends/azure-blob-backend-advanced.hcl`, `templates/backends/azure-blob-backend.hcl`, `templates/backends/gcp-gcs-backend-advanced.hcl`, `templates/backends/gcp-gcs-backend.hcl`, `templates/catalog/terragrunt.hcl`, `templates/child/terragrunt.hcl`, `templates/env/env.hcl`, `templates/module/terragrunt.hcl`, `templates/providers/aws-generate-provider.hcl`, `templates/providers/azure-generate-provider.hcl`, `templates/providers/gcp-generate-provider.hcl`, `templates/root/root.hcl`, `templates/stack/terragrunt.stack.hcl`
Files skipped: `evals/.gitignore`, `evals/README.md`, `evals/RESULTS.md`, `evals/adjudications.json`, `evals/build_arms.py`, `evals/cases/1.txt`, `evals/cases/10.txt`, `evals/cases/11.txt`, `evals/cases/12.txt`, `evals/cases/2.txt`, `evals/cases/3.txt`, `evals/cases/4.txt`, `evals/cases/5.txt`, `evals/cases/6.txt`, `evals/cases/7.txt`, `evals/cases/8.txt`, `evals/cases/9.txt`, `evals/eval.json`, `evals/grade.py`, `evals/grade_negative.py`, `evals/grade_routing.py`, `evals/matrix.sh`, `evals/matrix_model.sh`, `evals/matrix_routing.sh`, `evals/routing.json`, `evals/run.sh`, `evals/run_model.py`, `evals/run_routing.sh`, `tests/test_detect_custom_resources.py`, `tests/test_error_patterns.py`, `tests/test_eval_grade.py`, `tests/test_grade_negative.py`, `tests/test_grade_routing.py`, `tests/test_make_banner.py`, `tests/test_preflight.py`, `tests/test_run_model.py`, `tests/test_validate_sh.py`

## tofu-registry

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `README.md` L126: path: ~/.claude/skills -> ~/.vibe/plugins/vibe-skills/skills/skills
- `SKILL.md` L26: path: $HOME/.claude/skills/tofu-registry -> ~/.vibe/plugins/vibe-skills/skills/tofu-registry
- `SKILL.md` L26: path: $HOME/.agents/skills/tofu-registry -> ~/.vibe/plugins/vibe-skills/skills/tofu-registry

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L104: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L188: terraform-registry: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `tofu-registry/scripts/live_check.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `tofu-registry/scripts/schema_check.py` — reads argv paths; stdout only; stdlib only, runs under plain python3
- `tofu-registry/tofu_registry.py` — reads argv paths (--block, --cache-dir, --data-source, --fields, --filter, --format, --limit, --max-age-hours, --offline, --provider, --raw, --refresh, --schema, --section, --type, --version); writes argv-specified files; stdlib only, runs under plain python3

Files copied: `.gitignore`, `README.md`, `SKILL.md`, `scripts/live_check.py`, `scripts/schema_check.py`, `tofu_registry.py`
Files skipped: `tests/test_tofu_registry.py`

## travel-planning

**✅ Translated mechanically**
- (none)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L14: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L27: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L263: report-builder: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `README.md`, `SKILL.md`
Files skipped: `evals/evals.json`

## ux-audit

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `README.md`, `SKILL.md`
Files skipped: `evals/evals.json`, `evals/fixtures/page-card.html`, `evals/fixtures/page-with-faults.html`, `evals/grade.py`


**--strict FAILED**: 138 judgement item(s), 0 unportable item(s) remain.