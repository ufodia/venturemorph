<p align="center">
  <img src="docs/studio.svg" width="100%" alt="Venturemorph revisits a referral plan and proposes testing restaurant purchasing approvals before a rename.">
</p>

<p align="center">
  <a href="https://ufodia.github.io/venturemorph/">Visual walkthrough</a> ·
  <a href="#install-in-claude-code">Install</a> ·
  <a href="#a-fictional-before-and-after">Example</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#use-with-chatgpt-and-other-agents">ChatGPT &amp; other agents</a> ·
  <a href="docs/compatibility.md">Compatibility</a>
</p>

# Venturemorph

**What would change your mind about the next product move?**

Venturemorph is an agent skill for founders and product teams. It compares new evidence with earlier advice and recommends what to keep, revise or retire across product, growth and brand.

Consider **PocketMeal**, a fictional meal planner. A shopping-list prototype has shipped. Conversations with restaurants point to slow purchasing approvals. **Test whether staff can complete an approval unaided before investing in a new name.** The interviews alone leave demand uncertain.

```text
$venturemorph We planned a consumer referral test for PocketMeal.
Our restaurant pilots now report approval delays. Revisit that plan,
design one measurable experiment and say whether to keep the name.
```

After cloning, open [site/index.html](site/index.html) in your browser for the local walkthrough.

<p align="center">
  <a href="https://github.com/ufodia/venturemorph/actions/workflows/checks.yml"><img src="https://github.com/ufodia/venturemorph/actions/workflows/checks.yml/badge.svg" alt="Validate distribution"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-334155" alt="License: MIT"></a>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/format-Agent%20Skills-5263A6" alt="Format: Agent Skills"></a>
  <a href="docs/compatibility.md"><img src="https://img.shields.io/badge/instructions-portable-54736B" alt="Portable instructions"></a>
</p>

## What you get

| Review the change | Choose the next move | Carry the context |
| --- | --- | --- |
| See what changed, what still holds, and which earlier recommendations to **keep, revise, or retire**. | Get **up to three prioritized improvements** tied to the product, its growth constraint, and the evidence available. | Keep evidence, decisions, open questions, and prior advice in a **portable project state** for the next review. |

- **One measurable experiment:** a hypothesis, target audience, primary metric, measurement window, and decision rule. Missing baselines stay unknown.
- **A brand verdict:** **keep**, **evolve**, or **rename**, with reasoning about the name, positioning, and personality. Unnamed projects receive positioning and character guidance without an invented existing-name verdict.

> **Evidence stays visible.** Planned is distinct from shipped, hypothesis from fact, and proposed from accepted. A recommendation becomes your decision only when you accept it.

An activation rate can rise while every channel performs worse. [Check the audience mix](skills/venturemorph/references/growth-and-experiments.md#check-whether-the-audience-mix-reversed-the-trend) by hand or with the optional CSV calculator before expanding a rollout.

**Did growth hide customer losses?** In a fictional pilot, paying accounts grow from 100 to 110. Of those 110, 23 are new and seven returned after being inactive at the start. [Trace the starting cohort](skills/venturemorph/references/growth-and-experiments.md#trace-the-starting-cohort) to see why 80% retention misses an 85% expansion target and when seven unresolved matches could change the decision.

The instructions prohibit invented performance numbers, unsupported or unscoped availability claims, and promises of a perfect or unique strategy. Real domain and handle checks are reported with their source, time, and scope.

## How it works

![The Venturemorph decision cycle](docs/images/venturemorph-cycle.svg)

Bring the current evidence and your latest project state. Venturemorph compares the change, revisits the advice, and proposes priorities and an experiment. Record what you accept, keep unresolved questions open, and bring the updated state to the next review.

The core skill requires **no Python runtime, API key, or hosted service**. Host tools determine whether it can read files, browse sources, or save state. Without those capabilities, provide the evidence manually and save the returned state yourself.

## Install in Claude Code

Copy the skill directory into your personal Claude Code skills directory for local sessions. These examples stop if the destination already exists, so an existing installation is not overwritten. Cloud and Cowork sessions have separate loading rules; see the [official documentation](https://code.claude.com/docs/en/skills).

<details>
<summary><strong>Choose Bash or PowerShell</strong></summary>

### Bash

```bash
(
  set -eu
  git clone https://github.com/ufodia/venturemorph.git
  cd venturemorph
  skill_target="$HOME/.claude/skills/venturemorph"
  if [ -e "$skill_target" ] || [ -L "$skill_target" ]; then
    printf '%s\n' "Already exists: $skill_target. Review it before updating."
    exit 1
  fi
  mkdir -p "$HOME/.claude/skills"
  cp -R skills/venturemorph "$skill_target"
)
```

### PowerShell

```powershell
git clone https://github.com/ufodia/venturemorph.git
if ($LASTEXITCODE -ne 0) { throw 'Clone failed. Resolve it before continuing.' }
Set-Location venturemorph -ErrorAction Stop
$skillParent = Join-Path $HOME '.claude/skills'
$skillTarget = Join-Path $skillParent 'venturemorph'
if (Test-Path -LiteralPath $skillTarget) {
    throw "Already exists: $skillTarget. Review it before updating."
}
New-Item -ItemType Directory -Path $skillParent -Force -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath 'skills/venturemorph' -Destination $skillTarget -Recurse -ErrorAction Stop
```

</details>

Open Claude Code in the project you want to review and invoke the skill:

```text
/venturemorph Review this project. Compare the current product and evidence
with our previous state, revisit prior advice, and give me three priorities,
one measurable experiment, and a keep/evolve/rename brand verdict.
```

Git is used for the installation above. Python is only needed for the optional state checker, calculators and repository tests.

**Claude Code plugin**

~~~text
/plugin marketplace add ufodia/venturemorph
/plugin install venturemorph@venturemorph
~~~

Invoke `/venturemorph:venturemorph`. Choose one Claude Code installation method to avoid loading duplicate copies.

To [update the plugin](https://code.claude.com/docs/en/plugins/install), run `claude plugin update venturemorph@venturemorph` in your terminal, then `/reload-plugins` in the session. This repository uses the Git revision as the plugin version. Claude Code may warn about the omitted version during validation.

## Start with the evidence you have

Share your current product, audience, shipped features, planned work, known bottleneck, brand name and personality, and any observations or measurements. Include the latest project-state file if one exists. If you are starting with an idea, say so; untested assumptions remain hypotheses.

```text
Use Venturemorph to evolve PocketMeal. We started with meal planning for
individuals, but are exploring purchasing workflows for small restaurants.
The shopping-list prototype is shipped; supplier ordering is only planned.
Pilot conversations mention approval delays, but we have no conversion
baseline. Compare this with our previous state and revisit the referral
recommendation. We have not accepted the proposed rename.
```

<details>
<summary><strong>More ways to ask</strong></summary>

These are natural-language request intents, not CLI subcommands:

| Intent | Ask for |
| --- | --- |
| **Review** | Assess the current product, growth constraint, and brand together. |
| **Evolve** | Compare a change with the previous state and reconsider earlier advice. |
| **Grow** | Find the most useful growth bottleneck to investigate next. |
| **Brand** | Evaluate the name, positioning, and personality; decide keep, evolve, or rename. |
| **Experiment** | Turn a priority into one measured test with a decision rule. |
| **Handoff** | Prepare the latest state and unresolved decisions for another session or platform. |

</details>

## A fictional before-and-after

**PocketMeal is an illustrative project, not a customer case study.** These are fictional inputs, not verified results.

| | Earlier state | New evidence and direction |
| --- | --- | --- |
| Product | Meal planning for individuals | A shipped shopping-list prototype; restaurant purchasing is being explored |
| Growth advice | Test a consumer referral loop | Pilot conversations suggest purchasing approvals may be the more useful problem to test |
| Brand | Friendly, personal, everyday convenience | The proposed audience needs clarity, reliability, and team coordination |
| Decisions | Consumer positioning accepted | Restaurant direction and any rename remain proposals |

**The review changes with the evidence:** revisit the consumer referral advice, investigate restaurant approvals, and test the message before committing to a pivot or rename.

<details>
<summary><strong>See the priorities, experiment, and brand verdict</strong></summary>

1. **Validate the purchasing problem:** observe how a restaurant currently requests and approves a purchase before expanding the feature set.
2. **Prototype the approval step:** use the shipped shopping-list flow to test the proposed workflow; do not describe supplier ordering as available.
3. **Rework the message for the proposed audience:** explain the purchasing use case without implying that the team has already committed to the pivot.

**Experiment:** invite relevant pilot participants to complete a purchase-approval task with a prototype. Measure unassisted task completion. Establish the baseline, sample, test window, and success threshold with the team before running the test; do not fill them with invented numbers.

**Brand verdict: evolve, provisionally.** Test a purchasing-workflow descriptor with the proposed audience before changing the name. "PocketMeal" may suggest personal meal planning; that interpretation needs customer evidence. If persistent confusion limits the validated restaurant direction, compare a rename with its transition costs. The pivot and brand update remain proposals, and any replacement name needs separate availability checks.

</details>

## Would the missing answers change the decision?

In a fictional follow-up, PocketMeal asks whether restaurants want a purchase approval step. The team agreed to test a prototype if at least 60 of its 100 eligible restaurants support it. Of 80 invited restaurants, 40 answer and 32 say yes.

| Group | Known yes | Unknown | Possible support |
| --- | ---: | ---: | ---: |
| 40 respondents | 32 | 0 | 80% |
| 80 invitees | 32 | 40 | 40–90% |
| 100 eligible restaurants | 32 | 60 | 32–92% |

**Keep the decision open.** Another 28 yes votes would reach 60. Another 33 no votes would leave at most 59. The ranges cover every possible completion of this roster. Actual adoption still needs a behavioral test.

Run the optional local calculation from the repository root with Python 3.8+ or [work it out by hand](skills/venturemorph/references/growth-and-experiments.md#bound-support-in-a-fixed-cohort). Use aggregate counts only.

```sh
python -I -B skills/venturemorph/scripts/survey_bounds.py --eligible 100 --invited 80 --responses 40 --yes 32 --threshold 60
```

## Would extra work change the priority?

Fictional PocketMeal example. Both plans meet the same quality bar this month. The team wants to maximize completed setups per staff-hour. Its early preference for A assumes six hours. Including support could raise that to ten.

| A's staff-hours | A · 120 setups | B · 90 setups in 6 hours | Higher rate |
| ---: | ---: | ---: | --- |
| 6 | 20 per hour | 15 per hour | A |
| 8 | 15 per hour | 15 per hour | Tie |
| 10 | 12 per hour | 15 per hour | B |

**Measure support time before committing.** A leads below eight hours, B above eight. If the team needs the largest total regardless of hours, this rate comparison answers a different question.

[Check the assumptions and calculate by hand](skills/venturemorph/references/evidence-and-change.md#when-effort-can-reverse-a-priority) or run the optional offline helper from the repository root with Python 3.8+.

```sh
python -I -B skills/venturemorph/scripts/compare_effort.py --same-basis --a-outcomes 120 --a-hours 6 10 --b-outcomes 90 --b-hours 6
```

The example returns `comparison = reverses` and `tie_at_a_hours = "8"`. The [bilingual guide source](site/index.html) includes an interactive version.

## Can a discount increase revenue while reducing contribution?

In this fictional example, PocketMeal considers cutting its monthly price from $20 to $16. Serving each restaurant costs $8 per month. Fixed costs stay the same.

| Scenario | Paying restaurants | Revenue | Contribution after variable costs |
| --- | ---: | ---: | ---: |
| Current | 100 | $2,000 | $1,200 |
| New price at full capacity | 140 | $2,240 | $1,120 |

**Revisit the discount.** Revenue recovers at 125 restaurants. Preserving contribution needs 150, ten beyond capacity. Even a sold-out pilot would fall $80 short per month.

[Check the assumptions by hand](skills/venturemorph/references/evidence-and-change.md#can-the-new-price-preserve-contribution) or run the optional Python 3.8+ calculator.

```sh
python -I -B skills/venturemorph/scripts/compare_price.py --same-basis --current 100 20 8 --proposed 16 8 --capacity 140
```

## Keep continuity between reviews

Store each project's state in the project being reviewed:

```text
.venturemorph/<project-id>/state.json
```

Start from [`assets/project-state.template.json`](skills/venturemorph/assets/project-state.template.json) when needed; see [the fictional populated example](skills/venturemorph/assets/project-state.example.json) for a complete protocol snapshot. This state belongs to the consumer project, not to the installed skill or this public repository. Keep it private and add `.venturemorph/` to that project's `.gitignore` unless you deliberately choose to version a sanitized record. Remove credentials, personal data, and confidential details before sharing.

For a new session, provide the latest state and the changes since it was written. For another platform, transfer the state manually with the relevant evidence. **Installing the same skill in two places does not synchronize project memory.**

## Use with ChatGPT and other agents

Venturemorph is portable as instructions. Native installation, file access, and persistence depend on the host; see [compatibility and portability](docs/compatibility.md).

For attachment-based use in ChatGPT, provide:

1. [`SKILL.md`](skills/venturemorph/SKILL.md).
2. The four files in [`references/`](skills/venturemorph/references/): evidence/change, growth/experiments, brand/naming, and state format.
3. [The review template](skills/venturemorph/assets/review.template.md) and [the state template](skills/venturemorph/assets/project-state.template.json); [the populated example](skills/venturemorph/assets/project-state.example.json) is optional.
4. Your latest project state and relevant project evidence; include the latest report if the older state omits experiment conditions.
5. [`scripts/check_state.py`](skills/venturemorph/scripts/check_state.py) only if the host can execute Python and you want automated state validation.
6. [`scripts/compare_mix.py`](skills/venturemorph/scripts/compare_mix.py) and matched aggregate counts only if you want to calculate audience and rate changes with Python.
7. [`scripts/survey_bounds.py`](skills/venturemorph/scripts/survey_bounds.py) for an optional yes/no survey check with a fixed eligible group.
8. [`scripts/compare_effort.py`](skills/venturemorph/scripts/compare_effort.py) to see when one effort estimate changes the priority.
9. [`scripts/compare_price.py`](skills/venturemorph/scripts/compare_price.py) to compare pricing thresholds with capacity.

Ask ChatGPT to follow the attached workflow. If a reference is missing, the skill returns the available review and labels the missing resource; it does not pretend to have read it. If your workspace supports native installation, install the complete `skills/venturemorph` folder according to that product's instructions.

The repository includes [`agents/openai.yaml`](skills/venturemorph/agents/openai.yaml) for ChatGPT/Codex-facing metadata. Whether a host reads that metadata, installs skills natively, or permits file writes depends on the host. Attachment-based use is a manual workflow; no universal ZIP upload or automatic cross-platform synchronization is assumed. Attachment use alone does not grant file access, browsing, or persistent memory.

## Repository layout

| Path | Purpose |
| --- | --- |
| [`skills/venturemorph/SKILL.md`](skills/venturemorph/SKILL.md) | Entry point and workflow instructions |
| [`skills/venturemorph/references/`](skills/venturemorph/references/) | Supporting review and decision guidance |
| [`skills/venturemorph/assets/`](skills/venturemorph/assets/) | Review scaffold, project-state templates, and example |
| [`skills/venturemorph/agents/`](skills/venturemorph/agents/) | Host-facing metadata |
| [`skills/venturemorph/scripts/`](skills/venturemorph/scripts/) | Optional state validation, audience mix analysis, survey bounds, effort and pricing comparisons |
| [`tests/`](tests/) | Repository checks |

<details>
<summary><strong>Validate a state file or run repository checks</strong></summary>

Validate a state file from the repository root with Python:

```bash
python skills/venturemorph/scripts/check_state.py path/to/state.json
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The checker uses Python 3.8+ and the standard library. It checks the state structure; it cannot verify whether business evidence is true or a recommendation will work.

</details>

See the [state format](skills/venturemorph/references/state-format.md) for field definitions and the [evaluation guide](docs/evaluation.md) for realistic review scenarios, quality criteria, and the limits of the checks.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for scope and validation guidance.

Format and Claude Code installation guidance were checked against the official [Claude Code skills documentation](https://code.claude.com/docs/en/skills) and [Agent Skills specification](https://agentskills.io/specification) on **2026-11-13**. Product support may change; see the compatibility notes before adapting the install to another host.

## Related project

[**IntentWeft**](https://github.com/ufodia/intentweft) helps review AI-assisted changes against project requirements, connecting findings to evidence and practical verification.

---

Released under the [MIT license](LICENSE). Copyright © 2026 [ufodia](https://github.com/ufodia).

## Support this project

<p align="center">
  <a href="https://buymeacoffee.com/ufodia">
    <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="60">
  </a>
</p>
