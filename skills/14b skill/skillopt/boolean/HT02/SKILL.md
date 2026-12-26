

## Ordered Decision Rules

### Condition 1: Early meeting with ≥2 travelers
If `a = true` (meeting before 09:00) AND `f = true` (≥2 travelers), select **Yunbo Hotel**.

### Condition 2: Train arrival with ≥3 nights
If `b = true` (train arrival) AND `c = true` (≥3 nights), select **Qinglan Hotel**.

### Condition 3: First visit with late arrival
If `e = true` (first visit) AND `d = true` (arrival ≥22:00), select **Hechuan Hotel**.

### Default
If none apply, select **Songting Hotel**.

## Fact Definitions
- **a**: Meeting starts strictly before 09:00 on morning after check-in
- **b**: Lead guest's final intercity leg is train (high-speed or conventional)
- **c**: Booking covers ≥3 consecutive nights
- **d**: Arrival at/after 22:00 on check-in date
- **e**: First visit to destination city
- **f**: ≥2 travelers including lead guest

## Rule Constraints
1. Each fact (a-f) is used exactly once across conditions
2. Qinglan Hotel is only selected for (b AND c)
3. Default (no conditions met) always selects Songting Hotel
4. Yunbo Hotel only for (a AND f), Hechuan only for (d AND e)
