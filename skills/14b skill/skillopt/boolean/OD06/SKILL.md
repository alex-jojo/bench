

Ordered decisions:
1. If (a AND b) is true → label 'Double points'
2. Else if (d AND e) is true → label 'CNY 20 off'
3. Else if (c AND f) is true → label 'Free shipping'
4. Default → 'No promotion'

Dependencies:
- Condition 1 requires inputs a and b to produce label 'Double points'.
- Condition 2 requires inputs d and e to produce label 'CNY 20 off'.
- Condition 3 requires inputs c and f to produce label 'Free shipping'.

Selection constraints:
- Each of the six facts (a-f) is used exactly once across the three conditions.
- Conditions are evaluated in order: (a AND b) > (d AND e) > (c AND f).
