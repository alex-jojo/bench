

Ordered Decision Rules:
1. If **e** (first visit to destination) is true → **Hechuan Hotel**.
2. Else if **c AND d** (≥3 nights + arrival ≥22:00) is true → **Yunbo Hotel**.
3. Else if **a AND f** (check-in before 09:00 next day + ≥2 people) is true → **Qinglan Hotel**.
4. Else (all false) → **Songting Hotel**.

Dependencies:
- Condition 1 (e): First visit to destination city.
- Condition 2 (c AND d): Booking covers ≥3 nights AND arrival ≥22:00 on check-in date.
- Condition 3 (a AND f): Meeting starts <09:00 next day AND ≥2 people on trip.

Validation:
- H08/H07: e=true → Hechuan (correct).
- H10: c&d=true → Yunbo (correct).
- H17/H02: default → Songting (correct).
- Success group's e OR b→Qinglan discarded due to H08/H07 contradiction.
- a AND f condition added to satisfy all-six-facts rule.
