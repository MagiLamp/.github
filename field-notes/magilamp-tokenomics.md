# MagiLamp Tokenomics
## How much did it cost to get Ana’s order right?

**MagiLamp Open Source · Field Note 04 · 26 December 2026**  
By Juliano Kimura · Research proposal and fictional bakery exercise

> “Set aside the usual order for Ana. Tomorrow at eight.”

In this fictional example, the bakery has two customers called Ana. One buys 20 rolls for a café. The other buys 200 for a school. A fast assistant picks the first name on the screen. A second assistant spends a few more tokens asking which Ana I mean.

Which one was cheaper?

If I look only at the AI bill, I might reward the first assistant. If I have to call the school and explain why 180 rolls are missing, I’ll wish I had paid for the question.

In [The printer test](https://github.com/MagiLamp/.github/blob/main/field-notes/the-printer-test.md), we asked whether a job marked “accepted” ever reached the right hands. **MagiLamp Tokenomics** adds a question for anyone running a business. When we change the assistant, can we still tell what it cost to get the work right?

## One sentence, three counts

Suppose one system reports 1,000 tokens and another reports 1,000,000. I would start by asking for the two receipts. Is one number for a reply and the other for a month of requests? Did both include instructions, previous messages, tools, retries and the model’s internal work? Did someone compare a price per thousand with a price per million?

A text tokenizer breaks a string into pieces and assigns them numbers. With the same input and fixed rules, the count can be exact. Change the rules and the pieces can change.

We counted nine short bakery requests locally with three [OpenAI text encodings](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken). We kept each individual string identical across the three columns of counts.

| Text as counted | r50k_base | cl100k_base | o200k_base |
| --- | ---: | ---: | ---: |
| Set aside 20 bread rolls for Ana at 8 am. | 11 | 13 | 13 |
| Separe 20 pães para a Ana às 8h. | 14 | 15 | 14 |
| सुबह 8 बजे ऐना के लिए 20 ब्रेड रोल अलग रख दें। | 65 | 48 | 18 |

The English count went up. The Hindi count fell. A fixed conversion factor would get even the direction wrong. These are text counts only. We did not run a model or measure an invoice. The [full experiment and method](tokenomics-method.md) explain what we can reproduce.

Even within one provider, the meter can change. [Anthropic documents](https://platform.claude.com/docs/en/about-claude/pricing) a tokenizer change that can produce about 30% more tokens for the same text, depending on the workload. Neither example explains a thousandfold gap. A discrepancy that large deserves an audit.

## What could the world agree on?

[ITU-T](https://www.itu.int/rec/T-REC-L.1801-202602-I/en) defines a token in its guidance on AI’s environmental impact. [FOCUS](https://focus.finops.org/focus-1-5-release-scope/) gives buyers common labels for model charges. [Beijing’s action plan](https://jxj.beijing.gov.cn/zwgk/2024zcwj/202609/t20260918_4870474.html) calls for platforms that can meter and settle usage across models. Researchers are proposing ways to normalize compute.

Across the standards, proposals and provider documentation we reviewed, we found **no generally adopted conversion that makes one native token carry the same content, computation or economic value across all AI systems**.

I want to test a global convention for the receipt itself. A baker in Brazil and a school in India can agree on what a receipt should disclose, even if they use different models, languages and currencies. Each can keep the rules for what counts as good work.

## Put the acceptance rule on the receipt

In MagiLamp, a **Master** is the person responsible for the decision. The **Genie** is the AI assistant helping with it. The baker writes the rule before testing two Genies. The right customer, quantity and pickup time must be confirmed by a person before the deadline. Count each order once. A second attempt costs money even when it produces no additional order.

Here is an invented batch of 100 orders. Both routes see the same cases. All costs are in US dollars.

| What the bakery records | Route A | Route B |
| --- | ---: | ---: |
| Service bill, including retries | $10 | $18 |
| Human review | $14 | $9 |
| Total spent | $24 | $27 |
| Distinct orders accepted on time | 60 | 90 |
| Orders still needing attention | 40 | 10 |
| **Cost per accepted order** | **$0.40** | **$0.30** |

Route B costs $3 more for the batch and delivers 30 more accepted orders. That is ten cents for each additional success in this example. Its average cost per accepted order is 25% lower. The bakery still has ten problems to solve.

**Try changing one number.** Drop Route B to 67 accepted orders. Then change it to 68. The cheaper route switches. A decision that close deserves another trial. If the kitchen requires at least 95 of 100 orders by the deadline, both routes fail.

[Run the calculator](https://huggingface.co/spaces/magilamp/tokenomics) · [Inspect the fictional record](KB-0004.json)

## Could another bakery lend us a computer?

Imagine a shop with a spare graphics processor after closing time. Another business has a queue of public product photos to resize. Could the first shop earn something by doing the work?

The word *token* changes meaning here. A model token counts part of an input or output. A service credit can pay for a job. A blockchain token can represent a transferable asset or a distinct item such as a non-fungible token (NFT). The rules for creating, distributing and using those assets belong to a different kind of token economics. A model reading a million tokens creates no automatic right to a million units of payment.

[Theta](https://blog.thetatoken.org/what-is-theta/) grew from video delivery into AI infrastructure. Its [operator guide](https://docs.thetatoken.org/docs/theta-edgecloud-client-guide) describes calculating rewards in dollars and converting them to TFUEL at distribution. That separation matters. The machine can perform a valid job even if a customer later rejects a marketing idea.

Theta [advertises 50% to 70% lower GPU costs](https://www.thetaedgecloud.com/). Against the AWS prices in its own table, we calculate **26.1% for an H100 and 51.5% for an A100**, both with 80 GB of memory. Those are hourly price comparisons from one seller. They cannot tell the bakery how many orders will arrive on time.

## A first test for an open network

I would start with a small, public test file and two independent operators. Agree in advance on the input, expected output, deadline, fee, evidence and who resolves a dispute. Pay attention to how much it costs to transfer and verify the result. Let an operator refuse a job. Keep customer records off the network.

For the first trial, record hypothetical credits on paper. Give the operator credit once for verifiable work under the agreed terms. Separately, let the business decide whether the result solved its problem. Compare the buyer’s total cost with a local alternative and the operator’s earnings with electricity, equipment wear and idle time.

Here is where the business model can break. In a [worked example](tokenomics-method.md), the buyer can pay at most $0.82 per batch. Running 30 batches a day costs the operator $0.64 each. At 15 a day, the same machine costs $1.04 per batch. Paying in tokens changes the form of payment. It cannot close that gap on its own.

The **Knowledge Base** should let the next Genie reconstruct both decisions. If another team can repeat the check without sharing a customer list or trusting a single vendor’s dashboard, we have something worth testing together.

MagiLamp Tokenomics is a research proposal. MagiLamp has issued no token through this project, and the exercise runs no compute market or payments.

**What would you accept as proof that another person’s computer did the work you agreed to pay for?** Bring a fictional example to the [MagiLamp community](https://huggingface.co/spaces/magilamp/README/discussions). Include one reason to refuse the result.

[Research, calculations and pilot design](tokenomics-method.md) · [MagiLamp whitepaper](https://huggingface.co/magilamp) · [Project website](https://magilamp.com/)
