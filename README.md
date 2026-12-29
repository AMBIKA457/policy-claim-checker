# Policy Claim Checker

A small deterministic Python checker for AI answers against a reference policy.

## Run

Use Python 3.8 or newer. No dependencies or API keys are required.
Open a terminal in this folder and run:

```sh
python test_checker.py
```

The test runs three example cases and checks their expected verdicts.
To use the checker in Python, import `check_claims` from `checker` and call
`check_claims(reference_text, answer_text)`.

## Approach

Split the answer on sentence-ending punctuation followed by whitespace, or newlines.
Lowercase words, remove common stop words, and calculate the fraction of unique
claim keywords present anywhere in the reference. Extract digit-based numbers
and flag any that are absent from the reference.

- Below 40% overlap: Unsupported.
- At least 40% but below 80%, or at least 40% with a missing number: Partial.
- At least 80% with no missing numbers: Supported.

These thresholds are heuristic choices, not calibrated confidence scores.

## Where it gets things wrong

- Negation and contradictions can have high keyword overlap.
- Synonyms and paraphrases can have low overlap despite being correct.
- A number can occur in the reference but refer to a different rule.
- Written-out numbers, abbreviations and complex sentences are not reliably handled.
- Partial indicates mixed lexical evidence, not necessarily partial factual truth.

## One improvement with more time

Compare each claim against individual reference sentences instead of the whole
reference, reducing false matches across unrelated policy rules.

## Examples

The three examples in `examples.py` are assistant-written drafts. Replace them
with your own examples to satisfy the author-written examples requirement.
