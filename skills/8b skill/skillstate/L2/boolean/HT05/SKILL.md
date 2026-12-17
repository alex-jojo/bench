

{
  "skill": "The reusable skill selects the hotel based on the first true condition among a, b, c, d, e, f. The conditions and labels are: \n- **Condition 1 (a OR b)** → **Qinglan Hotel** (if a or b is true). \n- **Condition 2 (e AND NOT d)** → **Hechuan Hotel** (if e is true and d is false). \n- **Condition 3 (c AND f)** → **Songting Hotel** (if c and f are true). \n- **Default** → **Yunbo Hotel** (if all conditions are false). \n\nThis policy ensures all six facts (a, b, c, d, e, f) are used exactly once across the conditions. The labels are assigned uniquely to each condition and the default, aligning with observed patterns where specific combinations of facts correspond to the correct hotel selection."
}