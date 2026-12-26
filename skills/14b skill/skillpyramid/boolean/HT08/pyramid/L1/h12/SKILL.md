---
name: HT-ht08-h12
description: |
  **Provisional Skill for Instance H12 with Condition A Check Integration:**
---

**Provisional Skill for Instance H12:**

- **Observations:** When the lead guest has **visited the destination before** (¬e), is **traveling alone** (¬f), and has a **three-night stay** (c), the **default hotel** applies. This excludes **Qinglan Hotel** as the correct label, as the submitted choice was incorrect.  
- **Untested Possibility:** The specific conditions (e.g., arrival time, meeting time) may not override the default in this scenario.  
- **Evidence Rules Out:** Qinglan Hotel is not the correct choice under these conditions.  
- **Alternative Guidance:** Future cases with similar (¬e ∧ ¬f ∧ c) should prioritize the default hotel, avoiding Qinglan unless additional conditions (e.g., train arrival, late-night arrival) apply.  

# Provisional Skill for Instance H12 with Condition A Check Integration

## Purpose
Determine the correct hotel selection under conditions where the lead guest has visited the destination before (¬e), is traveling alone (¬f), and has a three-night stay (c), while incorporating the evaluation of condition a as a procedural check.

## When to Use
When the lead guest has visited the destination before (¬e), is traveling alone (¬f), and has a three-night stay (c), and the default hotel applies (excluding Qinglan Hotel).

## Inputs / Expected Context
- Lead guest's visit status to the destination (¬e)
- Travel party size (¬f)
- Stay duration (c)
- Meeting start time (local to destination)
- Scheduled check-in date

## Workflow
1. Confirm the lead guest has visited the destination before (¬e) and is traveling alone (¬f) with a three-night stay (c).
2. [reuse skill: evaluate-condition-a-check | when: assessing hotel selection | provides: boolean result for condition a]
3. If condition a is true, apply hotel selection logic based on additional contextual factors (not applicable in this scenario).
4. Since condition a is not applicable here, default to the pre-defined hotel selection for ¬e ∧ ¬f ∧ c.
5. Exclude Qinglan Hotel as the correct label based on historical feedback.

## Verification
- Validate that the lead guest's visit status (¬e), travel party size (¬f), and stay duration (c) are correctly assessed.
- Confirm that the evaluate-condition-a-check skill is invoked and returns a boolean result for condition a.
- Ensure Qinglan Hotel is excluded as the correct choice under these conditions.

## Constraints / Guardrails
- This skill applies only when ¬e ∧ ¬f ∧ c are true.
- The evaluation of condition a is procedural but does not override the default selection in this specific context.
- Qinglan Hotel is explicitly excluded based on historical feedback.

## Output
Default hotel selection for scenarios where ¬e ∧ ¬f ∧ c apply, excluding Qinglan Hotel.
