---
name: ht-ht07-h20
description: |
  Hotel selection for instance H20 using condition evaluation process with Hechuan Hotel mapping for condition c
---

# HT-ht07-h20 Hotel Selection

## Purpose
Selects the appropriate hotel based on trip conditions using the standardized evaluation process, with specific mapping for condition c.

## When to Use
When evaluating hotel options for a business trip where condition c (booking covers at least three consecutive nights) is true.

## Inputs / Expected Context
- Trip itinerary data including check-in date, meeting times, travel modes, stay duration, and group size
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: condition priority order]
2. If condition c ("booking covers at least three consecutive nights") is true, select Hechuan Hotel
3. If all conditions are false, default to Qinglan Hotel

## Verification
Confirm Hechuan Hotel is selected when condition c is true, and Qinglan Hotel is used only when all conditions are false.

## Constraints / Guardrails
- Only applicable when condition c is true
- Overrides default selection when condition c is met
- Maintains strict condition evaluation order as defined in the shared process

## Output
Selected hotel name (Hechuan Hotel when condition c is true, Qinglan Hotel as default)
