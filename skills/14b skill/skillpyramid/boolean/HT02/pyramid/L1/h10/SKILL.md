---
name: ht-ht02-h10
description: |
  Selects Hechuan Hotel when three consecutive nights (c) are true, using core condition evaluation logic
---

# Hotel Selection for Three-Night Stays with Core Evaluation

## Purpose
Determine if Hechuan Hotel is required based on three consecutive nights (c), leveraging the core sequential condition evaluation framework.

## When to Use
When a trip includes three consecutive nights and the core condition evaluator returns condition c as true.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Predefined hotel mapping for condition c → Hechuan Hotel
- Core condition evaluation order (a → b → c → d → e → f) via shared skill

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in sequence a→b→c→d→e→f]
2. If the core evaluator returns condition c (three consecutive nights), select Hechuan Hotel
3. If no conditions are met, default to Songting Hotel per higher-level rules

## Verification
Confirm the core evaluator was called and that Hechuan Hotel was selected only when condition c (three consecutive nights) was the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Only triggers when condition c is the first true in the sequence
- Relies on core skill for evaluation sequence integrity
- Default fallback must be explicitly managed by higher-level rules

## Output
Hechuan Hotel if condition c is the first true condition, otherwise result from higher-level default rules
