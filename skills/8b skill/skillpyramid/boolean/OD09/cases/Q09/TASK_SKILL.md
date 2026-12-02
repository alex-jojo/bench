# Promotion Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate conditions in sequence: first check if the order includes a store-brand item (e), then check if placed via app (c), then check if placed on Saturday (f). The first true condition determines the promotion. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **od-od09-h06**: "Double points" applies when both app (c) and store-brand (e) are true.
- **od-od09-h13**: "CNY 20 off" applies when store-brand (e) is the first true condition.
- **od-od09-h08**: "CNY 20 off" applies when app (c) and subtotal ≥200 (d) are true (but d is false here).

## Execution Checklist
1. **Check store-brand item (e)**: True (order includes store-brand item).  
   - If true, apply "CNY 20 off" (from od-od09-h13).  
2. **Check app placement (c)**: True (order placed via app).  
   - If e was already true, skip. If e was false, apply "Double points" (from od-od09-h06).  
3. **Check Saturday order (f)**: True (order placed on Saturday).  
   - If previous conditions failed, apply "CNY 20 off" (from od-od09-h13).  
4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Conditions must be evaluated in the exact order: e → c → f.  
- "Double points" only applies if both c and e are true **and** e is not the first true condition.  
- "CNY 20 off" applies if e is the first true condition or if c and d are true (but d is false here).  
- "No promotion" is the default if all conditions fail.  
Current observations and environment feedback always override this skill.