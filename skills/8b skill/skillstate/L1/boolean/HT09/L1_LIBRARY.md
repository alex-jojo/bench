# L1 Skill Library

## HT09-001

The reusable skill is: **If the lead guest arrives after 22:00 on the check-in date (d = true) and it is their first visit (e = true), the correct hotel is not Qinglan Hotel.** This rule excludes Qinglan in scenarios where arrival time exceeds the 22:00 cutoff and the destination is new, aligning with the example where Qinglan was incorrectly selected. The skill leverages the interplay between arrival timing (d) and first-time visit status (e) to prioritize alternatives.

## HT09-002

The skill is to prioritize **condition a** (a meeting starts strictly before 09:00 on the day after check-in) as the deciding factor. If **a is true**, the correct hotel is not "Songting Hotel" (as all submitted labels were incorrect in this instance). Instead, the correct hotel corresponds to the first true condition, which in all cases is **a**. This implies the correct hotel is determined by **a**, but the specific mapping to a hotel (other than Songting) requires additional data. The rejection of "Songting Hotel" in all cases suggests that **a** maps to a hotel other than Songting, but the exact hotel depends on unobserved patterns. Thus, the rule is: **If condition a is true, select the hotel corresponding to condition a (excluding Songting Hotel)**.

## HT09-003

The skill is to select a hotel that is **not Yunbo** when the lead guest is visiting the city for the first time (**e = true**) and the hotel arrival is at or after 22:00 on the check-in date (**d = true**). This condition combines the first-time visit (e) and late arrival (d) to exclude Yunbo, as all observed cases where the submitted label was incorrect met both criteria. The rule leverages the interplay between the lead guest's familiarity with the destination and arrival timing to prioritize alternative hotels.

**Testable condition**: If **e (first visit)** is true **and** **d (arrival ≥22:00)** is true, the correct hotel is **not Yunbo**. This rule excludes Yunbo in scenarios where the lead guest’s first-time visit coincides with late-night arrivals, aligning with observed patterns where submissions for Yunbo were incorrect.

## HT09-004

The reusable skill is: **If the booking covers at least three consecutive nights (condition c) or the hotel arrival time is at or after 22:00 on the check-in date (condition d), select the Hechuan Hotel.** This rule aligns with both observed cases where the correct label was Hechuan Hotel, as one case satisfied condition c (three nights) and the other satisfied condition d (arrival after 22:00). The skill prioritizes these conditions to determine the required hotel, ensuring consistency across similar scenarios.

## HT09-005

The reusable skill is: **If the lead guest arrives by train (fact b is true), select Qinglan Hotel.** This rule aligns with the observation where the correct choice was Qinglan Hotel when the lead guest used a high-speed train (fact b = true). The condition prioritizes train arrival over other factors, ensuring the hotel selection matches the transportation method, which is critical for coordinating arrival times and meeting schedules.

## HT09-006

The reusable skill is to select **Songting Hotel** when **either** the first meeting starts strictly before 09:00 (condition a) **or** the stay includes at least three consecutive nights (condition c). If neither condition is met, the default (which in this case is also Songting) applies. This pattern holds across all three observations, where Songting was correct when a or c was true, and the default (Songting) was used in the second case where both a and c were false.

**Testable Condition**:\
If **a is true** (meeting before 09:00) **or** **c is true** (three consecutive nights), then the correct hotel is **Songting Hotel**. If neither is true, the default (Songting) is selected.\

This rule aligns with the observations, where Songting was consistently correct under these conditions.

## HT09-007

The reusable skill is to select the **Yunbo Hotel** when **any of the following conditions** is met:\
- **a** (a meeting starts strictly before 09:00 on the day after check-in),\
- **b** (the lead guest arrives via train, excluding coach, flight, or car),\
- or **c** (the booking covers at least three consecutive nights).\

This rule aligns with all four observed cases where the submitted label was correct. If none of these conditions apply, the default (e.g., another hotel) would be used, but the provided data only includes scenarios where at least one of these conditions is true.
