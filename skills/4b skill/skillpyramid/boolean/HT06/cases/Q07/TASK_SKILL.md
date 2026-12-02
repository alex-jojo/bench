# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, transportation modes, and arrival details.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the hotel. If a condition is true, apply its rule; otherwise, use the default. Conditions include meeting timing, transportation type, stay duration, arrival time, first visit status, and group size.

## Retrieved Lessons
- **Condition a (meeting before 09:00 after check-in):** When true, the hotel is determined by this condition. In the provided example, a meeting at 08:45 (before 09:00) satisfies this condition, leading to the selection of **Yunbo Hotel**.
- **Condition b (train travel):** If true, the hotel is **Yunbo Hotel**. However, in this scenario, the lead guest's intercity leg is a flight, making this condition false.
- **Condition d (arrival after 22:00):** True in this case, but since condition a is true, it is not evaluated.
- **Condition e (first visit):** True, but does not override condition a.
- **Condition f (group size):** False, as only the lead guest is traveling.

## Execution Checklist
1. **Check condition a:** The meeting starts at 08:45, which is before 09:00. This condition is **true**.
2. **Apply condition a:** Since a is true, the hotel is determined by this condition. According to retrieved skills, this leads to **Yunbo Hotel**.
3. **Verify other conditions:** Conditions b (train), c (three nights), and d (arrival time) are either false or irrelevant due to a being the first true condition.
4. **Finalize selection:** Based on condition a, the correct hotel is **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting rules from different conditions must be resolved by prioritizing the first true condition.
- Verify arrival and meeting times against cutoffs to ensure accuracy.
- If the first true condition leads to an incorrect result (as per feedback), re-evaluate the conditions in order and consider the default rule if necessary.