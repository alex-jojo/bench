

```markdown
# Hotel Selection Skill

## Decision Procedure
Evaluate conditions in order: **a**, **b**, **c**, then default. The first true condition determines the hotel. 

### Condition a (Meeting before 09:00 on day after check-in)
- **True**: Select **Songting Hotel**  
- **False**: Proceed to condition b

### Condition b (Train arrival, not flight/coach)
- **True**: Select **Yunbo Hotel**  
- **False**: Proceed to condition c

### Condition c (3+ consecutive nights)
- **True**: Select **Hechuan Hotel**  
- **False**: Use default

### Default (All conditions false)
- Select **Qinglan Hotel**

## Notes
- **Condition a** overrides others if true, as per majority of sources.  
- **Condition b** maps to **Yunbo Hotel** when true, despite conflicting examples.  
- **Condition c** maps to **Hechuan Hotel** when true, aligning with H14.  
- **Default** is **Qinglan Hotel** when all conditions fail, as per H05 and H08.  
- Conflicts in sources (e.g., H07, H13) are resolved by prioritizing the first true condition in order.  
- **Condition d** (arrival time) and **e** (first visit) are not directly mapped to hotels in this rule but may influence the default if all three conditions are false.  
```