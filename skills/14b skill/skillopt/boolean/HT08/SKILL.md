

## Ordered Conditions for Hotel Selection

1. **Condition A**: `a` (Meeting starts before 09:00) → **Songting Hotel**
   - Example: Trajectory H03 (meeting at 08:30) maps to Songting.

2. **Condition B**: `b AND c` (Train arrival + ≥3 nights) → **Hechuan Hotel**
   - Example: Trajectory H07 (3 nights) maps to Hechuan.

3. **Condition C**: `d AND e` (Arrival ≥22:00 + first visit) → **Qinglan Hotel**
   - Example: Trajectory H17 (train + first visit) maps to Qinglan.

4. **Default**: `f` (Trip size ≥2) → **Songting Hotel**
   - Example: Trajectory H18 (arrival at 23:10) maps to Songting.

**Fact Usage**

- Condition A uses fact **a**
- Condition B uses facts **b** and **c**
- Condition C uses facts **d** and **e**
- Default uses fact **f** (trip size ≥2)
