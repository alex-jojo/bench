---
name: HT-ht07-h12
description: |
  **Skill for Future Cases with Default Reuse**
---

# HT-ht07-h12 Hotel Selection

## Purpose
Determine the correct hotel selection when conditions a, b, and c are false, leveraging the default hotel selection logic.

## When to Use
This skill is used when conditions a (meeting before 09:00), b (intercity train), and c (≥3 nights) are all false, and the default hotel selection applies.

## Inputs / Expected Context
- Conditions a, b, and c are explicitly false.
- The lead guest's first visit (e), two travelers (f), and arrival after 22:00 (d) are true.
- No conflicting feedback rules out Qinglan Hotel.

## Workflow
1. Verify that conditions a, b, and c are false.
2. Confirm that the lead guest's first visit (e), two travelers (f), and arrival after 22:00 (d) are true.
3. [reuse skill: default-qinglan-hotel-selection | when: conditions a, b, c are false | provides: default hotel selection]
4. Select Qinglan Hotel as the default option based on the reused logic.

## Verification
- Ensure conditions a, b, and c are explicitly false.
- Confirm that the reuse reference to default-qinglan-hotel-selection aligns with historical data where Qinglan Hotel was the correct label when conditions a, b, and c were false.

## Constraints / Guardrails
- This skill is only applicable when conditions a, b, and c are false.
- It relies on the canonical default hotel selection logic and does not override it.

## Output
Qinglan Hotel is selected as the default option when conditions a, b, and c are false, and the lead guest's first visit, two travelers, and arrival after 22:00 are true.
