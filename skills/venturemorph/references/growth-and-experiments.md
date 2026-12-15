# Growth and experiments

## Diagnose one current constraint

| Situation | Question | Possible next observation |
| --- | --- | --- |
| Idea only | Does an identifiable person experience the problem enough to act? | [Problem interviews](evidence-and-change.md#interview-for-the-problem-before-pitching-a-solution) or manual service trial |
| Visits without first value | Can suitable users reach the core benefit? | Observe first-use sessions |
| First value without repeat use | Is the benefit recurring, reliable, and timely? | Return by cohort and natural use cycle |
| Repeat use without revenue | Is the payer, value unit, or willingness to pay wrong? | Transparent pricing or paid pilot |
| Reliable value with low discovery | Can a reachable channel attract suitable users affordably? | Bounded channel pilot with quality measurement |
| Marketplace imbalance | Can both sides find viable matches? | Supply, demand, and fulfilled matches by segment |

State competing explanations when data cannot distinguish them. Avoid daily retention for annual tasks, app downloads for web-only products, or viral loops for private utilities without justification. Incomplete cohorts cannot establish poor retention.

## Improve the idea within constraints

Connect each of up to three improvements to a specific problem, changed behavior, and outcome. Consider reliability, onboarding, audience focus, scope reduction, manual delivery, and friction removal alongside new features.

Favor the current constraint or consequential uncertainty. Explain dependencies and effort in explicit units where feasible. Label estimates. A generic impact-effort score is not evidence.

## Describe a real growth mechanism

Specify who discovers the product, the reachable channel, first value, reason to return, and how use can lead to future discovery or value. Explain payer and cost assumptions. A loop needs an actual feedback connection.

For a channel specify audience, message, initial action, core value event, repeat behavior, resource cap, and brand consequence. "Do SEO" or "post on TikTok" is insufficient without a reachable audience and testable mechanism.

## Define the experiment contract

- **Decision:** Which choice changes with the result?
- **Hypothesis:** Which intervention changes which behavior for which audience, and why?
- **Comparison:** Current experience or alternative; explain learning limits if absent.
- **Metric:** Event, numerator, denominator, unit, cohort, and observation window.
- **Baseline:** Compatible evidence or an explicit baseline collection step.
- **Threshold:** Proposed decision rule linked to feasibility/value; label assumptions and agreement status.
- **Sample/timebox:** Recruitment, exposure, timing, and limits. Distinguish a planning cap from a statistically justified sample size.
- **Cost cap:** User's money, time, and capacity. Unknown budget means a provisional low-cost plan, not spending authorization.
- **Guardrail:** Main possible harm and observable stopping condition.
- **Actions:** Continue, change, stop, and inconclusive; include any implications for brand.

When a decision has a binding date, work back from the evidence it requires. Allow time for recruitment, exposure, the cohort's observation window, and reporting. If the primary outcome will arrive later, state what the available evidence can support by the deadline and what remains provisional until the full result. Keep the agreed outcome and threshold for the later readout. [Agile adaptive planning](https://github.com/magnus919/agent-skills/blob/488fea0e780ab94f2578d78f4989bee4dda50b7a/agile/references/adaptive-planning.md#establish-the-decision-and-the-cost-of-being-wrong)

For example, a partner needs a decision by January 15 on whether to hold a rollout slot. The pilot exposes users January 4–10 and measures 14-day repeat use, with one additional day for reporting. The first observation window closes January 18 and the full result is available January 25. Early onboarding feedback can inform whether to request a tentative slot. The rollout recommendation remains provisional until the repeat-use evidence is available.

Make outcome rules mutually exclusive and state their precedence. A triggered stopping guardrail overrides a positive primary metric. Missing exposure or outcome data is inconclusive unless an independently observed stopping condition already applies.

Do not infer causal lift from uncontrolled before/after data or small qualitative samples. Interview enthusiasm is not payment evidence. Clicks on a transparent test page measure expressed interest under its conditions, not purchase or retention.

Without operational authorization, produce the plan. Do not launch campaigns, contact users, publish pages, or collect data.

## Interpret results

Check definitions, missing data, selection bias, cohort maturity, novelty, seasonality, concurrent changes, and predetermined rules. Use appropriate uncertainty. Preserve inconclusive results and propose the smallest useful follow-up. Never rewrite a threshold after seeing results to manufacture success.

### Separate a definition change from a behavior change

When a metric changes meaning between periods, reconstruct both periods under each definition from the same underlying records. Preserve each period's eligible population and observation window where the rule allows. Show counts and denominators. Compare across a row to assess the trend and down a column to see what reclassification added or removed.

| Synthetic activation rule | Earlier cohort | Later cohort | Change |
| --- | ---: | ---: | ---: |
| Published a report within seven days | 40/100 | 36/100 | −4 percentage points |
| Saved a draft or published within seven days | 60/100 | 56/100 | −4 percentage points |

Switching rules midstream suggests a 16-point gain. Both consistent comparisons show a four-point decline. If the agreed target was 50% published, the later cohort missed it. Investigate the draft-to-publication step before proposing wider rollout. These observations alone cannot identify a cause.

If a cell cannot be reconstructed, mark it unknown and identify the missing records. Keep any supported comparison under its own rule. Apply the original threshold only to the agreed metric. If the decision depends on an unavailable comparison, use a period measured both ways or set a new prospective baseline.

Method informed by [Magnus Hedemark's metric definition review](https://github.com/magnus919/agent-skills/blob/05b06a59ed3eac269eeb59d789e83d43998f4d39/product-analytics-and-measurement/references/metric-tree.md#when-a-customer-count-changes-meaning).
