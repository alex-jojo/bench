# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the company's travel policy, which evaluates trip metadata conditions in a strict order.

## Possible Strategies
Evaluate conditions a through f in sequence (a → b → c → d → e → f) and select the hotel corresponding to the first true condition. If all conditions are false, apply the default hotel.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order (a → b → c → d → e → f), and the first true condition determines the hotel.
- **HT-ht06-h08**: When condition a is true (meeting starts before 09:00), the hotel must not be Songting Hotel.
- **HT-ht06-h02**: If conditions a (early meeting), b (train arrival), and c (≥3 nights) are all true, Qinglan Hotel is selected.

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in before 09:00?
   - In this case: **Yes** (meeting at 08:20).
   - **If true**, apply the hotel rule for condition a. However, **HT-ht06-h08** indicates that Songting Hotel is incorrect when a is true.
2. **Check condition b**: Is the lead guest's final intercity leg a train?
   - In this case: **Yes** (intercity train).
   - **If true**, apply the hotel rule for condition b. However, **HT-ht06-h02** shows that if a, b, and c are all true, Qinglan Hotel is selected.
3. **Check condition c**: Is the booking for ≥3 consecutive nights?
   - In this case: **Yes** (5 nights).
   - **If true**, apply the hotel rule for condition c. **HT-ht06-h02** confirms that when a, b, and c are all true, Qinglan Hotel is selected.
4. **If none of a, b, or c are true**, proceed to check d, e, f, and apply the default hotel.

## Cautions
- **Condition a** (early meeting) may not map to Songting Hotel (as shown in HT-ht06-h08).
- **Condition b** (train arrival) and **condition c** (≥3 nights) together may map to Qinglan Hotel (as shown in HT-ht06-h02).
- Ensure conditions are evaluated in the exact order specified (a → b → c → d → e → f).
- If a is true, avoid Songting Hotel based on HT-ht06-h08's example.

Current observations and environment feedback always override this skill.