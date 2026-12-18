

## Condition Mapping
- If `a` is true (meeting < 09:00) → select **Yunbo Hotel**
- If `b` is true (train arrival) → select **Hechuan Hotel**
- If `c` is true (≥3 nights) → select **Qinglan Hotel**
- Default (all false) → select **Songting Hotel**

## Exclusion Rules
- `Songting Hotel` is excluded when `a` is true (H03)
- `Yunbo Hotel` is excluded when `c` is true (H08)
- `Yunbo Hotel` is excluded when `d` is true (H13)
