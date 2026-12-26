

## Priority Classification Rules

### Ordered Decision Conditions
1. If **(a AND NOT b)** (service failure AND business unaffected) is true → label **P0**
2. Else if **(d AND c)** (deadline exists AND no workaround) is true → label **P1**
3. Else if **(e OR f)** (sender is executive OR explicitly requests urgent action) is true → label **P2**
4. Default to **P3** if none of the above conditions are met.
