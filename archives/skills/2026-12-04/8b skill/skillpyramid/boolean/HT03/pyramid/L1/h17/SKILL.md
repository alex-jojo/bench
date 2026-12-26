---
name: HT-ht03-h17
description: |
  Selects the contract hotel based on condition evaluation workflow for specific trip scenarios
---

# HT-ht03-h17 Hotel Selection

## Purpose
Determines the contract hotel for trips where condition a (meeting before 09:00) is true, using the standardized condition evaluation workflow.

## When to Use
- When selecting a hotel for trips with a meeting scheduled before 09:00 on the day after check-in
- When condition a is the first true condition in the evaluation sequence

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → c → d → e → f | provides: first true condition]
2. If condition a is the first true condition, select "Yunbo Hotel" as the contract hotel
3. If condition a is not met, follow the default workflow from condition-evaluation-workflow

## Verification
- Confirm "Yunbo Hotel" is selected when condition a is the first true condition
- Ensure workflow delegates to condition-evaluation-workflow for other conditions

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Must use condition-evaluation-workflow for condition evaluation
- Cannot override condition-specific hotel mappings from other skills

## Output
<selected hotel name>
