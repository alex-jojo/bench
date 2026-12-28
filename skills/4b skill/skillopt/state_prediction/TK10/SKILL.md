

For valve V1, if comparison is HIGH (A > B), apply delta [1, 0, -1, 1]. If comparison is EQUAL (A = B), apply delta [0, 1, 0, 0]. If comparison is LOW (A < B), apply delta [0, -1, 0, 1].

For valve V2, if comparison is HIGH (B > C), apply delta [1, -1, 0, -1]. If comparison is EQUAL (B = C), apply delta [0, -1, 0, 1]. If comparison is LOW (B < C), apply delta [0, 0, 0, 1].

For valve V3, if comparison is HIGH (C > D), apply delta [0, 1, -1, 0]. If comparison is EQUAL (C = D), apply delta [1, 1, 0, -1]. If comparison is LOW (C < D), apply delta [0, 0, 0, -1].

Comparison_case is determined by comparing assigned tanks before valve opening: HIGH if left > right, EQUAL if match, LOW if left < right.
