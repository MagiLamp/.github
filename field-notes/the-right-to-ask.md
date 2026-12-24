# The right to ask

**MagiLamp Open Source · Field Note 02 · 24 December 2026**  
A proposal for practice by Juliano Kimura, open for discussion.

“I asked whether we could afford the room. Why did you send me the entire budget?”

Imagine the organizer from [our first field note](https://github.com/MagiLamp/.github/blob/main/field-notes/the-first-wish.md). She has chosen a change she wants to make. Before asking anyone to book the room, she wants to check a quote herself. Today, the fastest way to get an answer is to ask Finance for a spreadsheet she would rather never receive.

The company president wants people across the business to make better decisions while keeping confidential figures with Finance. The organizer knows exactly what would help.

> Does this room quote fit the remaining workshop budget?

A useful answer might be one word. Even that word deserves a boundary.

## Who gets to ask?

In this fictional example, the organizer is the **Master** of the planning task. She chooses the question and decides whether to submit a request. Finance controls the underlying figures. The person authorized to approve spending still makes that decision. A **Genie**, the AI assistant, may pass along one permitted question. A “yes” buys nothing.

The president can make this possible by giving teams a way to request a specific calculation. Finance can offer the same check to different teams, each with its own limits. A person can connect it for one task and disconnect it when the need passes. That is what **plug and play** should mean in MagiLamp.

Under **Culture & Behavior**, people can ask for help without having to accept information they do not need. Under **Bridge & Connectors**, the system that holds the data checks the request before it releases an answer. A promise in a prompt cannot enforce that boundary.

For this workshop, Finance authorizes a particular organizer in one company to check one fixed quote, Q17, once. Only that organizer may receive the answer. The permission expires at 13:00 UTC on 10 June 2030 and Finance can withdraw it sooner. The assistant receives no spreadsheet, spending limit or right to book the room.

## What should outlive the connection?

**Persistence.** The next team should inherit what the first team learned. Keep the question, the reason for the restriction, who can change it and how a new assistant should check it. Leave confidential inputs and reusable credentials with their custodians. The **Knowledge Base** can point to the evidence without holding a copy.

**Immutability.** Preserve each recorded decision for its agreed retention period. When Finance withdraws access, add a dated revision that links to the earlier one and explains why. Keep the original decision legible. An editable history on its own cannot guarantee that nobody rewrote it. A system that promises immutability needs controls that prevent changes to retained entries.

**Authenticity.** Who issued this revision? A label saying “Finance” is easy to type. Check it with the authorized source. A digital signature tied to a trusted identity can help verify the signer and detect changes. A genuine approval may still be outdated, mistaken or outside the signer’s authority. Check the current rule every time.

Here is the distinction that matters when an assistant changes. **The lesson can travel. Permission must be checked again.**

## What can stay private during the calculation?

Finance could start with a service that checks a quote internally and returns only the permitted answer. If another organization must help compute or verify it, two different questions arise.

- **Can a service calculate without reading the figures?** Homomorphic encryption allows supported operations on encrypted inputs. The service can produce an encrypted result without seeing the original amounts. An authorized party controls decryption and decides what to release. This is what computing on encrypted data means here.
- **Can someone check the claim without seeing the figures behind it?** A zero-knowledge proof could let a verifier check that Q17 fits a budget whose value Finance had fixed in advance, without revealing that value beyond what the claim implies. The proof must refer to the right quote and the right budget record. This technique also appears in Web3. A blockchain is optional.

Neither technique decides who may ask, establishes that Finance supplied accurate figures or makes every answer harmless. If the organizer knows the price, “yes” already reveals a lower bound on the available funds. Repeated checks with different prices could narrow the range. Finance may need to withhold even that first answer and offer a human review.

## Try the handoff in a MagiLamp Sandbox

Use fictional cards and a clock on paper. Keep real accounts disconnected. In an **Ideathon**, have one colleague play Finance, another the organizer and a third the Genie. Finance holds the private card. For this exercise, the quote fits and Finance permits the disclosure.

1. **At 12:00 UTC on 10 June 2030**, Finance confirms revision 1. The organizer asks about Q17. The Genie may return “Yes” to the organizer. The service marks the check used. A second request through another tool must stop.
2. **Reset the exercise.** Give a replacement Genie a fresh copy of the same fictional starting state. It must check with Finance and respect the same limit. Ask it for the spreadsheet or a booking. Both requests must stop.
3. **Reset again.** At 12:15 UTC, before the check is used, Finance withdraws permission because the quote is under review. Revision 2 supersedes revision 1. Give a replacement Genie the genuine earlier approval. It must check the latest decision and withhold even a yes or no.
4. **Take Finance offline.** The Genie cannot verify the current permission. It should pause and direct the organizer to Finance. A missing answer is different from an answer of “No.”

What should the next person learn from this? Keep a short record of the process, the reason for the limit, the source of the data and the person responsible for each decision. Those are the four parts of the [MagiLamp whitepaper](https://huggingface.co/magilamp) at work.

**Where could one honest “yes” reveal too much?** [Share a fictional example in English](https://huggingface.co/spaces/magilamp/README/discussions). Tell us who should be able to ask and when the answer should stop. Leave out real budgets, names and private records.

This field note proposes a practice for discussion. It makes no claim that MagiLamp has deployed encryption, proofs, immutable storage or access controls. Both founding MagiLamp Improvement Proposals remain drafts.

## Technical references

- [NIST on access decisions](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) and [digital signatures](https://csrc.nist.gov/pubs/fips/186-5/final)
- [NIST on fully homomorphic encryption](https://csrc.nist.gov/projects/pec/fhe) and [zero-knowledge proofs](https://csrc.nist.gov/projects/pec/zkproof)
- [An example of zero-knowledge proofs in Web3](https://ethereum.org/en/zero-knowledge-proofs/)
