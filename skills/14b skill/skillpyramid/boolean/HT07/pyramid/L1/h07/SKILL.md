---
name: HT-ht07-h07
description: |
  Select Yunbo Hotel when conditions e (first visit) and c (three-night stay) are true, with fallback to default Qinglan Hotel selection when conditions e and c are false.
---

# Yunbo Hotel Selection with Default Fallback

## Purpose
Determine Yunbo Hotel selection when conditions e (first visit) and c (three-night stay) are true, and fall back to Qinglan Hotel when conditions e and c are false using a shared fallback logic.

## When to Use
This skill is used when the lead guest's first visit (e) and a three-night stay (c) are both true. If not, it reuses the shared default Qinglan Hotel selection logic.

## Inputs / Expected Context
- Conditions e (first visit) and c (three-night stay) status.

## Workflow
1. Verify that conditions e (first visit) and c (three-night stay) are both true.
2. If true, select Yunbo Hotel.
3. If not, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default Qinglan Hotel selection].

## Verification
- Confirm e AND c are true for Yunbo Hotel selection.
- Validate that default Qinglan Hotel is selected only when conditions e and c are false, leveraging the shared fallback logic which ensures all six conditions (a-f) are false.

## Constraints / Guardrails
- This skill only applies when e AND c are true or when conditions e and c are false.
- The fallback to Qinglan Hotel relies on the shared logic that verifies all six conditions (a-f) are false.

## Output
Yunbo Hotel is selected when e AND c are true. If not, Qinglan Hotel is selected using the shared default fallback logic that ensures all six conditions (a-f) are false.
