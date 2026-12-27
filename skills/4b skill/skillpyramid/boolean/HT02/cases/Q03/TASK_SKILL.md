# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's intercity travel method (train) and arrival timing, following the company's travel policy.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a, b, c, d, e, f sequentially. The first true condition determines the hotel.
2. **Train Arrival (Condition b)**: If the lead guest arrives by train (b = true), prioritize hotels not associated with Songting Hotel (e.g., Hechuan Hotel).
3. **Arrival Timing (Condition d)**: If arrival is after 22:00 (d = true), confirm this aligns with train-based criteria.
4. **First Visit (Condition e)**: If the lead guest is visiting for the first time (e = true), consider this as a secondary factor.

## Retrieved Lessons
- **HT-ht02-h06**: When the lead guest arrives by train (b = true) and arrives after 22:00 (d = true), the correct hotel is **Hechuan Hotel**.
- **HT-ht02-h17**: Train arrivals (b = true) exclude **Songting Hotel** as the correct choice.
- **HT-ht02-h02**: If condition a (meeting starts before 09:00) is true, **Songting Hotel** is selected, but this does not apply here.

## Execution Checklist
- **Check Arrival Method**: Confirm the lead guest arrives by train (b = true).
- **Check Arrival Time**: Verify arrival is at or after 22:00 (d = true).
- **Check Meeting Time**: The first meeting starts at 09:10, which is after 09:00, so condition a is false.
- **Check Traveler Count**: The lead guest is traveling alone (f = false).
- **Apply First True Condition**: Since b is true (train arrival), select **Hechuan Hotel** based on the train-based criteria.

## Cautions
- **Condition Priority**: Always evaluate conditions in the specified order (a → b → c → d → e → f). Even if other conditions are true, the first true condition takes precedence.
- **Ambiguity in Train Criteria**: If the train-based rule (b) is true but the hotel is not Hechuan, further context (e.g., hotel proximity to the train station) may be required.
- **First Visit and Traveler Count**: While e = true (first visit) and f = false (solo travel), these do not override the train arrival condition in this scenario.

Current observations and environment feedback always override this skill.