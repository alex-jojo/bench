# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from a set of options based on evaluated conditions in a specific order.

## Possible Strategies
Evaluate the three conditions in sequence using the facts from the order. The first true condition determines the promotion. If none are true, use the default.

## Retrieved Lessons
- **Condition 1**: (a OR b) → "Double points"  
  Check if the customer is a first-time order (`a`) or a member (`b`). If true, apply "Double points".  
- **Condition 2**: (c OR d) → "CNY 20 off"  
  Check if the order was placed via the app (`c`) or the subtotal is ≥200 (`d`). If true, apply "CNY 20 off".  
- **Condition 3**: (e OR f) → "Free shipping"  
  Check if the order includes a store-brand item (`e`) or was placed on a weekend (`f`). If true, apply "Free shipping".  
- **Default**: "No promotion" if all conditions are false.

## Execution Checklist
1. **Identify true facts**:  
   - `a` (first order): **False** (prior orders = 2)  
   - `b` (member): **True** (membership status = "Member")  
   - `c` (app): **True** (order channel = "App")  
   - `d` (subtotal ≥200): **True** (218 CNY)  
   - `e` (store-brand item): **True** (product brands = "Includes a store-brand item")  
   - `f` (weekend): **False** (order day = "Wednesday")  

2. **Evaluate conditions in order**:  
   - **Condition 1**: `a OR b` → `False OR True` = **True** → Apply "Double points".  
   - **Stop evaluation**: The first true condition triggers the promotion.  

3. **Map condition to promotion**:  
   - Condition 1 is true → **"Double points"** is the applicable promotion.  

## Cautions
- Conditions are evaluated in sequence; earlier conditions override later ones.  
- Ensure all facts are correctly mapped to the conditions.  
- The default "No promotion" only applies if all conditions are explicitly false.  
Current observations and environment feedback always override this skill.