# L1 Skill Library

## HT04-001

**Revised Skill:**\
The target label is **Hechuan Hotel**, selected when **at least two people are on the trip (f)** and **no higher-priority conditions apply**. The conditions are prioritized to resolve conflicts between arrival timing, transportation, and stay duration.\

**Condition:**\
If **f (at least two people)** is true and **none of the following are true**:\
- **c AND e (three+ nights + first visit)**\
- **b AND d (train arrival + late arrival)**\
- **a (meeting before 09:00)**\
Then select **Hechuan Hotel**.\

**Predicted Correctness:**\
True (based on cross-feedback patterns where Hechuan is the fallback for unmet higher-priority conditions).\

**Revised Logic:**\
1. **Priority 1: c AND e** → Select **Songting Hotel** for first-time visitors with extended stays.\
2. **Priority 2: b AND d** → Select **Qinglan Hotel** for train arrivals after 22:00.\
3. **Priority 3: a** → Select **Yunbo Hotel** for early meetings.\
4. **Default (f)** → Select **Hechuan Hotel** if none of the above apply.\

**Uncertainty:**\
The exact interaction between **f** and other conditions remains unobserved in some cases, leaving edge scenarios (e.g., overlapping priorities) unresolved.\

**Key Adjustments:**\
- The original logic incorrectly prioritized **c AND e** over **f**, leading to errors in cross-feedback.\
- The revised skill ensures **f** acts as a fallback only when higher-priority conditions fail, aligning with observed correctness in counterexamples.\
- The default now explicitly depends on **f**, resolving ambiguities in cases where multiple conditions are met.

## HT04-002

The skill is to prioritize hotels based on the lead guest's first visit status and the mode of intercity travel. If the lead guest arrives by train (b) and it is their first visit to the city (e), the correct hotel is not Qinglan. This is because both observations involved train arrival (b) and either a first visit (e) or an early meeting (a), yet Qinglan was incorrectly selected. The rule excludes Qinglan in scenarios where train travel (b) aligns with either a first visit (e) or an early morning meeting (a), suggesting these conditions map to alternative hotels.\

**Testable condition**: If (b is true AND (e is true OR a is true)), then the correct hotel is not Qinglan. This rule accounts for the observed cases where Qinglan was incorrectly chosen despite meeting these conditions.

## HT04-003

The reusable skill is determined by prioritizing the lead guest's intercity arrival method (b) and the number of travelers (f). If the lead guest arrives by train (b = true), select **Hechuan Hotel**. If there are at least two people (f = true), select **Yunbo Hotel**. Otherwise, default to the hotel associated with the first true condition among a, c, or d. This rule aligns with the observed outcomes: **Hechuan Hotel** for train arrivals and **Yunbo Hotel** for group trips.

**Testable Condition:**\
If the lead guest arrives by train (b = true) or the trip includes at least two people (f = true), the correct hotel is **Hechuan Hotel** (for b) or **Yunbo Hotel** (for f), respectively. Otherwise, evaluate conditions a (early meeting), c (three nights), or d (arrival after 22:00) to select the matching hotel.

## HT04-004

**Skill:**\
If the lead guest arrives by train (b is true) and the hotel arrival is at or after 22:00 on the check-in date (d is true), then the correct hotel is not Yunbo Hotel.\

**Rationale:**\
In the first example, both conditions (b and d) are true, and the submitted label (Yunbo Hotel) was incorrect. This suggests that when these conditions overlap, Yunbo is not the optimal choice. The second example lacks both conditions (b and d are false), so the rule does not apply. The skill focuses on prioritizing hotels other than Yunbo in scenarios where train travel and late arrivals align, ensuring alignment with the lead guest's early morning meeting needs and potential logistical constraints.

## HT04-005

The reusable skill is to select the **Hechuan Hotel** when **any of the following conditions are met**:\
- The first meeting on the day after check-in starts **strictly before 09:00** (condition **a** is true).\
- The lead guest’s intercity leg is a **train** (condition **b** is true).\
- The booking covers **at least three consecutive nights** (condition **c** is true).\
- If all three conditions (a, b, c) are false, the default is **Hechuan Hotel**.\

This rule prioritizes early morning meetings, train arrivals, and extended stays, aligning with the observed pattern where Hechuan was consistently chosen across all cases. The default ensures coverage even when none of the specific conditions apply.

## HT04-006

The reusable skill is: **If the lead guest arrives by train (b is true) and the arrival time is after 22:00 (d is true), then Qinglan Hotel is the correct choice.** This condition prioritizes train arrival and late-night check-in, which aligns with the example where both factors were true, leading to the correct selection. The rule excludes other labels by focusing on these specific triggers, ensuring Qinglan is chosen when these conditions are met.

## HT04-007

**Revised Skill:**\
**Target Label:** Songting Hotel\
**Condition:** If the meeting starts strictly before 09:00 (a = true) and the lead guest arrives by train (b = true), select Hechuan Hotel. If the meeting starts at or after 09:00 (a = false) or the lead guest arrives by train (b = true) but the meeting starts at 09:00 (a = false), select Songting Hotel. Otherwise, default to Qinglan Hotel.\

**Predicted Correctness:**\
- **True** if (a = true and b = true) → Hechuan Hotel.\
- **True** if (a = false or b = true with a = false) → Songting Hotel.\
- **Default (Qinglan Hotel)** if neither condition applies.\

**Rationale:**\
- The core distinction lies in **a (meeting time)** and **b (train arrival)**. When **a = true** (meeting < 09:00) and **b = true** (train arrival), **Hechuan Hotel** is selected. For all other scenarios (including **a = false** or **b = true** with **a = false**), **Songting Hotel** is the default.\
- **Qinglan Hotel** serves as the fallback for cases where **a** and **b** are not explicitly triggering the other conditions.\
- The **cross_feedback** highlights that **Hechuan Hotel** is sometimes incorrect when **a = true** and **b = true**, suggesting edge cases (e.g., meeting at 09:00) may require further validation.\

**Uncertainty:**\
- **Ambiguity in meeting time thresholds** (e.g., 09:00 vs. 09:10) and **train arrival interactions** with other variables (e.g., c, d, e, f) remain unresolved.\
- **Cross_feedback** indicates that **Songting Hotel** is often correct even when **a = true** or **b = true**, suggesting the original skill’s focus on **a** and **b** may be overcomplicated.\

**Key Takeaway:**\
The revised rule prioritizes **a** (meeting time) and **b** (train arrival) but acknowledges that **Songting Hotel** is the most consistent default, with **Hechuan Hotel** reserved for specific train + early meeting scenarios. Further validation is needed for edge cases involving **a = false** and **b = true**.
