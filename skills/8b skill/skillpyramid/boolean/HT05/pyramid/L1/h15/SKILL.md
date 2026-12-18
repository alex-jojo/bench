---
name: ht-ht05-h15
description: |
  Selects the correct hotel for instance H15 by reusing the condition-evaluation-process skill.
---

# HT-ht05-h15 Hotel Selection for Instance H15

## Purpose
Selects the appropriate hotel based on condition evaluation for instance H15, reusing the standardized condition-checking process.

## When to Use
When selecting a hotel for instance H15 with conditions: a=true, b=false, c=false, d=false, e=false, f=true.

## Inputs / Expected Context
- Conditions: a=true, b=false, c=false, d=false, e=false, f=true
- Default hotel: Songting Hotel (as Qinglan Hotel was ruled out)

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a=true, b=false, c=false, d=false, e=false, f=true | provides: first true condition's hotel mapping]
2. The process evaluates conditions in order (a → b → c → d → e → f) and applies the first true condition's mapping.
3. Since **a** is true (meeting before 09:00), the hotel associated with **a** is selected.
4. Avoid **Qinglan Hotel** due to incorrect feedback; prioritize hotels linked to **a** (meeting time) and **f** (group size).

## Verification
Confirm that the hotel selection follows the condition-evaluation-process and excludes Qinglan Hotel.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- The first true condition's mapping determines the selection.
- Default (Songting Hotel) is only used if all conditions are false.

## Output
The hotel selected based on the first true condition (a) or the default option (Songting Hotel).
