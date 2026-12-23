load CustomALU.hdl,
output-file alu.out,
output-list x%D1.12.1 y%D1.12.1 z%D1.12.1 op%D1.12.1 out%D1.12.1 overflow%D1.12.1;
set x 32767, set y 1, set z 0, set op 3, eval, output;
set x -32768, set y -1, set z 0, set op 4, eval, output;
set x 32767, set y 32767, set z -32768, set op 13, eval, output;
set x 32767, set y 32767, set z 32767, set op 21, eval, output;
set x 32767, set y 32767, set z -32768, set op 22, eval, output;
set x 5, set y 10, set z -10, set op 20, eval, output;
set x -5, set y -10, set z 10, set op 20, eval, output;
set x 32767, set y -32768, set z 0, set op 12, eval, output;
set x 0, set y 0, set z 0, set op 31, eval, output;
set x -32768, set y 32767, set z 1, set op 8, eval, output;
