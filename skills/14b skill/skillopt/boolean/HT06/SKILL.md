

## Final Ordered Decision Rules

1. If **a** (meeting starts strictly before 09:00) is true → Select **Yunbo Hotel**
   - Confirmed by exclusions in H01/H09/H12/H19
   - Exception: If **a AND d** (arrival ≥22:00 on check-in date) → Select **Qinglan Hotel** (from H14)

2. If **c** (three consecutive nights) is true → Select **Hechuan Hotel**
   - Validated by H01 where Qinglan was incorrectly selected

3. If **b AND d** (train arrival ≥22:00) is true → Select **Hechuan Hotel**
   - Confirmed by H13 where Songting was incorrectly selected

4. If **a AND e** (first visit + meeting before 09:00) is true → Select **Songting Hotel**
   - From success group (H14)

5. If **b AND f** (train + ≥2 travelers) is true → Select **Qinglan Hotel**
   - From success group (H14)

6. If **c AND d** (three nights + arrival ≥22:00) is true → Select **Yunbo Hotel**
   - From success group (H14)

7. Default (all conditions false) → Select **Songting Hotel**
   - Confirmed by H04/H13/H12 (higher support_count=5)

**Exclusion Constraints**

- When **a** is true, **Qinglan Hotel** and **Songting Hotel** are excluded (unless a AND d applies)
- When **d** is true, **Yunbo Hotel** is excluded
- When **b** is false (non-train arrival), **Qinglan Hotel** is excluded
- When **e** is false, **Songting Hotel** is excluded (from H05)
