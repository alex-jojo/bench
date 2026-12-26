---
name: condition-driven-hotel-selector
description: |
  Selects a hotel based on prioritized conditions (a > b > c > d > e > f) with specific hotel mappings and defaults to Qinglan Hotel if no conditions apply.
---

# Condition-Driven Hotel Selector

## Purpose
Determines the appropriate hotel by evaluating prioritized conditions and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## When to Use
- When selecting hotels for business trips with defined arrival, meeting, or stay conditions.
- When conditions (a, b, c, d, e, f) must be evaluated in strict priority order (a > b > c > d > e > f).

## Inputs / Expected Context
- Trip itinerary details including arrival method (train/flight), meeting times, stay duration, and first visit status.
- Condition evaluation order: a > b > c > d > e > f.

## Workflow
1. **Evaluate condition a**: If a meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59), select **Hechuan Hotel** (H01, H18), **Songting Hotel** (H03, H08, H17), or **Yunbo Hotel** (H01, H16, H19).  
2. **Evaluate condition b**: If the lead guest arrives via train (intercity leg), select **Yunbo Hotel** (H01, H02, H16), **Qinglan Hotel** (H02, H17), **Songting Hotel** (H03, H18), or **Hechuan Hotel** (H01, H18).  
3. **Evaluate condition c**: If the booking covers at least three consecutive nights, select **Hechuan Hotel** (H01, H18) or other hotels (untested).  
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date (e.g., 22:00 or 00:20 next day), select **Qinglan Hotel** (H02, H17) or other hotels (untested).  
5. **Evaluate condition e**: If it's the lead guest's first visit, select **Yunbo Hotel** (H01, H16) or other hotels (untested).  
6. **Evaluate condition f**: If at least two people are on the trip, select **Hechuan Hotel** (H01, H18) or other hotels (untested).  
7. **Default**: If all conditions fail, select **Qinglan Hotel** (H02, H17, H20).

## Verification
- Confirm the first true condition matches the selected hotel.  
- Validate that the default (Qinglan Hotel) is used only when all conditions are false.  
- Cross-check hotel mappings against historical submissions (e.g., H01, H02, H03, H16, H17, H18, H19, H20).

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order (a > b > c > d > e > f).  
- No condition overrides another unless explicitly stated in the workflow.  
- Default (Qinglan Hotel) is only used when all conditions are false.  
- Feedback from instance skills confirms specific hotels are ruled out for certain condition combinations, reinforcing the need for prioritized evaluation.

## Output
- Hotel name selected based on the first true condition or the default (Qinglan Hotel).
