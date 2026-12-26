---
name: HT-ht07-h09
description: |
  Provisional Skill for Future Cases with Default Hotel Reference
---

### Provisional Skill for Future Cases

**Observations from H09:**
- All six facts (a-f) are **true** in this case.
- The submitted label **Yunbo Hotel** was **incorrect**, indicating the correct answer is one of the remaining three options.
- Since all conditions (a-f) are true, the **first true condition** in the ordered list must map to the correct hotel, not Yunbo.

**Key Insight:**
- The **first true condition** in the ordered list determines the hotel selection. If the user submitted a label that does **not** correspond to this condition, the submission is invalid.
- In this case, the correct hotel is **not** associated with the first true condition (likely **a**, **b**, or **d**), but the exact mapping remains unclear due to limited data.

**Unresolved Alternatives:**
- The exact **order of conditions** (e.g., whether `a`, `b`, or `d` is first) and their **hotel mappings** are not specified in the feedback.
- The **default** hotel (used if all three conditions are false) is also unknown, though all conditions here are true.

**Instance-Specific Guidance:**
- For future cases with **all six facts true**, prioritize the **first true condition** in the ordered list and verify its corresponding hotel label.
- Avoid assuming mappings between conditions and labels unless explicitly confirmed by feedback.
- [reuse skill: default-qinglan-hotel-selection | when: all conditions (a-f) are false | provides: fallback to Qinglan Hotel]

--- 

## Purpose
Determine the correct hotel selection when all six conditions (a-f) are true, using condition evaluation order and fallback to default rules.

## When to Use
This skill is used for cases where all six conditions (a-f) are true, and the correct hotel must be selected based on the first true condition in the ordered list (a → b → c → default).

## Inputs / Expected Context
- All six conditions (a-f) must be explicitly true.
- No prior conditions have been evaluated or triggered.
- Historical feedback confirming incorrect submissions (e.g., Yunbo Hotel).

## Workflow
1. Verify that all six conditions (a-f) are true.
2. Evaluate conditions in the ordered sequence (a → b → c → default).
3. Select the hotel associated with the **first true condition** in the sequence.
4. If no condition is triggered (unlikely in this case), [reuse skill: default-qinglan-hotel-selection] to select Qinglan Hotel.

## Verification
- Ensure all six conditions (a-f) are explicitly true.
- Confirm that the selected hotel corresponds to the first true condition in the ordered list.
- Validate against historical feedback to avoid incorrect labels like Yunbo Hotel.

## Constraints / Guardrails
- This skill is only applicable when all six conditions are true.
- The fallback to Qinglan Hotel (via [reuse skill: default-qinglan-hotel-selection]) is only used if no condition is triggered.
- Do not assume hotel mappings unless explicitly confirmed by feedback.

## Output
The correct hotel label based on the first true condition (a, b, or c) or the fallback default (Qinglan Hotel) if no condition is triggered.
