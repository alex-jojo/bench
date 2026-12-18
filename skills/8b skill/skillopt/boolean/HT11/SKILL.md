

## Ordered Conditions
1. If a (meeting before 09:00) is true → **Songting Hotel**
2. If b (train arrival) is true → **Qinglan Hotel**
3. If c (≥3 nights) is true → **Hechuan Hotel**
Default: **Songting Hotel** (if all conditions fail)

## Condition Mapping
- a = meeting before 09:00 (08:59 is true)
- b = train arrival (true for train, false for flight/car)
- c = ≥3 consecutive nights
- d = arrival after 22:00 (true for 22:00+ arrival)
- e = first visit (false if prior visits)
- f = at least 2 people (true if group travel)

## Priority Rules
1. **a > b > c**: First true condition determines selection
2. **d overrides a**: Arrival after 22:00 always selects Qinglan Hotel
3. **f (group travel) requires d**: Single travelers use default unless arrival time meets d

## Validation Constraints
- If a (meeting before 09:00) is true, **Songting Hotel** is mandatory
- If b (train arrival) is true, **Qinglan Hotel** is mandatory
- If d (arrival after 22:00) is true, **Qinglan Hotel** is mandatory
- Default: **Songting Hotel** only when all conditions (a, b, c, d, e, f) are false
