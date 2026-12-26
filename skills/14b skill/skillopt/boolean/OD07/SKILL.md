

Ordered Decision Rules:
1. If (a AND c) is true → Label: Double points
2. Else if (b AND d) is true → Label: CNY 20 off
3. Else if (e OR f) is true → Label: Free shipping
4. Else → Label: No promotion

Fact Usage Constraints:
- (a AND c) uses facts a, c
- (b AND d) uses facts b, d
- (e OR f) uses facts e, f
- All six facts are used exactly once across conditions

Validation Examples:
- H02: d=true → CNY 20 off (requires b=true per rule 2)
- H03: e=true/f=true → Free shipping (rule 3)
- H16: a=true/c=true → Double points (rule 1)
- H07: all false → No promotion (rule 4)
