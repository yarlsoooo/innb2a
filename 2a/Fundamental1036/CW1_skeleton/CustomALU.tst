load CustomALU.hdl,
output-file CustomALU.out,
compare-to CustomALU.cmp,
output-list x%D1.12.1 y%D1.12.1 z%D1.12.1 op%D1.12.1 out%D1.12.1 overflow%D1.12.1;
 
set x 0, set y 0, set z 0, set op 0, eval, output;
 
set x 1, set y 2, set z 3, set op 1, eval, output;
 
set x 1, set y 2, set z 3, set op 4, eval, output;
 
set x 1, set y 2, set z 3, set op 5, eval, output;
 
set x 1, set y 2, set z 3, set op 8, eval, output;
 
set x 1, set y 2, set z 3, set op 9, eval, output;
 
set x 1, set y 2, set z 3, set op 11, eval, output;
 
set x 1, set y 2, set z 3, set op 13, eval, output;
 
set x 2, set y 5, set z 3, set op 20, eval, output;
 
set x 1, set y 2, set z 3, set op 21, eval, output;
 
set x 1, set y 2, set z 3, set op 23, eval, output;
