# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions evaluated against order characteristics

## Possible Strategies
Evaluate conditions in sequence using shared logic:
1. Check if app-based (c) AND store-brand item (e) → "Free shipping"
2. Check if store-brand item (e) is first true → "Free shipping"
3. Check if Saturday (f) → "Double points"
Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Free shipping applies when app-based (c) and store-brand item (e) are both true
- Store-brand item (e) takes priority when conditions are evaluated sequentially
- Saturday (f) orders qualify for "Double points" promotion
- Default promotion is "No promotion" when all conditions are false

## Execution Checklist
- Check if order was placed through app (c) and includes store-brand item (e)
- If not, check if store-brand item (e) is true
- If not, check if order was placed on Saturday (f)
- If none apply, use default "No promotion"

## Cautions
- Conditions must be evaluated in exact order
- "Free shipping" takes priority over "Double points"
- Default only applies when all conditions are false
- Ensure store-brand item (e) is verified as true

Current observations and environment feedback always override this skill.