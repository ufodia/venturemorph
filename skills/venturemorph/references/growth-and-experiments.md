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

### Bound support in a fixed cohort

Use this for one yes/no item and a pre-agreed minimum share of **all eligible accounts**. Confirm a fixed roster, one valid answer per invited account, the same question and window, and no weighting. Count skipped or invalid answers as unknown. If eligibility, overlap or the denominator is unclear, report the known counts and ask for the missing definition. Keep a respondent-only target on its original denominator.

Report the observed yes share among valid answers, or unknown if none. Separate invited accounts without valid answers from accounts never invited. For each group size N (invited, then eligible), possible yes votes range from the observed yes count to N minus observed no votes. Divide each endpoint by N for the possible shares. These are logical limits. They give no confidence level, market projection or evidence of payment.

For a threshold of at least T percent, use the eligible roster size N and calculate K = ceil(N × T / 100). Round up only when the result is fractional. Compare counts before rounding percentages. The survey criterion is met at K yes votes and unreachable if fewer than K are possible. Otherwise report both ways to settle it. It takes K minus the current yes count to meet the threshold, or N − K + 1 minus the current no count to rule it out. A mixed batch may leave the decision open. Existing guardrails and separate behavioral tests still apply.

Optional local calculation with [survey_bounds.py](../scripts/survey_bounds.py) and Python 3.8+ uses aggregate counts only. Use whole percentages from 1 to 100 and counts up to a trillion. For fractional thresholds use the exact manual rule.

```sh
python -I -B skills/venturemorph/scripts/survey_bounds.py --eligible 100 --invited 80 --responses 40 --yes 32 --threshold 60
```

In this fictional pilot, 32 of 40 respondents want an approval step (80%). Forty invited accounts left the item unanswered and 20 never received it. Support could be 40–90% among invitees and 32–92% across the roster. The 60% criterion remains unresolved. Another 28 yes votes would meet it. Another 33 no votes would leave at most 59 yes votes. Preserve this uncertainty in the handoff.

The distinction between coverage and nonresponse comes from [Pawel Huryn’s Survey Design guide](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-market-research/skills/survey-design/SKILL.md#L64-L91) (MIT). The calculator and examples are original.

### Separate a definition change from a behavior change

When a metric changes meaning between periods, reconstruct both periods under each definition from the same underlying records. Preserve each period's eligible population and observation window where the rule allows. Show counts and denominators. Compare across a row to assess the trend and down a column to see what reclassification added or removed.

| Synthetic activation rule | Earlier cohort | Later cohort | Change |
| --- | ---: | ---: | ---: |
| Published a report within seven days | 40/100 | 36/100 | −4 percentage points |
| Saved a draft or published within seven days | 60/100 | 56/100 | −4 percentage points |

Switching rules midstream suggests a 16-point gain. Both consistent comparisons show a four-point decline. If the agreed target was 50% published, the later cohort missed it. Investigate the draft-to-publication step before proposing wider rollout. These observations alone cannot identify a cause.

If a cell cannot be reconstructed, mark it unknown and identify the missing records. Keep any supported comparison under its own rule. Apply the original threshold only to the agreed metric. If the decision depends on an unavailable comparison, use a period measured both ways or set a new prospective baseline.

Method informed by [Magnus Hedemark's metric definition review](https://github.com/magnus919/agent-skills/blob/05b06a59ed3eac269eeb59d789e83d43998f4d39/product-analytics-and-measurement/references/metric-tree.md#when-a-customer-count-changes-meaning).

### Trace the starting cohort

How many accounts active at the start are active at the end? Use the same activity rule at both dates. Match unique accounts locally across complete snapshots and report only aggregate counts. An account present on both dates counts as one match even if it left and returned in between. Two snapshots cannot show uninterrupted activity.

Split the closing total into confirmed matches, first-time accounts, returning accounts absent at the start and unresolved matches. Count each closing account once, even after a plan change. Exclude signups that left before the end. If the categories overlap, the counts fail to reconcile, confirmed matches exceed the starting count or the starting count is zero, withhold the rate.

| Fictional pilot with 100 paying accounts at the start | Matched | First-time | Back after an earlier absence | Unresolved | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| First pass | 80 | 23 | 0 confirmed | 7 | 110 |
| After checking the seven accounts | 80 | 23 | 7 | 0 | 110 |

Divide confirmed matches by the starting count for the lower bound. For the upper bound, add unresolved accounts to matches, capped at the starting count, then divide. If the missing count itself is unknown, request the breakdown. Never assume zero.

Suppose expansion requires at least 85% retention. At **80–87%**, five additional matches would meet the target and three confirmed nonmatches would rule it out. All seven turn out to be former customers who were inactive at the start. Retention is **80%** despite 10% net growth. Hold expansion and investigate why 20 original accounts stopped paying before attributing the loss to a product change.

The starting cohort approach draws on [Corey Haines’s retention guide](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/churn-prevention/references/retention-math.md#L5-L21) (MIT). The incomplete matching example and decision bounds are original.

### Check whether the audience mix reversed the trend

Before crediting onboarding for higher activation, compare the same acquisition channels in both periods. Choose a segment defined before exposure and relevant to the decision. Keep the outcome definition, unit, eligibility and observation window consistent. Check for overlapping users, missing channels and immature cohorts. A matching total alone cannot prove those conditions.

In this fictional example, each eligible account has seven days to publish a first report. Count each account once. Use an independent `total` row from the same population, followed by mutually exclusive, exhaustive segments. Supply aggregate counts without personal identifiers.

```csv
segment,before_events,before_eligible,after_events,after_eligible
total,42,100,68,100
partner,18,20,64,80
self,24,80,4,20
```

Activation rose from 42% to 68%. Partner referrals grew from 20% to 80% of accounts. Within referrals, activation fell from 90% to 80%. Self-service fell from 30% to 20%. The overall gain masks a decline in both channels, a strict Simpson reversal.

To calculate by hand, let each segment's share be its fraction of eligible accounts and its rate be events divided by eligible accounts. Calculate later minus earlier, using unrounded proportions.

| Component | Sum across segments, then multiply by 100 | Example |
| --- | --- | ---: |
| Within segments | Change in rate × average of the two shares | −10 pp |
| Audience mix | Change in share × average of the two rates | +36 pp |
| Overall | Sum of both components | +26 pp |

Keep the measured gain for the combined audience. Revisit any recommendation to expand the new onboarding on that basis. Check whether the referral channel can sustain its volume and test onboarding within channels before claiming a product improvement. If the intervention itself changes acquisition, the mix may be part of its intended effect. Keep the agreed primary analysis and stopping rules. This breakdown supplies neither a causal estimate nor an uncertainty interval.

**Optional calculator.** Save the example as `channels.csv` in your project workspace. From that directory, run [compare_mix.py](../scripts/compare_mix.py) with Python 3.8+ and the standard library. Replace `<skill-dir>` with the absolute path to the installed Venturemorph folder.

```sh
python "<skill-dir>/scripts/compare_mix.py" "channels.csv"
```

The script reads UTF-8 CSV and prints JSON. Counts are unsigned integers of up to 16 digits. It compares exact ratios before converting output to decimals. A `_pct` value is a percentage and `_pp` is a percentage-point change. `strict_reversal` requires every segment to move opposite the overall change. Even a false result can hide a large mix change. Missing or zero denominators, duplicate labels and unreconciled totals stop the calculation. Report entering or exiting channels separately. Do not silently omit them or fill a missing rate with zero.

Sources include [Clamp's diagnostic method](https://github.com/clamp-sh/analytics-skills/blob/b9e06c5131a6060114e68893bc34fc77b65a9552/skills/analytics-diagnostic-method/SKILL.md#L154-L168), [JayRHa's A/B test review](https://github.com/JayRHa/agent-skills/blob/090f63b7598402117263a52e55f7d0cd3b1404a9/ab-test-analyzer/SKILL.md#L89), [OpenAI's metric diagnostics](https://github.com/openai/plugins/blob/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/data-analytics/skills/metric-diagnostics/SKILL.md#L102-L103) and the [Kitagawa decomposition](https://www.michigan.gov/-/media/Project/Websites/mdhhs/Folder3/Folder11/Folder2/Folder111/Folder1/Folder211/20181210PTB_Kitagawa.pdf?rev=0059fdadbb154613bb99cb36099d9293#page=6).
