# Evaluate Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, using ordered condition evaluation (a → e AND d → b → c → default).

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if condition **a** (meeting before 09:00) is true → **Songting Hotel**
2. If false, check if **e AND d** (first visit + late arrival) is true → **Yunbo Hotel**
3. If false, check if **b** (train arrival) is true → **Hechuan Hotel**
4. If false, check if **c** (≥3 nights) is true → **Qinglan Hotel**
5. If all false, use **default** (Songting Hotel)

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection**: Provides the core evaluation framework with strict order [a, e AND d, b, c, default].
- **HT-ht09-h20**: Maps **d** (late arrival) to **Hechuan Hotel** when it is the first true condition.
- **HT-ht09-h09**: Maps **b** (train arrival) to **Hechuan Hotel** when it is the first true condition.
- **HT-ht09-h10**: Confirms **a** maps to **Songting Hotel** and validates condition evaluation order.

## Execution Checklist
1. Parse trip details:
   - Meeting starts at **08:59** (a = true)
   - Lead guest has **visited before** (e = false)
   - Arrival at **21:59** (d = false)
   - Arrived by **train** (b = true)
   - Booking for **3 nights** (c = true)
   - Solo traveler (f = false)

2. Evaluate conditions in order:
   - **a** is true → **Songting Hotel** is selected immediately.
   - No further conditions are evaluated due to strict ordering.

3. Confirm hotel selection matches **a → Songting Hotel** mapping.

## Cautions
- **Strict evaluation order** must be followed: a → e AND d → b → c → default.
- **Arrival time cutoff**: 21:59 is **before** 22:00 → **d = false**.
- **Solo traveler status** (f = false) does not affect condition **a**, but impacts other rules (e.g., HT-ht09-h10).
- Do not override condition order or hotel mappings from retrieved skills.

Current observations and environment feedback always override this skill.