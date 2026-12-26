# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, Qinglan) based on the company's travel policy by evaluating conditions a through f in strict order, using the first true condition or the default if none apply.

## Possible Strategies
1. **Parse trip details** to identify applicable facts (a-f).
2. **Evaluate conditions in strict order** (a → b → c → d → e → f).
3. **Select the hotel** corresponding to the first true condition.
4. **Apply the default** if no conditions are met.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Evaluates conditions in order (a → b → c → d → e → f) and applies the first true condition.
- **hotel-selection-ordered-condition-evaluation**: Confirms the strict evaluation sequence and default fallback.
- **HT-ht03-h03**: Indicates that when `e AND d` are true, the hotel mapping must be re-evaluated if previous submissions were incorrect.
- **HT-ht03-h06**: Shows that when `a` is true, the hotel associated with `a` should be selected (e.g., avoiding incorrect labels like Hechuan).
- **HT-ht03-h05**: Highlights that `a` being true excludes Qinglan Hotel in similar scenarios.

## Execution Checklist
1. **Check condition a**: Is the first meeting after check-in strictly before 09:00?  
   - In this case: **True** (meeting at 08:20).  
   - If true, select the hotel associated with **a** (e.g., Yunbo Hotel based on historical feedback).
2. **If a is false**, check condition b: Is the lead guest’s final intercity leg a train?  
   - In this case: **False** (arrived by car).  
3. **If b is false**, check condition c: Are there at least three consecutive nights?  
   - In this case: **False** (2 nights).  
4. **If c is false**, check condition d: Is arrival at or after 22:00 on the check-in date?  
   - In this case: **True** (23:10).  
   - If true, select the hotel associated with **d** (e.g., Songting Hotel).  
5. **If d is false**, check condition e: Is this the lead guest’s first visit?  
   - In this case: **False** (visited before).  
6. **If e is false**, check condition f: At least two people on the trip?  
   - In this case: **True** (2 people).  
   - If true, select the hotel associated with **f** (e.g., Hechuan Hotel).  
7. **If all are false**, apply the default (Qinglan Hotel).

## Cautions
- Ensure conditions are evaluated in the strict order **a → b → c → d → e → f**.
- Historical feedback indicates that **Qinglan Hotel** may be excluded when **a** is true (e.g., HT-ht03-h05).
- If **a** is true, avoid incorrect labels like **Hechuan Hotel** (HT-ht03-h06).
- Default selection (**Qinglan Hotel**) is only used when **all conditions are false**.

Current observations and environment feedback always override this skill.