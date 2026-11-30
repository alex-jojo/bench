# P01 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g1] B[g3] C[g3] D[g3] E[g2] F[g2] G[g2] H[g1] I[g1]

## H01

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click I gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click F gives 111000010.
- 111000010 click C gives 100000010.

Terminal reward 1.

## H02

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click F gives 111000101.
- 111000101 click C gives 100000101.
- 100000101 click G gives 100000011.
- 100000011 click I gives 100000010.

Terminal reward 1.

## H03

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click B gives 001001101.
- 001001101 click F gives 001000101.
- 001000101 click G gives 001000011.
- 001000011 click I gives 001000010.
- 001000010 click C gives 010000010.
- 010000010 click B gives 100000010.

Terminal reward 1.

## H04

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click F gives 111000101.
- 111000101 click H gives 111000111.
- 111000111 click I gives 111000110.
- 111000110 click C gives 100000110.
- 100000110 click G gives 100000000.
- 100000000 click H gives 100000010.

Terminal reward 1.

## H05

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click F gives 111000101.
- 111000101 click C gives 100000101.
- 100000101 click A gives 000000101.
- 000000101 click G gives 000000011.
- 000000011 click H gives 000000001.
- 000000001 click I gives 000000000.
- 000000000 click H gives 000000010.
- 000000010 click A gives 100000010.

Terminal reward 1.

## H06

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click I gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click C gives 100001010.
- 100001010 click F gives 100000010.

Terminal reward 1.

## H07

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click I gives 111001100.
- 111001100 click E gives 111011100.
- 111011100 click C gives 100011100.
- 100011100 click G gives 100011010.
- 100011010 click E gives 100000010.

Terminal reward 1.

## H08

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click F gives 111000101.
- 111000101 click B gives 001000101.
- 001000101 click G gives 001000011.
- 001000011 click I gives 001000010.
- 001000010 click C gives 010000010.
- 010000010 click B gives 100000010.

Terminal reward 1.

## H09

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click F gives 111000101.
- 111000101 click B gives 001000101.
- 001000101 click C gives 010000101.
- 010000101 click I gives 010000100.
- 010000100 click G gives 010000010.
- 010000010 click B gives 100000010.

Terminal reward 1.

## H10

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click B gives 001001101.
- 001001101 click D gives 001101101.
- 001101101 click C gives 010101101.
- 010101101 click B gives 100101101.
- 100101101 click F gives 100100101.
- 100100101 click D gives 100000101.
- 100000101 click G gives 100000011.
- 100000011 click I gives 100000010.

Terminal reward 1.

## H11

Start 111001101. Goal 100000010. Budget 4.

- 111001101 click F gives 111000101.
- 111000101 click C gives 100000101.
- 100000101 click G gives 100000011.
- 100000011 click H gives 100000001.

Terminal reward 0.

## H12

Start 111001101. Goal 100000010. Budget 5.

- 111001101 click F gives 111000101.
- 111000101 click H gives 111000111.
- 111000111 click B gives 001000111.
- 001000111 click A gives 101000111.
- 101000111 click G gives 101000001.

Terminal reward 0.

## H13

Start 111001101. Goal 100000010. Budget 6.

- 111001101 click B gives 001001101.
- 001001101 click D gives 001101101.
- 001101101 click A gives 101101101.
- 101101101 click C gives 110101101.
- 110101101 click E gives 110111101.
- 110111101 click F gives 110110101.

Terminal reward 0.

## H14

Start 111001101. Goal 100000010. Budget 7.

- 111001101 click F gives 111000101.
- 111000101 click C gives 100000101.
- 100000101 click D gives 100100101.
- 100100101 click B gives 110100101.
- 110100101 click G gives 110100011.
- 110100011 click H gives 110100001.
- 110100001 click A gives 010100001.

Terminal reward 0.

## H15

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click I gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click A gives 011001010.
- 011001010 click C gives 000001010.
- 000001010 click A gives 100001010.
- 100001010 click H gives 100001000.
- 100001000 click E gives 100011000.
- 100011000 click G gives 100011100.

Terminal reward 0.

## H16

Start 111001101. Goal 100000010. Budget 4.

- 111001101 click I gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click H gives 111001000.
- 111001000 click A gives 011001000.

Terminal reward 0.

## H17

Start 111001101. Goal 100000010. Budget 5.

- 111001101 click B gives 001001101.
- 001001101 click F gives 001000101.
- 001000101 click G gives 001000011.
- 001000011 click A gives 101000011.
- 101000011 click I gives 101000010.

Terminal reward 0.

## H18

Start 111001101. Goal 100000010. Budget 6.

- 111001101 click I gives 111001100.
- 111001100 click H gives 111001110.
- 111001110 click E gives 111011110.
- 111011110 click I gives 111011111.
- 111011111 click D gives 111111111.
- 111111111 click A gives 011111111.

Terminal reward 0.

## H19

Start 111001101. Goal 100000010. Budget 7.

- 111001101 click F gives 111000101.
- 111000101 click E gives 111010101.
- 111010101 click B gives 001010101.
- 001010101 click B gives 011010101.
- 011010101 click B gives 101010101.
- 101010101 click H gives 101010111.
- 101010111 click C gives 110010111.

Terminal reward 0.

## H20

Start 111001101. Goal 100000010. Budget 8.

- 111001101 click I gives 111001100.
- 111001100 click E gives 111011100.
- 111011100 click H gives 111011110.
- 111011110 click C gives 100011110.
- 100011110 click G gives 100011000.
- 100011000 click H gives 100011010.
- 100011010 click B gives 110011010.
- 110011010 click A gives 010011010.

Terminal reward 0.
