# P01 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g1] B[g3] C[g3] D[g3] E[g2] F[g2] G[g2] H[g1] I[g1]

## H01

Start 111100001. Goal 101010011. Budget 5.

- 111100001 click H gives 111100011.
- 111100011 click A gives 011100011.
- 011100011 click E gives 011110011.
- 011110011 click D gives 011010011.
- 011010011 click B gives 101010011.

Terminal reward 1.

## H02

Start 001110011. Goal 011011101. Budget 7.

- 001110011 click H gives 001110001.
- 001110001 click A gives 101110001.
- 101110001 click B gives 111110001.
- 111110001 click D gives 111010001.
- 111010001 click F gives 111011001.
- 111011001 click A gives 011011001.
- 011011001 click G gives 011011101.

Terminal reward 1.

## H03

Start 011101000. Goal 100001001. Budget 4.

- 011101000 click D gives 011001000.
- 011001000 click A gives 111001000.
- 111001000 click C gives 100001000.
- 100001000 click E gives 100011000.

Terminal reward 0.

## H04

Start 000001100. Goal 110000110. Budget 5.

- 000001100 click G gives 000001010.
- 000001010 click I gives 000001011.
- 000001011 click H gives 000001001.
- 000001001 click D gives 000101001.
- 000101001 click C gives 001101001.

Terminal reward 0.

## H05

Start 010001101. Goal 111001010. Budget 4.

- 010001101 click F gives 010000101.
- 010000101 click H gives 010000111.
- 010000111 click A gives 110000111.
- 110000111 click F gives 110001111.

Terminal reward 0.

## H06

Start 101110100. Goal 101000011. Budget 7.

- 101110100 click D gives 101010100.
- 101010100 click H gives 101010110.
- 101010110 click G gives 101010000.
- 101010000 click A gives 001010000.
- 001010000 click B gives 011010000.
- 011010000 click H gives 011010010.
- 011010010 click I gives 011010011.

Terminal reward 0.

## H07

Start 011000110. Goal 000000011. Budget 4.

- 011000110 click G gives 011000000.
- 011000000 click C gives 000000000.
- 000000000 click I gives 000000001.
- 000000001 click H gives 000000011.

Terminal reward 1.

## H08

Start 000101001. Goal 010000000. Budget 6.

- 000101001 click E gives 000111001.
- 000111001 click E gives 000100001.
- 000100001 click I gives 000100000.
- 000100000 click D gives 000000000.
- 000000000 click C gives 001000000.
- 001000000 click C gives 010000000.

Terminal reward 1.

## H09

Start 010110000. Goal 010000100. Budget 6.

- 010110000 click I gives 010110001.
- 010110001 click C gives 011110001.
- 011110001 click H gives 011110011.
- 011110011 click D gives 011010011.
- 011010011 click B gives 101010011.
- 101010011 click C gives 110010011.

Terminal reward 0.

## H10

Start 110101000. Goal 010000010. Budget 5.

- 110101000 click I gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click B gives 000001001.
- 000001001 click H gives 000001011.
- 000001011 click F gives 000000011.

Terminal reward 0.

## H11

Start 011011101. Goal 001010011. Budget 6.

- 011011101 click D gives 011111101.
- 011111101 click C gives 000111101.
- 000111101 click C gives 001111101.
- 001111101 click D gives 001011101.
- 001011101 click F gives 001010101.
- 001010101 click G gives 001010011.

Terminal reward 1.

## H12

Start 010100000. Goal 000010001. Budget 5.

- 010100000 click E gives 010110000.
- 010110000 click D gives 010010000.
- 010010000 click C gives 011010000.
- 011010000 click C gives 000010000.
- 000010000 click I gives 000010001.

Terminal reward 1.

## H13

Start 000100001. Goal 001001111. Budget 7.

- 000100001 click E gives 000110001.
- 000110001 click I gives 000110000.
- 000110000 click B gives 010110000.
- 010110000 click I gives 010110001.
- 010110001 click A gives 110110001.
- 110110001 click H gives 110110011.
- 110110011 click D gives 110010011.

Terminal reward 0.

## H14

Start 000111110. Goal 010000101. Budget 8.

- 000111110 click I gives 000111111.
- 000111111 click H gives 000111101.
- 000111101 click G gives 000111011.
- 000111011 click E gives 000100011.
- 000100011 click D gives 000000011.
- 000000011 click C gives 001000011.
- 001000011 click I gives 001000010.
- 001000010 click H gives 001000000.

Terminal reward 0.

## H15

Start 110110101. Goal 011110001. Budget 8.

- 110110101 click A gives 010110101.
- 010110101 click E gives 010101101.
- 010101101 click H gives 010101111.
- 010101111 click B gives 100101111.
- 100101111 click F gives 100100111.
- 100100111 click H gives 100100101.
- 100100101 click F gives 100101101.
- 100101101 click A gives 000101101.

Terminal reward 0.

## H16

Start 110010001. Goal 001110010. Budget 6.

- 110010001 click D gives 110110001.
- 110110001 click E gives 110101001.
- 110101001 click F gives 110100001.
- 110100001 click A gives 010100001.
- 010100001 click C gives 011100001.
- 011100001 click A gives 111100001.

Terminal reward 0.

## H17

Start 000010101. Goal 101001010. Budget 8.

- 000010101 click C gives 001010101.
- 001010101 click A gives 101010101.
- 101010101 click B gives 111010101.
- 111010101 click A gives 011010101.
- 011010101 click G gives 011010011.
- 011010011 click B gives 101010011.
- 101010011 click I gives 101010010.
- 101010010 click E gives 101001010.

Terminal reward 1.

## H18

Start 001110101. Goal 101011000. Budget 7.

- 001110101 click G gives 001110011.
- 001110011 click H gives 001110001.
- 001110001 click E gives 001101001.
- 001101001 click E gives 001111001.
- 001111001 click I gives 001111000.
- 001111000 click D gives 001011000.
- 001011000 click A gives 101011000.

Terminal reward 1.

## H19

Start 100011010. Goal 110100101. Budget 8.

- 100011010 click B gives 110011010.
- 110011010 click A gives 010011010.
- 010011010 click E gives 010000010.
- 010000010 click D gives 010100010.
- 010100010 click H gives 010100000.
- 010100000 click A gives 110100000.
- 110100000 click I gives 110100001.
- 110100001 click G gives 110100101.

Terminal reward 1.

## H20

Start 101101000. Goal 111111011. Budget 4.

- 101101000 click E gives 101111000.
- 101111000 click H gives 101111010.
- 101111010 click I gives 101111011.
- 101111011 click B gives 111111011.

Terminal reward 1.
