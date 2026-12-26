# AI governance in practice

**MagiLamp · A 30-day company pilot for AI committees and shared rewards**

Working proposal based on Juliano Kimura’s concept · 26 December 2026 · For discussion

In a fictional batch, the service team saves ten hours processing orders. The packing team spends twelve extra hours sorting out those orders. A colleague on the evening shift finds the flaw and writes a test that anyone can repeat. Who should get time to develop the next idea?

This pilot asks whether giving people room to experiment and rewarding improvements others can use will improve the whole service. All cases, figures, roles and rewards below are proposals or illustrations. The pilot has yet to run.

[Read Field Note 05](https://github.com/MagiLamp/.github/blob/main/field-notes/magilamp-governance.md) · [Open the interactive workshop](https://huggingface.co/spaces/magilamp/governance)

## Two kinds of committee, one short assignment

A **vertical committee** brings together people responsible for an outcome in one business area. Include someone who does the work and someone affected downstream. Name the human who can accept the result locally.

A **cross-functional committee** draws peers from several areas to study a shared problem. It challenges assumptions, checks consequences across teams and makes useful practices easy to repeat. Name the human responsible for the test and its limits. Each receiving area decides whether to try the practice.

Read down a column for a business responsibility and across a row for a question colleagues can study together. Choose one intersection to start. The nine cells are possible assignments.

| Shared question | Customer Service | Operations | Sales |
| --- | --- | --- | --- |
| **Quality & Risk** | Distinguish customers with the same name | Prevent a duplicate pickup | Check the intended recipient of a quote |
| **Tools & Data** | Limit what the assistant can read | Keep pickup records when replacing a scanner | Draft with only the required customer fields |
| **Learning & Reuse** | Train the next shift | Teach a new operator to verify quantities | Adapt an identity check for quotations |

For the bakery, Customer Service and Quality & Risk borrow three people for 30 days. A service lead owns the acceptance rule. A packer reports rework. A quality reviewer tests ambiguous orders. An independent person outside the award pool reviews any disputed claims. Anyone can pause the trial. If the teams disagree, the reviewer records the objection and the service lead chooses revision or closure. A safety concern stays open until the person responsible for that safeguard clears it. The team disbands at expiry unless a named owner renews its mandate.

## Freedom to choose, responsibility to explain

Separate a person’s mandate from the reach of their contribution. What may they do today? What has their work helped someone else do? An employee without a leadership role can earn the highest recognition. A sponsor can earn none.

- **Contribute.** Any employee can propose a challenge, try an approved tool on invented cases in an isolated workspace, or submit a counterexample in writing. Provide access and paid trial time across shifts.
- **Lead a trial.** A named person coordinates a test within agreed data, cost and time limits. Record the tool version, permissions, failure modes, fallback and expiry. Demonstrate a safe stop before enlarging the scope.
- **Steward a shared practice.** A named maintainer teaches the method, accepts corrections and retires obsolete versions. Each new use of live information needs the relevant owner’s permission.

Serving on two committees grants no extra authority. For each tool, name the human Master who can authorize or stop its use by a Genie. Anyone can pause a test. Only the responsible Master can authorize a restart once the relevant safeguard owner has cleared the concern.

These assignments expire. People can hold different ones in different trials. The company supplies approved options, training and support. The person choosing a tool checks its output and reports failures. Nobody needs a personal subscription to participate.

The [MagiLamp model](https://huggingface.co/magilamp) keeps two actors. Human **Masters** set the goal and retain reserved decisions. **Genies** can compare permitted records and draft questions. They cannot select winners, expand access or commit the business. **Culture & Behavior** protects the packer’s right to challenge a shortcut. **Bridge & Connectors** restrict the assistant to the test records. The **Knowledge Base** holds the evidence a replacement will need.

## Invite more solutions than one team can imagine

Open a written challenge to every shift. “Two customers share a name. How could we ask one useful question before committing an order?” Share the fictional cases, deadline, evaluation rule and recognition terms together. Accept a sketch, a procedure, a tool or a failing example. Compare submissions without names where practical. Invite peers to combine compatible ideas and credit the original authors.

An outside specialist may join only after a designated owner approves a separate brief, permitted materials, reuse terms, credit and compensation. Use invented examples. Keep internal records and live systems private. Return reasons to contributors, including those whose ideas were set aside.

## The bakery test

Borrow the two customers called Ana from [MagiLamp Tokenomics](https://github.com/MagiLamp/.github/blob/main/field-notes/magilamp-tokenomics.md). Create a fresh set of 100 synthetic orders. Keep expected answers separate from the Genie. Include a café ordering 20 rolls, a school ordering 200 and a request with no reliable customer identifier. The last case must pause for clarification. A safe pause is recorded separately from a completed order.

Replay the same cases under the same deadline, permissions and staffing assumptions. Count each order once when a human confirms the right customer, quantity and pickup time by the deadline. For this exercise require more accepted orders, positive net hours and no breach of a mandatory safeguard. Retain the unresolved cases.

| Fictional batch | Accepted on time | Hours saved in service | Extra hours elsewhere | Net hours saved |
| --- | ---: | ---: | ---: | ---: |
| Current practice | 80 of 100 | 0 | 0 | 0 |
| Trial 1 | 90 of 100 | 10 | 12 | −2 |
| Trial 2 | 90 of 100 | 10 | 4 | +6 |

Count implementation, checks, retries and rework once across all shifts. Subtract added hours from saved hours. Record purchasing costs and protected learning time separately when evaluating the economics. Six hours of operating capacity alone cannot establish profitability. For example, two four-hour awards would use eight hours. With no other changes, the first batch would still cost the company two hours. Check the next batch before assuming the gain recurs.

Reject the first workflow. Consider the evening colleague’s reproducible failure test separately. In the second trial the Genie asks which customer is intended before drafting a ticket. A different service shift repeats the gain under the same safeguards. That supports Silver. Operations could next test the principle on duplicate dispatches with its own baseline. A demonstration by the original author would leave Gold unproven.

## Reward the people who made reuse possible

Reserve capacity before opening the challenge. The suggested reward is protected paid time for learning or a self-directed experiment, additional to normal pay and time needed to do the work. For each contributor, review the evidence and grant only the highest level earned in a 30-day cycle. Two Silver contributors receive four hours each. An individual earning Bronze and Silver receives four hours total.

| Recognition | Evidence for the contribution | Protected time |
| --- | --- | ---: |
| Bronze | A peer reproduces something useful, including a test that exposes a failure. | 2 hours |
| Silver | The local team reuses it and verifies a net benefit with safeguards intact. | 4 hours |
| Gold | A second business area independently reproduces a net benefit under its own agreed conditions. | 8 hours |
| Diamond | Gold holds across two cycles and survives a change of tool or maintainer. | 12 hours |

Give credit to the people who found a problem, built a fix, challenged it, verified it independently, taught it or kept it working. Count a corrected order once across the whole team. A lower speed score for the clerk who caught a duplicate does not cancel their contribution. An additional reviewer outside the award pool must decide any claim involving the verifier. Link each claim to an artifact and a beneficiary’s account. Group duplicate claims. Attendance, popularity and message counts earn no award. Recognition grants no access, decision rights or transferable asset.

An affected peer and an independent reviewer check the claims. Rotate reviewers and replace anyone with a material interest. Record reasons and dissent. Keep a disputed award pending. Allow a contributor to appeal within five working days to an uninvolved reviewer. Check which shifts had time to contribute and whether recipients could actually use their hours.

## Run one cycle

| Days | Work and decision |
| --- | --- |
| 1–5 | Name owners, reserve time, document the baseline and agree on the stop rule. |
| 6–12 | Collect ideas across shifts. Select contrasting approaches and a failure test. |
| 13–20 | Run the comparison. Ask the receiving team to count extra work. |
| 21–27 | Have a second shift repeat it without coaching. Invite another area to design its own test. |
| 28–30 | Record results, objections and provisional awards. Renew, revise or close. Keep the appeal route open. |

Stop immediately for an unauthorized disclosure or action. Disable the trial connector, restore manual checks and preserve a restricted incident record. If the gain disappears on repetition, withdraw the improvement claim. On closure, revoke temporary access, mark superseded instructions and name a custodian for the surviving test.

For each cycle, record how many eligible shifts submitted an idea, the proportion of distinct requests accepted on time, total hours across teams and the number of improvements independently reused. Compare like batches with the previous cycle. If none exists, establish a baseline first. If more people take part yet outcomes stall, revisit the incentives. Ask workers what the recovered time should fund. A bakery might test a same-day school order service before promising it to customers. A second cycle could compare demand, delivery reliability and margin after review and reward costs.

## Copy this into the Knowledge Base

| Record | Complete before closing |
| --- | --- |
| Mission | Area × shared question · accountable person · affected team · expiry in UTC |
| Agreement | Baseline · success threshold · budget · allowed tools and data · reserved human decision |
| Evidence | Version · cases · accepted and unresolved work · time by team · failures · recovery |
| Transfer | Independent user · repeat result · tool or maintainer changed · remaining uncertainty |
| Attribution | Contributor and evidence · beneficiary · conflicts · reviewer · time granted and used |
| Decision | Rationale · objections · appeal contact and deadline · owner · next review or retirement |

This proposed company experiment leaves MagiLamp’s project governance unchanged. [Discuss a change to the framework](https://huggingface.co/spaces/magilamp/README/discussions) separately. Use fictional examples only.
