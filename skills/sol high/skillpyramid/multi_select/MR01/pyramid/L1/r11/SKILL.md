---
name: multi-select-mr01-r11
description: |
  Use R11’s partial evidence to identify confirmed switch settings and distinguish them from unresolved settings.
---

# Room Setup from R11 Partial Evidence

## Purpose
Determine what the failed R11 attempt establishes about the room target without treating its final on-list as correct.

## When to Use
Use the R11 settings directly for a booking with no presentation, remote attendees, no training, a large meeting, and no breakout groups. For other bookings, use R11 only to test candidate device rules.

## Inputs / Expected Context
The current booking attributes, device catalog, and relevant historical records. R11 earned reward 1 for setting `b`, `d`, and `e` on and `f` and `y` off. It submitted with exactly `a`, `b`, `c`, `d`, and `e` on. The `ready` call was accepted, but `task_success` was false.

## Workflow
1. For a matching booking, record `b`, `d`, and `e` as on and `f` and `y` as off. Each reward of 1 confirms that the switch started wrong and was moved to its target state. The failed submission does not invalidate those confirmations.
2. Rule out the exact submitted on-list. Neither `a` nor `c` was tested. If the seven observed IDs are the entire catalog, at least one of `a` and `c` must be off; R11 does not establish which one or whether both are off. If the catalog includes another device, that device might have needed to be on instead.
3. Use successful final on-lists as exact targets for matching booking attributes. When testing policy rules, evaluate each device separately under the two-attribute limit.

[reuse skill: apply-confirmed-room-target | when: one or more switch settings are confirmed for the current booking | provides: verified changes to confirmed mismatches and submission only when the full target matches]

## Verification
Distinguish switch-level reward from final task success: reward 1 confirms the credited setting, while the failed result rules out the submitted on-list without identifying which unconfirmed setting was wrong.

## Constraints / Guardrails
Do not infer an always-on or never-on rule from R11 alone. R11 rules out never-on for `b`, `d`, and `e` and always-on for `f` and `y`. The opposite constants and compatible conditional rules remain possible. For example, R11 cannot distinguish an on-setting driven by remote attendance from one driven by meeting size because both attributes were true.

## Output
Confirmed switch settings for the current booking, with unresolved settings kept explicit unless other evidence establishes the full target.
