# Hotel Selection for Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, which evaluates conditions a-f in sequence to determine the first applicable hotel mapping.

## Possible Strategies
Evaluate the six conditions (a-f) in the specified order (a → b → c → d → e → f). The first true condition determines the hotel. If no conditions are true, apply the default selection. Use retrieved lessons to map specific condition combinations to hotel options.

## Retrieved Lessons
- **HT-ht03-h02**: Maps condition **d** (arrival ≥ 22:00 on check-in date) to **Yunbo Hotel**.
- **HT-ht03-h10**: Maps **e (first visit)** + **d (late arrival)** to **Songting Hotel**.
- **HT-ht03-h08**: Maps **e (first visit)** + **b (train arrival)** to **Songting Hotel**.
- **HT-ht03-h20**: Maps **b (train arrival)** with **c (three nights)** and **d (late arrival)** to **Yunbo Hotel**.
- **condition-evaluation-for-hotel-selection**: Evaluates conditions in strict order and selects the first true condition's hotel mapping.

## Execution Checklist
1. Parse the trip details to identify the values of conditions a-f:
   - **a**: Meeting starts before 09:00 on the morning after check-in (true: 08:30).
   - **b**: Final intercity leg is a train (true: high-speed train).
   - **c**: Booking covers three consecutive nights (false: one-night stay).
   - **d**: Arrival at or after 22:00 on check-in date (true: 23:00).
   - **e**: First visit to the destination (true).
   - **f**: At least two travelers (true: 2 people).

2. Evaluate conditions in the specified order:
   - **a** is true (meeting at 08:30), so the hotel is determined by **a**'s mapping. However, no retrieved skill explicitly defines **a**'s hotel.
   - Since **a** is true, the evaluation stops here, and **a**'s hotel is selected. However, this contradicts the retrieved skills' focus on **b**, **d**, and **e**.
   - If **a**'s mapping is undefined, proceed to the next condition (**b** is true: train arrival). Use **HT-ht03-h08** or **HT-ht03-h10** to determine the hotel based on **b** and **e** or **d**.

3. If **a** is false, check **b** (train arrival). Since **b** is true, map to **Yunbo Hotel** (HT-ht03-h20) if **c** and **d** are also true. However, **c** is false, so **HT-ht03-h08** (e and b) applies, mapping to **Songting Hotel**.

4. If **b** is false, check **c** (three nights). **c** is false, so proceed to **d** (true: 23:00 arrival). Use **HT-ht03-h02** to map **d** to **Yunbo Hotel**.

5. If **d** is false, check **e** (first visit). **e** is true, and if **d** is also true, use **HT-ht03-h10** to map to **Songting Hotel**.

6. If **e** is false, check **f** (group travel). **f** is true, but no retrieved skill explicitly maps **f** to a hotel.

7. If all conditions are false, apply the default hotel (not explicitly defined in retrieved skills).

## Cautions
- **a**'s hotel mapping is not defined in retrieved skills, leading to ambiguity if **a** is true.
- **HT-ht03-h20** requires **c** to be true, which is false here, so **HT-ht03-h08** or **HT-ht03-h10** applies instead.
- **HT-ht03-h10** and **HT-ht03-h08** both map **e** and **d** or **e** and **b** to **Songting Hotel**, which is likely the correct selection given the trip details.
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f) to avoid incorrect mappings.

Current observations and environment feedback always override this skill.