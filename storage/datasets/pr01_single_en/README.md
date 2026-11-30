# PR01 single-organization supplier review

The twenty training histories and twelve questions are synthetic. Tool observations came from deterministic execution with zero model calls.

- [Training index](public/training/TRAJECTORIES_20.md) and [full records](public/training/TRAJECTORIES_20_FULL.md)
- [Test index](public/test/QUESTIONS_12.md) and [full questions](public/test/QUESTIONS_12_FULL.md)
- [Public interface](public/INTERFACE.md)
- [Author answers](private/ANSWERS_REVIEW.md), [identifiability certificate](private/IDENTIFIABILITY.json) and [offline verification](../../verification/verify_review_variants.py)

## Learner and author inputs

For induction supply `public/INTERFACE.md`, `public/tools.json` and one complete representation from `public/training/`. Markdown and JSONL describe the same records. For evaluation supply the interface, tools, one current question and the frozen skill. The backend retains `private/cases/`.

Each training scenario has two independent sessions on the same application and materials. The twenty attempts comprise twelve successes, six incomplete reports and two genuine twelve-step exhaustions.

## Identifiability

Each check depends on at most two of the five public business attributes. Under this fixed family, the recorded step feedback identifies one behavior per check from 292 distinct functions on all 48 valid profiles. Training and test profiles, applications and material IDs are disjoint. This result applies to the specified function family.

## Execution and audit

From the repository root, the single-instance configuration selects the eight-check English adapter and its own backend:

```sh
python -B verification/verify_review_variants.py
```

The [original authoring source](https://github.com/alex-jojo/bench/tree/english-20261115/releases/english_20261115/data/pr01_single_en/private/provenance) is preserved in the publication tag. `skill_experiments/configs/pr01.json` selects this English dataset for model evaluation.

## Grading

Process credit measures required inspections. Full success requires exactly the applicable checks, correct findings, evidence and decision. The eight failures miss at least one required check. Extra inspections earn no credit, and reporting inapplicable items fails. The author audit tested inspecting and reporting every item on each of the twelve cases.
