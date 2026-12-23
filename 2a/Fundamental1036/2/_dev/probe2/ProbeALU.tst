load ProbeALU.hdl,
output-file probealu.out,
output-list a%D1.12.1 b%D1.12.1 diff%D1.12.1 less%D1.12.1 eq%D1.12.1 eq2%D1.12.1 sum%D1.12.1 sumMsb%D1.12.1 sMsb%D1.12.1 isZero%D1.12.1 one%D1.12.1 inc1%D1.12.1;
set a 5, set b 3, eval, output;
set a -5, set b 3, eval, output;
set a 3, set b 5, eval, output;
set a -32768, set b 32767, eval, output;
set a 32767, set b -32768, eval, output;
set a 0, set b 0, eval, output;
set a -1, set b 0, eval, output;
