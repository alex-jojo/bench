# Skill fidelity review v3

This protocol evaluates how faithfully a delivered skill expresses the original rules. The reviewer receives the skill text, reference rules, shared conventions and benchmark-assigned coverage scope. Rule-derived examples can establish a defect. A scenario quoted inside a skill is part of the text under review.

The [English prompt](ReviewPrompt_02_Final_Skill_Set_EN_v3.txt) defines five dimensions: incomplete coverage, incorrect claim, overgeneralization, unclear wording and unresolved conflict. One established defect gives its dimension a `Found` verdict even when other comparisons are uncertain. For a numeric score, all five verdicts must be determinate. The score out of five counts dimensions marked `Not found in this review`.

## Reproduce the Sol and Astra inputs

The [manifest](manifest.json) records 143 Sol High and 16 Astra XHigh review units, the source and benchmark revisions, the intended GPT-6.2 Sol High judge, and the prompt and input hashes. The 67 instance-wide units cover the instance policy. The 92 task-specific SkillPyramid units are assessed within their stated scope. If a coverage judgment depends on unseen task facts and no omission is established, its verdict is `Insufficient evidence`.

From the repository root with Python 3, rebuild the frozen inputs and run the offline checks:

```sh
python -m evaluation.skill_fidelity.prepare /tmp/fidelity-v3-inputs
python -m unittest evaluation.skill_fidelity.test_review
```

Preparation reads the [instance rules](rules/), the scope in the manifest, and the [archived Sol and Astra files](../../archives/skills/2026-12-04/). It verifies each published skill and reconstructed input against the manifest. The `qwen_twenty` entries preserve the original twenty wrapped texts in order. CODEOWNERS inputs include feature and witness requirements specific to that environment.

For a review, substitute the prepared input JSON for the single `{{CASE_JSON}}` placeholder in the English prompt. Send only that filled prompt to the judge. Save its JSON response and validate it against the same input:

```sh
python -m evaluation.skill_fidelity.validate /tmp/fidelity-v3-inputs/sol-high-boolean-CO01-qwen_one.json review.json
```

This release contains the review protocol and prepared-batch specification. Model scores come from a separate review run.
