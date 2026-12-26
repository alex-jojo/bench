---
name: HT-ht07-h13
description: |
  Select Songting Hotel when condition a is true, with fallback to default Qinglan Hotel via reuse if all conditions are false.
---

# Songting Hotel Selection with Default Fallback

## Purpose
Determine Songting Hotel as the selection when condition a (early morning meeting) is true, and fall back to Qinglan Hotel as the default when all six conditions (a-f) are false using a reuse reference.

## When to Use
This skill is used when evaluating condition a first in the ordered sequence of conditions (a → b → c → default). If a is true, Songting Hotel is selected. If a is false, subsequent conditions are evaluated, and if none apply, the default Qinglan Hotel is selected via reuse.

## Inputs / Expected Context
- Condition a status (true or false)
- Status of conditions b and c (evaluated in order)
- All six conditions (a-f) must be explicitly checked in sequence

## Workflow
1. Check if condition a is true (meeting starts strictly before 09:00).
2. If a is true, select **Songting Hotel** immediately.
3. If a is false, evaluate conditions b and c in order.
4. If none of a, b, or c are true, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection].

## Verification
- Confirm condition a is explicitly checked first.
- Ensure fallback to [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection] occurs only when all conditions (a-f) are false.
- Validate alignment with historical data where Songting Hotel was selected for a=true and Qinglan Hotel for all conditions false.

## Constraints / Guardrails
- This skill only handles condition a and its fallback logic.
- Does not override other condition-specific rules (b, c).
- Requires sequential evaluation of conditions a → b → c before default.
- Fallback must use explicit reuse reference to default-qinglan-hotel-selection.

## Output
- **Songting Hotel** when a is true.
- **Qinglan Hotel** (via [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection]) when all conditions (a-f) are false.
