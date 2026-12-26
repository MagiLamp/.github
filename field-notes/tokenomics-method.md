# MagiLamp Tokenomics | Research and test method

**Companion to [Field Note 04](magilamp-tokenomics.md) · 26 December 2026 · Working proposal, revision 1**

The proposal is a common receipt that independent teams can exchange and check. Each model keeps its own meter. Each business declares what it will accept. Each equipment provider knows the terms for earning credit before starting a job.

## 1. What is already standardized?

This targeted review covers international terminology, billing specifications, public policy, research, commercial documentation and network designs. We looked for an adopted rule mapping native tokens to equal content, computation or economic value across providers, modalities and versions. We found several related efforts and no such universal rule in the sources reviewed. This is a bounded finding. It establishes neither priority for MagiLamp nor the absence of every regional initiative.

| Source and status | What can travel between systems | What still has to be agreed |
| --- | --- | --- |
| [ITU-T L.1801, §3.1.25](https://www.itu.int/rec/T-REC-L.1801-202602-I/en), recommendation on environmental impacts, February 2026 | A conceptual definition of a token tied to what a model treats as meaningful. The [ISO/IEC generative AI amendment](https://www.iso.org/standard/88145.html) is listed as a final draft. | How a specific input is segmented and how much energy processing it takes. |
| [FinOps FOCUS 1.5](https://focus.finops.org/focus-1-5-release-scope/), ratified December 2026 | Common billing attributes for models, input versus output, cache treatment and provider credits. | Which attributes the vendor supplies and whether different workloads are comparable. |
| [Zhang et al., §5.2.2](https://datatracker.ietf.org/doc/html/draft-zhang-ioa-usage-accounting-01#section-5.2.2), individual Internet-Draft, no IETF endorsement | Explicit accounting rules and a proposed way to identify normalized compute profiles. | Calibration and version, treatment of overlapping counters and provenance of any conversion. |
| [Beijing action plan, measures 3–4](https://jxj.beijing.gov.cn/zwgk/2024zcwj/202609/t20260918_4870474.html), 2026–28, in Chinese | A policy goal of third-party evaluation and metering and settlement services across models. | Evidence that participating providers actually use comparable scales. |
| [Xing, §5.1](https://arxiv.org/pdf/2603.21690#page=8), research preprint | The proposed Standard Inference Token qualifies models through benchmark thresholds for a hypothetical market. | Whether qualifying models segment text similarly or can handle the same business cases. |
| [Artificial Analysis](https://artificialanalysis.ai/methodology) and [Curcio’s LCOAI preprint](https://arxiv.org/abs/2509.02596) | Weighted cost per benchmark task and a proposal for allocating deployment cost across valid inference volume, respectively. | A local definition of success, time limits, human work and rights to act. |

**Where MagiLamp could contribute.** Use a portable record to connect the provider’s invoice to a human acceptance rule and an independently verifiable service obligation. Two businesses may use the same format and still have incomparable results. A receipt for a medical translation and one for resizing a photo should never be pooled as equivalent work.

## 2. A reproducible text experiment

We ran Python 3.12 with [tiktoken](https://github.com/openai/tiktoken) 0.14.0 on nine invented bakery requests. Each literal UTF-8 string was encoded with the three named dictionaries using encode_ordinary. No chat wrapper, special tokens, automatic translation, leading labels, file separators or trailing line breaks were added to the input. No paid model call was made.

| Language | r50k_base | cl100k_base | o200k_base |
| --- | ---: | ---: | ---: |
| English | 11 | 13 | 13 |
| Portuguese | 14 | 15 | 14 |
| Spanish | 18 | 17 | 16 |
| French | 14 | 14 | 13 |
| Polish | 22 | 19 | 17 |
| Japanese | 36 | 23 | 19 |
| Chinese | 34 | 21 | 17 |
| Arabic | 47 | 37 | 18 |
| Hindi | 65 | 48 | 18 |

Download [the exact strings and counts](token-counts.csv) and [the verification script](count_tokens.py) into one directory. In a Python environment, install the pinned package with `python -m pip install tiktoken==0.14.0` and run `python count_tokens.py`. The first run can download public encoding dictionaries. The script stops on any discrepancy.

**Read across each row.** These are three encodings from one ecosystem. The texts are illustrative variants, with different idioms and spelling, without independent translation review. They cannot rank languages, models or vendors. The three counts in a row hold the exact string constant. [A study at EMNLP 2023](https://aclanthology.org/2023.emnlp-main.614/) examines pricing and utility across 22 languages on a larger scale.

For provider-specific comparisons, record the actual billed request. [Anthropic’s counter](https://platform.claude.com/docs/en/build-with-claude/token-counting) can be an estimate. [Google’s Gemini guidance](https://ai.google.dev/gemini-api/docs/tokens) includes non-text inputs. A reference encoding can normalize the length of an identical public text fixture. It cannot recover a proprietary tokenizer, infer hidden reasoning or price a minute of video.

## 3. Count, rate and bill are different observations

**Rate snapshot in US dollars per million native tokens, 26 December 2026.** Selected standard API text rates for short requests. Contracts, regions, service tiers, context length and cache writes can change the amount. Check the linked price sheets before using them for a purchase.

| Provider and model | Ordinary input | Cached input read | Output |
| --- | ---: | ---: | ---: |
| [OpenAI GPT-6.1 Terra](https://developers.openai.com/api/docs/pricing), Standard, short | $1.00 | $0.05 | $5.00 |
| [Anthropic Claude Sonnet 4.6](https://platform.claude.com/docs/en/about-claude/pricing), base | $3.00 | $0.30 | $15.00 |

**Arithmetic check only.** Assume 1,000 separate short calls, each recording exactly 1,000 uncached input and 100 billable output tokens, with no other fees. At those rates the two hypothetical bills are $1.50 and $4.50. We set the counts equal by construction. We did not observe either model processing this batch. Identical business requests could produce different counts, tool charges and results.

**A 1,000 versus 1,000,000 audit**

1. Save the provider, model snapshot, request IDs, period, currency, region, tier and original unit. Check whether a chart displays native counts, thousands, millions, requests or service credits.
2. Reconcile the same set of unique tasks. Count every attempt, including retries, failed calls and delegated work. Separate a single response from a workflow and a monthly bill.
3. Document what each counter includes. In a synthetic record with 1,000 input tokens including 600 cache hits, price 400 ordinary and 600 cached inputs. If 200 output tokens already include 80 reasoning tokens, charge the 200 once. Mark unknowns as unknown.
4. Sum non-overlapping quantities times their dated rates plus actual tool, transfer and other charges. Reconcile to the invoice. Separate discounts, taxes and temporary credits. Record gross and net cost so a subsidy cannot masquerade as greater efficiency.
5. Fix the test set, languages, modalities, instructions, time budget, tools, permissions and scoring method. Log any difference a system requires. Report acceptance, median and 95th-percentile completion times, review time, errors and unresolved cases alongside cost. An unexplained discrepancy stays open.

## 4. Two decisions and one portable record

Use [KB-0004](KB-0004.json) to hand the bakery test to a second Genie. It contains a fictional batch summary. A production trial would also require evidence for each task and attempt. Aggregate totals cannot establish that the individual jobs were correct.

| Part of the proposed receipt | Minimum evidence |
| --- | --- |
| Agreement | Version, task class, unique job reference, deadline in UTC, allowed processing locations, permission expiry, budget and named reviewer. |
| Usage | Attempt reference, model and tokenizer version or provider convention, modality, separate meters with overlap rules, invoice reference and rate date. |
| Compute service | Operator reference, device class, time, transfer, requested output specification, verification result and independent dispute reviewer. |
| Business outcome | Acceptance rule fixed before the run, distinct accepted IDs, failure reasons, reviewer and time, required human action and any safety breach. |
| Settlement | Eligible work, quoted currency and fee, reward unit and rate time if applicable, payout status, dispute state and prior payment reference. |

**Buyer’s measure** = all costs within the declared scope ÷ unique accepted results. Include failed attempts, checks and labor. Show how much remains unresolved. When nothing is accepted, the ratio is undefined and the full spend remains. Disqualify routes that violate mandatory safeguards.

**Operator’s measure** = verified service revenue minus power, networking, maintenance, equipment wear, idle capacity and fees. Keep revenue and business success separate. A provider can complete a technically correct job even if the buyer dislikes the campaign. A contract for reserving capacity can pay for availability even when no job arrives.

A provider invoice is already a cost to the buyer. Adding the operator’s electricity again to that same invoice would double-count it. Record the operator view separately. A local owner running their own hardware should allocate its costs directly.

## 5. What Web3 networks actually reward

The [ERC-20 interface](https://eips.ethereum.org/EIPS/eip-20) dates to 2015 and describes interchangeable units. [ERC-721](https://eips.ethereum.org/EIPS/eip-721) followed in 2018 for distinct assets. A token can serve as a payment asset, a claim on service or an identifier for a unique item. Some cryptocurrencies are tokens. An NFT need not function as money. An AI token identifier alone records no ownership or payment right.

| System | What the parties agree to | What MagiLamp should test |
| --- | --- | --- |
| [Theta EdgeCloud](https://docs.thetatoken.org/docs/theta-edgecloud-client-guide) | GPU deployment and inference rewards are calculated in USD and converted to TFUEL at distribution. [Operators can set rental rates](https://blog.thetatoken.org/how-to-add-your-gpu-to-theta-edgecloud/). | Record the service, price unit, valuation instant and payout separately. |
| [Render Network](https://know.rendernetwork.com/basics/burn-mint-equilibrium) | Payment for rendering or AI jobs can remove RENDER from circulation. Scheduled issuance supports provider rewards. | Separate customer demand from issuance subsidies. Would the operator still participate without a subsidy? |
| [Akash](https://akash.network/docs/learn/core-concepts/providers-leases/) | Providers bid and a lease reserves resources. | Distinguish reserved time from validated output and application quality. |
| [Golem](https://docs.golem.network/docs/providers) | Providers can earn GLM. A [Ray configuration example](https://docs.golem.network/docs/creators/ray/cluster-yaml) separates startup, environment time and CPU time. | Disclose idle time and minimum charges, especially for small jobs. |

**Theta timeline.** The [video-delivery proposal](https://blog.thetatoken.org/why-were-introducing-the-theta-token-blockchain-to-revolutionize-video-delivery/) appeared in November 2017. Theta [dates its network launch to 2019](https://blog.thetatoken.org/what-is-theta/) and EdgeCloud to May 2024. [Blender rendering jobs](https://blog.thetatoken.org/edgecloud-new-3d-rendering-jobs-leveraging-blender-technology/) were announced in April 2024. Its AI infrastructure combines community machines and other suppliers.

**Checking the savings claim.** [Theta’s own table](https://www.thetaedgecloud.com/) quotes these on-demand dollars per hour. Both columns come from the seller. We used 100 × (1 − Theta price ÷ listed AWS price).

| GPU | Theta | AWS as listed by Theta | Calculated difference |
| --- | ---: | ---: | ---: |
| H100 80 GB | $2.29 | $3.10 | 26.1% lower |
| A100 80 GB | $1.99 | $4.10 | 51.5% lower |

Both differences exceed 10% in those rows. Only the second sits inside the advertised 50–70% range. We did not obtain a matching AWS quote or measure runtime. Equal GPU names can conceal differences in host configuration, region, interconnect, availability and service guarantees. At $2.29 per hour, taking 1.4 hours costs $3.206 before fees. A one-hour alternative at $3.10 would win in that hypothetical case.

## 6. Could a distributed market work?

Here is a falsifiable first experiment. No hardware sharing, asset issuance or payment is active.

1. **Define one public task.** Use a fixed set of synthetic images, a pinned image converter, exact dimensions, format, color rules, metadata policy and a UTC deadline. Use a known reference output and compare decoded pixels. For variable model responses, replace exact matching with a predeclared rubric and independent review.
2. **Compare three routes.** Run the same queue locally and through two independent consenting operators. Rotate order and include cold starts, transfer, validation and rework. Test a late result, a duplicate, a wrong file and an unavailable operator. Keep private material off the network.
3. **Separate verification from payment.** Operators and buyers retain their own copies of the receipt. Match job IDs before awarding a single simulated credit. Hold disputed or conflicting records for a reviewer independent of the operator. Randomly recheck samples and include the cost. Reject self-dealing and repeated submissions. Offer an appeal and preserve corrections.
4. **Stress the economics.** Publish results with and without subsidies, at low and high utilization, and under delayed settlement. Report the cost of quality failures by task type. An average that hides missed deadlines is insufficient.
5. **Stop or proceed.** Proceed to another test only if the buyer meets the existing quality and deadline requirements at lower all-in cost, the operator covers costs without a subsidy, and a second reviewer can reconcile both records. Otherwise identify the limiting assumption. Any real payment mechanism requires a separate decision.

### A worked example of the price both sides could accept

Assume a buyer currently pays $1.00 for one accepted batch. Remote verification, transfer and coordination cost $0.18. The most the buyer can pay the operator while breaking even is $0.82. Suppose an operator incurs $0.24 per completed batch in variable costs and $12 per day in fixed costs.

- At 30 batches per day the operator needs $0.64 per batch. A hypothetical $0.73 fee leaves $0.09 for the operator and saves the buyer $0.09, assuming every batch succeeds.
- At 15 batches per day the floor rises to $1.04. No fee fits under the $0.82 ceiling.
- At a $0.73 fee the operator needs at least 25 paid batches per day to cover $12 in fixed costs. If only 90% of technically valid batches meet the buyer’s business target, $0.91 ÷ 0.90 is about $1.01 per accepted batch. The buyer’s saving disappears even though the operator delivered.

All inputs are invented. This calculation shows why utilization, rejection and verification matter before choosing how to settle a credit. A local, non-transferable entry is enough for the first experiment. A distributed convention would also need independent maintainers, public version history, compatible test fixtures, a dispute process and explicit rules for issuance, redemption, expiry and losses. No token price or return is projected.

[Back to the article](magilamp-tokenomics.md) · [Try the fictional bakery](https://huggingface.co/spaces/magilamp/tokenomics)
