# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions (d AND e, a AND c AND f, b) to select the correct promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the six boolean facts a-f.

## Possible Strategies
1. Check condition 1: If merchandise subtotal ≥ CNY200 (d) AND order includes store-brand item (e), apply "Free shipping"
2. If condition 1 fails, check condition 2: If first order (a) AND app order (c) AND weekend order (f), apply "Free shipping"
3. If condition 2 fails, check condition 3: If membership status is "Member" (b), apply "Double points"
4. If all conditions fail, apply default "No promotion"

## Retrieved Lessons
- od-od08-h14-logic: "Free shipping" applies when d AND e are true
- od-od08-h06: Weekend orders with store-brand items (e AND f) can trigger "Free shipping"
- OD-od08-h15: Membership status (b) affects promotion eligibility but must be used only in condition 3

## Execution Checklist
1. Verify d (subtotal ≥ CNY200) and e (store-brand item) are both true
   - If true, select "Free shipping" immediately
2. If step 1 fails, check a (first order), c (app order), and f (weekend)
   - If all true, select "Free shipping"
3. If step 2 fails, check b (membership status)
   - If true, select "Double points"
4. If all conditions fail, select "No promotion" as default

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across conditions
- Do not assume condition order beyond what's specified in the framework
- Membership status (b) is false in this case ("Regular customer"), so condition 3 will not trigger
- The first true condition takes precedence; later conditions are not evaluated

Current observations and environment feedback always override this skill.