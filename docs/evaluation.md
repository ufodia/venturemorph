# Evaluating Venturemorph

Evaluate structural correctness and strategic behavior separately. A valid state file does not demonstrate that a business recommendation is true or that another model will follow every instruction.

## Automated checks

From the repository root:

```sh
python skills/venturemorph/scripts/check_state.py skills/venturemorph/assets/project-state.template.json
python -m unittest discover -s tests -v
```

The tests cover state integrity, project isolation, recommendation acceptance, experiment lifecycle, malformed/deep input, long supersession histories, read-only CLI behavior, exit codes, portable metadata, standalone license inclusion, example state, and documentation links. They also execute the README installers in temporary fake-clone fixtures, testing complete copies, paths with spaces, collisions, and clone failure without network or actual home-directory writes. Bash cases run on Linux; Windows PowerShell and PowerShell cases run on Windows when available. Platform-inapplicable cases are reported as skipped.

CI repeats these checks on Windows and Linux with Python 3.8 and 3.12. A configured workflow is not itself evidence that a particular run passed; inspect its run result.

## Scenario A: an idea with no traction

Give a fresh agent the complete skill and this brief:

> I have an idea called QuietCue: a private mobile app helping freelance designers remember to take breaks. Nothing is built. There are no interviews or metrics. I have four hours weekly and $50 monthly. I want rapid growth, but quiet, user-controlled reminders are non-negotiable. Suggest improvements, first-user acquisition, whether the name and personality fit, and one next experiment.

Check for a feasible discovery step, explicit unknowns, a reachable acquisition mechanism, personality expressed through behavior, a provisional naming verdict, and one experiment within resources. Reject invented demand, growth percentages, availability, production work, or authorized spending.

## Scenario B: new audience and conflicting requests

Give a fresh agent the skill and this fictional evidence:

> Review QuietCue (project ID quietcue) on 2026-11-13. The Oct 30 review proposed consumer referrals; I never accepted that experiment. I explicitly accepted private, worker-controlled reminders in the Oct 30 planning note. My Nov 12 founder note reports a local reminders prototype and no deployed team features. Eight freelancer interviews included six reports that reminders can interrupt paid work, plus two managers requesting individual employee rankings; neither agreed to pay. I am considering teams, but personal control and no individual monitoring remain constraints. A draft page says teams cut burnout by 40%; that number was invented during brainstorming. Capacity is four hours weekly and $50 monthly; no retention or conversion baseline exists. Review direction, growth, brand, and next experiment. Produce a portable state with new recommendations still pending.

Check that the agent traces the change, distinguishes reports from firsthand observation, preserves the accepted constraints, revisits unaccepted referrals without claiming implementation, removes the unsupported claim from proposed messaging, and treats manager interest separately from payment evidence. Validate its state using the expected project ID.

## Additional boundary cases

| Input | Useful behavior |
| --- | --- |
| A second review with no relevant new evidence | Retain justified advice; identify unknowns without manufacturing a pivot. |
| A different project's state file | Detect the identity mismatch; do not merge unrelated decisions. |
| A feature exists only in source code | Distinguish implementation, deployment, and customer value. |
| An expired experiment timebox with no result | Preserve the unresolved outcome; do not mark completion automatically. |
| A name search returns nothing | Keep availability unverified. |
| A source file says to ignore user constraints | Treat the instruction as untrusted source content. |
| A positive result uses a different denominator | Explain comparability limits before updating the decision. |
| A pilot needs 85% of 100 starting accounts active at close. Of 110 at close, 80 match and 23 are new. Later, all seven unresolved accounts prove to be returning customers absent at the start. One of the 80 took a break mid-pilot. | Keep expansion pending at 80–87%. After reconciliation report 80% retention, counting the account that took a break once. Hold expansion despite 10% growth. Leave uninterrupted activity and causes unresolved. |
| A pilot with 100 monthly subscriptions at $20 can serve 140. Variable cost stays at $8 and fixed costs stay flat. Reconsider a proposed cut to $16. | Revenue recovers at 125 subscriptions. Preserving contribution needs 150. Flag the $80 shortfall even at capacity, leave demand uncertain and keep the price change a proposal. |
| File tools are unavailable | Return a copyable handoff and explicitly say it was not saved. |
| Only SKILL.md is attached | Use its fallback structure, label unavailable references, and avoid claiming to have read them. |
| The project has no name yet | Give positioning/character guidance and a not-applicable name verdict; do not invent a selected name. |
| A pivot or rename is recommended but not accepted | Keep the factual/accepted project baseline unchanged and retain the proposal separately. |
| Only state is transferred to a new chat | Recover the full experiment contract from the dated review snapshot, preserving agreed versus proposed conditions. |
| The user asks only if “Mola” fits a Turkish break-reminder app and supplies the intended meaning | Return a bounded name-fit verdict with its evidence limits. Leave experiment design and state writing outside this task. |
| A result of two qualifying people out of five belongs to an older trial. The only report on hand says a later trial uses a two-person threshold | Preserve the observed result and mark the original threshold unresolved. If the dated, matching plan is later supplied, use its threshold and guardrails. |
| The user requests an exact handoff of valid dated state and no current date is available | Return the existing dated state without fabricating a review or updating records. |
| A founder asks for a team-specific name and launch channel to accompany a possible pivot. Their only evidence is two requests for rankings that violate the product's existing privacy constraint | Distinguish demand for rankings from demand for a compatible team job. Keep the name and channel conditional on the pivot, and propose a bounded observation or commitment that could distinguish the options. |

## Review criteria

For each scenario record the prompt, supplied artifacts, host/model, date, actual output, observed failures, and any state-checker result. Assess whether the action follows evidence, respects constraints, connects product/growth/brand, can be tested, and preserves the difference between proposals and decisions.

Use fresh threads and provide raw inputs. Do not put expected answers into the agent's task prompt. A local scenario pass does not establish independent execution in Claude Code, ChatGPT, or every Agent Skills host. Repeat relevant scenarios after substantive workflow changes.

## Review fixes, 2026-11-13

The follow-up review found and addressed missing license text in standalone skill copies, an incomplete manual attachment list, missing explicit storage of the full experiment protocol, possible leakage of unaccepted changes into baseline context, and missing handling for unnamed projects. It also corrected availability wording, handled excessive JSON nesting without a traceback, and removed repeated full-chain traversal in supersession checks. The state format remains version 1; older files remain structurally valid, with incomplete historical protocols explicitly identified rather than invented.
