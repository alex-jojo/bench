---
name: core-condition-evaluation-logic
description: |
  Sequentially evaluates conditions a→b→c→d→e→f in strict order and returns the first true condition
---

# Core Condition Evaluation Logic

## Purpose  
Provide the fundamental procedural framework for evaluating six conditions in a fixed priority sequence and returning the first true condition for hotel selection.

## When to Use  
When determining the correct hotel through sequential condition evaluation (a→b→c→d→e→f) without any higher-level mappings or overrides.

## Inputs / Expected Context  
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)  
- No predefined hotel mappings (these are managed by higher-level skills)  

## Workflow  
1. Evaluate condition **a** (meeting starts before 09:00 on morning after check-in).  
2. If **a** is false, evaluate condition **b** (intercity train as final leg).  
3. If **b** is false, evaluate condition **c** (≥3 consecutive nights).  
4. If **c** is false, evaluate condition **d** (arrival ≥22:00 on check-in date).  
5. If **d** is false, evaluate condition **e** (first visit to destination).  
6. If **e** is false, evaluate condition **f** (group size ≥2).  
7. Return the first true condition in the sequence.  

## Verification  
Confirm that conditions were evaluated in strict priority order (a→b→c→d→e→f) and that the first true condition was identified without overriding earlier evaluations.

## Constraints / Guardrails  
- Conditions must be evaluated in the exact specified sequence.  
- No condition may override a previously evaluated true condition.  
- No hotel mappings are defined at this level; they are managed by higher-level skills.  

## Output  
The name of the first true condition in the evaluation sequence (a, b, c, d, e, or f).
