---
name: ht03-h07
description: |
  Selects Qinglan Hotel when condition `a` (meeting before 09:00 on check-in day) is true
---

# HT-ht03-h07: Qinglan Hotel for Early Meeting

## Purpose
Selects Qinglan Hotel when the first meeting after check-in starts strictly before 09:00 on the day after check-in.

## When to Use
- When condition `a` (meeting before 09:00) is true
- As part of the priority-based hotel selection workflow

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (specifically, the first meeting after check-in)
- Hotel selection rules from the condition-evaluation-workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition `a` is true | provides: hotel selection]
2. If condition `a` is true, return Qinglan Hotel as the contract hotel

## Verification
- Confirm Qinglan Hotel is selected when the first meeting starts at 08:20 (as in the example)
- Ensure no other conditions override this selection when `a` is true

## Constraints / Guardrails
- Only applies when condition `a` is true
- Cannot override the priority order defined in condition-evaluation-workflow
- Assumes condition `a` is evaluated before other conditions in the workflow
