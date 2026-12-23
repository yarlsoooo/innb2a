# Lecture coverage audit — COMP1038 (project `PCW`)

**Auditor:** lecture-auditor (shared task `task-2`)
**Scope:** every file under `C:\Users\SLR\Desktop\slr\innb\2a\Programming1038\Lecture` — 16 PDFs + 14 `.c` files (3 sample-code files in `sample_codes_w2`, 11 pointer demos in `Lecture 04 Pointers (demo programs)-20261027`).
**Question answered:** can every C feature used in `PCW/2.c` be shown to be taught somewhere in that folder, and with what citation?

> **REVISION NOTE.** There are two audited revisions of `PCW/2.c`:
> - **Revision 1** — 323 lines / 7 555 bytes, SHA-256 `ED1E2F0A…633D51`, audited in **§5** below.
> - **Revision 2 (CURRENT FINAL)** — 320 lines / 7 568 bytes, SHA-256 `26CCE624…AFCFB`, audited in **§6**. It replaces the `getchar()`/`EOF` command reader with `scanf("%s", …)`, which closes the only residual gap found in Revision 1.
>
> **§6 supersedes §5 for the final verdict. §5 is retained for traceability** (and because the §5.2 analysis of `getchar`, `%c` and `%02d` is still the reference for why Revision 2's design was chosen).

---

## 0. Method, artifacts and limitations

| Step | Detail |
|---|---|
| PDF text extraction | `pdftotext -layout` (MiKTeX `D:\新建文件夹\miktex\bin\x64\pdftotext.exe`); 16/16 PDFs extracted OK. Output: `PCW/_audit/lecture_text/<flat-name>.txt` (one file per PDF, form-feed-separated pages). |
| Page index | `PCW/_audit/page_index.txt` — every page heading of every PDF, so citations below are page-verified. |
| Construct scan | `PCW/_audit/scan.py` (regex scan with page numbers) → `scan_critical.txt`, `scan_second.txt`, `scan_brief.txt`, `scan_getchar.txt`; char/cast check `rx_check.py`. |
| Page dumps used for wording | `pages_batch1.txt`, `pages_w7.txt`, `pages_func_scope.txt`, `pages_misc.txt`, `pages_misc2.txt`, `pages_w7_cast.txt`, `pages_final_misc.txt`. |
| Sample/demo C | Read in full (all 14 files are small). |
| **Limitation 1** | Several lecture slides put their *code* in a picture, so `pdftotext` returns only the slide title/notes. Affected: W7 slides 19–26 (structures with functions), several Lec04 pointer slides, W6 slide 13 ("reading a string character-by-character"). Such cases are cited at *topic* level and flagged "code in slide image". |
| **Limitation 2** | `sample_codes_w2/*.c` are the lecturer's *commented-out* example programs (every block is inside `/* … */`). They are still explicit teaching evidence and are cited as `sample_codes_w2/<file>.c` ex. N. |
| Page numbers | PDF page number (footer `N / M` or `Slide:N`) is what is cited, e.g. "L02-3 p.17". |

---

## 1. Topic inventory (lecture file → slides/pages → C features taught)

### Week 1 — introduction / overview

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `Lec01-1_Introduction_COMP1038_2026-27.pdf` | 47 | What a program/language is (p.4, 17–24); C reserved keywords incl. `static`, `const`, `break`, `continue`, `typedef`, `struct` (p.32); edit→compile→run, `gcc` (p.33–35); first program `welcome.c` with `#include <stdio.h>`, `int main(void)`, `printf`, comments, `return 0` (p.36); escape sequences (p.37); live "break it" demo (p.38); compiler-error reading (p.39); unknown words like `static`/`const` in keyword list (p.32). |
| `Lec01-2_COverview_COMP1038_2026-27.pdf` | 30 | Types/variables (p.6–7); `const` (p.7, 12); control structures: sequence/selection/iteration (p.8, 17); input/output + validation (p.9); `sizeof`, `sizeof(int)` (p.13); arithmetic `+ - * / %`, integer division (p.14); comparisons/truth in C (p.15); precedence (p.16); functions, blocks, scope (p.18); worked examples with `printf`/`scanf` (p.20–21, e.g. `add.c`); `math.h` (p.22). |

### Week 2 — writing a C program, types, iteration

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `L02-1_CProgram.pdf` | 24 | `int main(void)` recommended, "not `void main`" (p.3); anatomy: `#include <stdio.h>`, `int main(void)`, braces, declaration, `return 0` (p.4); **`return 0;` / `return 1;` / `exit(1)`** (p.5); **many functions + prototypes** `void myPrint(void); int myReturn(void);` (p.6); header libraries (p.7); variables declare+initialise (p.8); `scanf("%d", &number)` (p.9); `printf` specifiers `%d %f %.2f %c %s` (p.10); **escape sequences `\n \t \a \\ \"`** (p.11); `%c` vs `%d` on `'A'` (p.12); **`//` and `/* */` comments** (p.13); compile/run `gcc` (p.14–15); examples (p.16–17); style (p.18); `=` vs `==` (p.19); `int` keeps no decimals (p.20); **array out-of-bounds is the programmer's job** (p.21); hygienic coding: validate input, check array bounds (p.22). |
| `L02-2_Types.pdf` | 41 | Declaring/initialising variables (p.4, 10); naming (p.5); keywords incl. `const`, `continue`, `sizeof`, `static`, `typedef` (p.6); one idea per line (p.7); memory/address (p.8–9); **data types & sizes** (p.12); overflow & `limits.h` (p.13–14); printf escapes (p.16); **conversion specifiers `%c %d %i %u %f %e %s %p %x %%`** (p.17); **precision & width**, `%.2f`, `%11.4f` (p.18); **`if / else if / else`** syntax (p.21); **relational operators `== != > < >= <=`**, 0 false / non-zero true (p.22); typhoon if-chain (p.23); **`else if` chain** (p.24); `?:` (p.25–26); **`switch / case / break`** (p.27–28); **arithmetic operators incl. `/` divide and `%` remainder** (p.30); **assignment operators `+= -= *= /= %=`** (p.31); **`++` `--` pre/post** (p.32–33); precedence (p.35–37); side effects (p.38); `math.h` (p.39); `7 / 2 + 7 % 2` quiz (p.40). |
| `L02-3_Iteration.pdf` | 30 | Three control structures (p.4); why loops (p.5); **`for` syntax** (p.6) + `for_sum.c` (p.7) + patterns (p.8) + omitting expressions (p.9); **`while` / `do-while`** (p.10) + `while_sum.c` (p.11) + sentinel do-while (p.12); counted vs sentinel loops (p.13); stray-semicolon bug (p.14); menu `do-while` (p.15); **`scanf` returns a count** — `count = scanf("%d %d", …)`, "count = 2: good input / count < 2: bad input / **Check before using the values**" (p.17); `scanf("%d/%d/%d", …)` (p.18); **input buffer / leftover newline** (p.19); **`break` vs `continue`** (p.21–22); break with sentinel average (p.23); **"Avoid `while (1)`" — `while (1)` marked *poor style*, prefer `while (quit == 0)`** (p.24); **named constants: `const` vs `#define`** (p.25); `#define` textual-substitution pitfall (p.26). |
| `sample_codes_w2/L02-1_selection.c` | 304 lines (commented-out examples) | ex2 `scanf("%d", &number)`, `printf %d`; **ex3 explicit prototypes `void myPrint(void); int myReturn(void);` + `void`/`int` functions**; ex4 `while`, `if/else`; ex5 `%c`/`%d` on `'A'`; **ex6 `exit(0)`/`exit(1)`, `#include <stdlib.h>`, `int main(int argc, char *argv[])`, `if/else`**; ex7 `%`; ex8 prototypes `void doSomething();` + `switch/case/break`; ex9 `=` vs `==`; ex10 `%.2f`; ex13 arrays + `for`. |
| `sample_codes_w2/L02-2_datatype.c` | 557 lines (commented-out) | ex2 `%p`, `scanf`; ex4 `unsigned char` + cast `(int)a`; ex5 `do-while`, `else if`; ex6 `%c`, `%10c`, `%d`, `%f`, `%.2f`, `%%`; ex8/ex9 `exit(0/1)` + nested `if/else if`; ex10 `if-else`, `?:`, `switch`; ex11 `else if` chain; ex12 precedence; **ex13 `&&` short-circuit with `++b`**; ex14 `pow` (function call as `printf` argument), `if/else`. |
| `sample_codes_w2/L02-3_iteration.c` | 566 lines (commented-out) | ex4 `myScanf = scanf("%d %d", …)` (return value stored); ex5 `count = scanf("%d/%d/%d", …)`; ex6 `while`; ex7 `do-while`; **ex11 `break`**, `count++`; **ex12 `while(1)` + `break`** (note says "very poor programming practice … never do this"); ex13 `while (quit == 0)` + `break`; ex14 `break` in `for`; **ex15 `continue`**; **ex16 `const int NUM_MONTHS = 12;`** (assignment to it = compile error); ex17 `#define NUM_MONTHS 12`; ex18 `#define SIZE 10 + 10` pitfall. |

### Week 3 — arrays, operators, algorithms

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `Lec03-1_arrays.pdf` | 29 | Memory layout (p.3–4); **declaring arrays** `data_type name[size]` (p.5) **incl. `#define SIZE 10` then `int arr[SIZE];`**; initialisation `int arr[4] = {10,20,30,40}` (p.6); assigning values (p.7); `char`/`int` (p.8); **`char` type — char is an ASCII integer 0–127, `ch = 'A'; printf("%c… %d", ch); ch++;`** (p.9); **out-of-bounds** (p.10–11); 2-D arrays (p.13–17); **char array → string, `'\0'`** (p.19–20); writing strings (p.21); `printf` stops at `'\0'` (p.22); `scanf` reads a string (p.23–24); `fgets` (p.25); **`getchar()` — full program `char c; … c = getchar(); putchar(c);`** (p.26); **`getchar` vs `scanf` (getchar reads one character)** (p.27); average example (p.28). |
| `Lec03-2_operators.pdf` | 32 | Precedence (p.3); associativity (p.4); assignment/arithmetic (p.5); **`++`/`--`** (p.6–7); **relational operators `> >= < <= != ==`** (p.8); **`!` not operator — `if(!a)` ≡ `if(a == 0)`** (p.9); avoid implicit statements (p.10); **compound operators `+= -= *= /= %=`** (p.11); **`&&`** with short-circuit `(a>15) && (++b>15)` (p.12–13); **`||`** (p.14–15); one statement per line (p.16); style/indentation (p.17); comma operator (p.18); compound statements (p.19–20); limit complexity (p.21); meaningful names (p.23); **commenting** (p.24); encapsulation (p.26); refactoring (p.28); **function declaration** (p.29); **nested `if` — "do not use nested if statements when only if clause contains actions"** (p.30). |
| `Lec03-3_simple_algorithms.pdf` | 42 | Module-mark example (p.3–6); 2-D shapes (p.7); selection sort (p.9–21); bubble sort (p.22–24); linear search (p.26); binary search (p.27–35) **incl. `if (index == -1)` / `return -1;` sentinel** (p.35); **type casting `(data_type) expression`, `b = (int)(c+4.6)`** (p.37); **explicit vs implicit type conversion, `i = (int) f;`** (p.38); initialisation (p.39); array of pointers (p.41). |

### Week 4 — pointers

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `Lec04-1_Pointers.pdf` | 40 | Memory/addresses `&` (p.5–7); **pointer is a variable holding an address** (p.8); declaring `int *p` (p.9); initialising (p.10); picture (p.11); **runnable demo** (p.12); **the two operators `&` and `*`** (p.13–14); quick check (p.15–16); **dereferencing: read through a pointer** (p.17); **dereferencing: write through a pointer** (p.18); pointer can point elsewhere (p.19); four classic mistakes (p.20); Heartbleed story (p.21); spacing trap `int* a, b` (p.22); practice Q1–Q7 (p.23–37); recap (p.38). |
| `Lec04-2_Pointers.pdf` | 40 | Warm-up (p.2–3); **`const` pointers: pointer-to-const / const-pointer / both** (p.5–13); `const int *ptr`, `int *const ptr`, `const int *const ptr` (p.6–11); **arrays and pointers, `ptr + 1` = one element** (p.14–16); `arr[i]` ≡ `*(arr + i)` (p.17); array name vs pointer variable (p.20); **strings: char array ending `'\0'`** (p.21–24); **`int my_strlen(const char *s)`** — a hand-written function with a `char *` parameter (p.24); string library (p.25); practice Q8–Q12 (p.27–37); recap (p.38). |
| `Lec04-3_Pointers.pdf` | 37 | Arrays of pointers (p.5–11); pointer arithmetic step size (p.12–13); subtracting/comparing pointers (p.14–16); loop idiom (p.17); traps (p.18); week recap (p.19); practice Q13–Q19 (p.20–34). |
| `Lecture 04 …/demos_commented/demos_4-1/demo1.c` | 18 lines | `int *aPtr = &a;`, `%p`, `*aPtr` (read through pointer). |
| `…/demos_4-1/demo2.c` | 14 lines | **write through a pointer: `int *p = &x; *p = 9;`** |
| `…/demos_4-1/demo3.c` | 15 lines | `int *p = NULL;` dereference crash (deliberate). |
| `…/demos_4-1/q4.c` | 25 lines | `int *pc, c; pc = &c; *pc = 2;` |
| `…/demos_4-1/q7.c` | 18 lines | chained pointer assignment `*ptr1 = *ptr2 = *ptr3;` |
| `…/demos_4-2/demo4.c` | 11 lines | **`const int *ptr`** (pointer to const; write is a compile error). |
| `…/demos_4-2/demo5.c` | 16 lines | walking an array with `ptr++`. |
| `…/demos_4-2/demo6.c` | 18 lines | `char *p = "hello"` vs `char a[] = "hello"`; `a[0] = 'J'`. |
| `…/demos_4-3/demo7.c` | 12 lines | `const char *suit[4]`, `printf("%s starts with %c", …)`. |
| `…/demos_4-3/demo8.c` | 16 lines | swapping pointers. |
| `…/demos_4-3/demo9.c` | 20 lines | pointer step sizes. |

### Week 5 — functions, scope, recursion

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `Lec05-1_2_Functions_student_version.pdf` | 55 | You already use functions (p.7–8); **anatomy of a function: return type, name, parameters, body, return** (p.10); **"declare, define, call" — declaration = header + semicolon = function prototype**, `int addition(int x, int y);` (p.11–12); **definition** (p.13); **`return` — hand back a value; return 0 in main; every path must return; void functions** (p.14); parameters vs arguments (p.15); **void function worked example with declaration + call** (p.16); **int function worked example with prototype** (p.17); which call is wrong (p.18–21); four classic function mistakes (p.22); call stack (p.24–27); **pass by value** (p.33–37); **pass by address: `void swap(int *a, int *b)`, caller `swap(&a, &b)`, `*a = *b` inside** (p.38–42); value vs address (p.42–43); **minmax: two results via pointers** (p.44–46); **"Now you know why `scanf` needs `&`"** (p.47); mistakes (p.48); practice (p.49–52). |
| `Lec05-3_Scope_Recursion_student_version.pdf` | 33 | Header files (p.6–10); recursion (p.11–19); **scope: local and global variables in code**, global `int global = 10;` (p.20–21); **"Why globals are risky" — prefer parameters/return; `const int N = 3` is fine** (p.22); **storage classes / `extern` / `static`** (p.23); **`static` local variable: created once, keeps its value** — `static int i = 100;` (p.24); local vs global vs static side-by-side (p.25); **arrays as arguments: `void zero(int a[], int n)`, `a[i] = 0` edits caller's array, `sizeof` trap** (p.26); **`const` array parameter `void show(const int a[], int n)`** (p.27); recap (p.31). |

### Week 6 — characters/strings, dynamic memory

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `COMP1038.PGA.W6L1,2.Characters_and_Strings.pdf` | 38 | **`ctype.h` character-handling functions** (p.4); C has no string type — strings are `char` arrays (p.6); declaring strings (p.8); string literals (p.9); initialising char arrays (p.10); memory picture (p.11); **`%s` format specifier** (p.12); reading a string char-by-char (p.13, code in image); string array vs string pointer (p.14–15); string→number conversions (p.16–18); stdio string I/O: `scanf` (p.19–20), `sscanf` (p.21), `gets` (p.22), `fgets` (p.23), `printf` (p.24), `fprintf` (p.25), `sprintf` (p.26), `puts` (p.27); `string.h` (p.28), `strlen` (p.29), `strcpy` (p.30), `strcat` (p.31), `strcmp` (p.32), `strchr` (p.33), `strstr` (p.34). **p.20 is the key slide: `scanf` "Returns an integer value which indicates the number of input items successfully matched and assigned… if the end of the input stream is reached before any matches are made, scanf returns `EOF`."** Also p.21 and p.27 mention functions "returns EOF". |
| `COMP1038.PGA.W6L3.Dynamic_Memory_Allocation.pdf` | 17 | Process memory layout: text/data/bss/heap/stack (p.2–7); dynamic allocation in the heap (p.8); **`malloc()` — `int *p = malloc(sizeof(int));`** (p.10); uses (p.11); **`free()`** and its rules (p.12); reusable-buffer example (p.13); `realloc()` (p.14–15); stack vs heap (p.16). |

### Week 7 — structures

| File | Pages | C features taught (with key pages) |
|---|---|---|
| `COMP1038.PGA.W7L1,2,3.Structures.pdf` | 44 | Collections of related variables (p.3–4); **`struct <structure tag> { … };`** (p.5); **`struct Student { … };` example** (p.6); `struct Student oneStud, Stud[66], *SPtr;` (p.7); declaring `struct book b1, b2, b3;` (p.8); valid operations incl. member assignment (p.9); initialising structures (p.10–11); **member access dot operator `.`** (`S1.name`) and arrow `->` (p.12); **array of structure — "Format: structure variable name [size]", index from 0** (p.14); **structure assignment operator — whole-struct copy works, "No piecemeal copy is needed"** (p.15); **"Member-by-member copy" / "Copying all the elements at one go"** (p.16); nested structures (p.17); **structures with functions — pass whole structure / members by value, or pass address** (p.18); passing individual members (p.19); passing entire structure (p.20); structure pointer (p.21–22); **passing address of a structure variable / passing structure pointer** (p.24); **"Passing pointer of structure array / Called function"** (p.25–26, code body in slide image); applications (p.27); practice Q&A incl. `e.age`, `v[i].signature` corrections (p.29–34); **`typedef` — aliases, "Use typedef to create shorter type names"** (p.35); **`typedef struct { … } student;`** (p.37–38); unions (p.39–41); `sizeof` a structure (p.42); coded records (p.43). |

---

## 2. Verdict table for the candidate construct list

Legend: **ALLOWED** = explicitly taught, citation given · **ALLOWED (caveat)** = every ingredient taught but the exact combination is not printed · **NOT COVERED** = no evidence in the Lecture folder.

| # | Construct | Verdict | Citation (file → page/topic/code) |
|---|---|---|---|
| 1 | `#include <stdio.h>` | **ALLOWED** | L02-1 p.4 (anatomy: "`#include <stdio.h>` — load the library that provides printf and scanf"); L02-1 p.7; Lec01-1 p.36. |
| 2 | `#define` constants | **ALLOWED** | L02-3 p.25 (`const` vs `#define`, "no `;`"); L02-3 p.26 (`#define` substitution pitfall); Lec03-1 p.5 (`#define SIZE 10` + `int arr[SIZE];`); sample_codes_w2/L02-3_iteration.c ex17–18. |
| 3 | `int` / `char` types | **ALLOWED** | L02-2 p.12 (types and sizes), p.17; Lec03-1 p.8–9 (**char is an ASCII integer 0–127, `char ch; ch = 'A';`**); L02-1 p.4 (`int number = 0;`). |
| 4 | integer division `/` and `%` remainder | **ALLOWED** | L02-2 p.30 (`/` divide, `%` remainder, `B/A`, `B%A`); L02-2 p.40 (`7 / 2 + 7 % 2`); Lec01-1 p.28 ("int ÷ int = int"); L02-3 p.29 (`if (i % 3 == 0)` quiz). |
| 5 | `printf` with `%d` / `%c` / `%02d` | **PARTIAL — `%d`/`%c` ALLOWED, `%02d` NOT COVERED** | `%d`: L02-1 p.10; L02-2 p.17. `%c`: L02-1 p.10, p.12; L02-2 p.17; Lec03-1 p.9. **No zero-padding example anywhere**: the only width/precision teaching is for floats, `%.2f` (L02-1 p.10) and `%11.4f` (L02-2 p.18); regex scan for `%0`/`%02d` over all 16 extracted PDFs → **0 hits**. |
| 6 | `scanf` with `%d` and `" %c"` | **PARTIAL — `%d` ALLOWED, `" %c"` NOT COVERED** | `%d`: L02-1 p.9 (`scanf("%d", &number)`); L02-3 p.17–19. **`%c` on input is never shown**: the folder contains 17 `%c` occurrences on 16 lines and **none of them is in a `scanf` context** — all are `printf` calls or specifier tables; no example of a leading-space/whitespace-skipping format (`scanf(" %c", …)`) either — regex over all PDFs → 0 hits. |
| 7 | checking `scanf` return value against 1 | **ALLOWED (caveat)** | L02-3 p.17 — "scanf returns a count", `count = scanf(…)`, "count = 2: good input / count < 2: bad input / **Check before using the values**"; L02-3 p.18 (`count = scanf("%d/%d/%d", …)`); W6 p.20 — scanf "returns the number of input items successfully matched… returns `EOF`". The literal `if (scanf(...) != 1)` form is not printed, but it is the direct application of the taught rule (single conversion ⇒ expect count 1). |
| 8 | EOF handling / "Input error." path | **ALLOWED (caveat)** | W6 p.20 — end of input ⇒ `scanf` returns `EOF`; W6 p.21, p.27. "Input error." itself is a *string literal* (printf strings are ubiquitous: L02-1 p.10), not a language feature. |
| 9 | arrays of `int` | **ALLOWED** | Lec03-1 p.5–7 (declare/init/assign, index from 0); L02-1 p.21 (bounds are the programmer's job). |
| 10 | arrays of structs | **ALLOWED** | W7 p.14 (**"Array of structure — Format: structure variable name [size]"**); W7 p.7 (`struct Student … Stud[66]`); W7 p.8. |
| 11 | struct definition with tag | **ALLOWED** | W7 p.5 (**`struct <structure tag> { … };`**); W7 p.6–8 (`struct Student`, `struct book`). |
| 12 | `typedef struct` | **ALLOWED** | W7 p.35–38 ("typedef creates aliases… shorter type names"; **`typedef struct { … } student;`**). |
| 13 | struct member access with `.` | **ALLOWED** | W7 p.12 ("Dot operator (.) used with structure variables", `S1.name`); W7 p.9 (member assignment); W7 p.32–34 (`e.age`, `v[i].signature`). |
| 14 | passing an array of structs as a function parameter | **ALLOWED (caveat)** | W7 p.18 ("structures with functions… pass its address"), **W7 p.25 "Passing pointer of structure array / Called function"** (code itself is a slide *image*, not text-extractable); generic array-parameter syntax is text-verified in Lec05-3 p.26 (`void zero(int a[], int n)`) and p.27 (`void show(const int a[], int n)`) — the `T a[]` parameter form and decay-to-address rule are exactly what `struct Record records[]` uses. |
| 15 | functions with pointer parameters (`int *`) | **ALLOWED** | Lec05-1 p.39–40 (**`void swap(int *a, int *b)`, caller `swap(&a, &b)`, `*a = *b` inside**); Lec05-1 p.47 ("why scanf needs `&`"); Lec04-1 p.18 (write through a pointer); demo2.c. |
| 16 | functions returning `int` / `void` | **ALLOWED** | Lec05-1 p.14 (`return` hands back a value; `return 0` in main; "every path must return"; void), p.16 (**void function example**), p.17 (**int function example**); L02-1 p.6 ("void returns nothing / int returns a whole number"). |
| 17 | function prototypes | **ALLOWED** | Lec05-1 p.11–12 (**"DECLARE, DEFINE, CALL" — declaration = header + semicolon = prototype**, `int addition(int x, int y);`; "must be declared (or defined) before the line that calls it"); L02-1 p.6 (`void myPrint(void); int myReturn(void);`); sample_codes_w2/L02-1_selection.c ex3, ex8. |
| 18 | multiple functions in one program | **ALLOWED** | L02-1 p.3 ("a program is made of one or more functions"), p.6 (functions.c with 3 functions); Lec05-1 p.10–17. |
| 19 | local variables | **ALLOWED** | Lec05-3 p.21 ("Local: visible only inside its own function"); L02-1 p.8 (declare then initialise). |
| 20 | global variables | **ALLOWED (discouraged)** | Lec05-3 p.21 (`int global = 10; /* global: whole program */`), p.22 ("Why globals are risky — prefer passing parameters / returning results"). |
| 21 | `for` loop | **ALLOWED** | L02-3 p.6 (syntax), p.7–9 (examples/patterns); Lec03-1 p.28. |
| 22 | `while` loop | **ALLOWED** | L02-3 p.10 (syntax), p.11 (`while_sum.c`), p.24 (`while (quit == 0)` preferred style). |
| 23 | `while(1)` + `return` | **ALLOWED but AVOID** | L02-3 p.24 — `while (1)` shown and explicitly labelled **"poor style"**, with the preferred `while (quit == 0)`; sample_codes_w2/L02-3_iteration.c ex12 comments "never do this". `return` from inside a loop is ordinary `return` (Lec05-1 p.14), but the taught idiom is a flag variable, not `while(1)`. |
| 24 | `if` / `else if` / `else` | **ALLOWED** | L02-2 p.21 (syntax), p.23–24 (typhoon if-chain); L02-1 p.17. |
| 25 | nested `if` | **ALLOWED (style-cautioned)** | Lec03-2 p.30 — "**Nested If Statements** — do not use nested if statements when only if clause contains actions" (i.e. taught as a construct, with the dangling-`else` warning). |
| 26 | logical operators `&&` `\|\|` | **ALLOWED** | Lec03-2 p.12–13 (`&&` short-circuit), p.14–15 (`\|\|`); L02-2 p.35, p.38; sample_codes_w2/L02-2_datatype.c ex13. |
| 27 | `!` operator | **ALLOWED** | Lec03-2 p.9 — "**Not Operator** — `!` acts on a single operand; `if(!a)` is equivalent to `if(a == 0)`". |
| 28 | relational operators | **ALLOWED** | L02-2 p.22 (**table `== != > < >= <=`**, 0 false/non-zero true); Lec03-2 p.8. |
| 29 | `++` / `--` | **ALLOWED** | L02-2 p.32–33 (pre/post table); Lec03-2 p.6–7; L02-3 p.7–9 (`counter++` in loops); Lec03-1 p.9 (`ch++`). |
| 30 | compound assignment `+=` | **ALLOWED** | L02-2 p.31 (**table `+= -= *= /= %=`**); Lec03-2 p.11 (`a += 6;` etc.). |
| 31 | `break` | **ALLOWED** | L02-3 p.21–24 (`break` vs `continue`, break with sentinel, avoid-while(1) alternative); sample_codes_w2/L02-3_iteration.c ex11–14. |
| 32 | `continue` | **ALLOWED** | L02-3 p.21–22 ("break vs continue", "break or continue?"); sample_codes_w2/L02-3_iteration.c ex15. |
| 33 | `static` functions | **NOT COVERED** | `static` appears only as (a) a reserved keyword (L02-2 p.6, Lec01-1 p.32) and (b) a **static local variable** (Lec05-3 p.23 storage classes, p.24 `static int i = 100;`, p.25 local/global/static table) and (c) "global and static data" in the memory-layout slide (W6L3 p.3). No lecture, sample or demo declares a **`static` function**. |
| 34 | `const` qualifier | **ALLOWED** | L02-3 p.25 (`const int NUM_MONTHS = 12;` — assigning later is a compile error); Lec04-2 p.5–13 (const pointers, all four forms); Lec05-3 p.27 (`const int a[]` as a parameter); sample_codes_w2/L02-3_iteration.c ex16. |
| 35 | `sizeof` | **ALLOWED** | L02-2 p.12 (`printf("%zu", sizeof(int))`); Lec01-2 p.13 (`sizeof(int)` → 4); Lec05-3 p.26 (`sizeof(a)` trap in an array parameter); W7 p.42. |
| 36 | `malloc` / `free` | **ALLOWED** | W6L3 p.10 (`int *p = malloc(sizeof(int));`), p.12 (`free(p)`, rules), p.14–15 (`realloc`). |
| 37 | string handling with `char` arrays | **ALLOWED** | W6 p.6, p.8–14 (`char` array = string, `'\0'`, `%s`), p.19–24 (`scanf`/`printf`/`fgets`/`puts`), p.28–34 (`string.h`); Lec03-1 p.19–27; Lec04-2 p.21–25. |
| 38 | `EOF` macro | **ALLOWED** | W6 p.20 ("if the end of the input stream is reached before any matches are made, scanf returns `EOF`"), p.21, p.27 (other stdio functions "returns EOF"). Taught as the stdio end-of-input value; never paired with `getchar` (see row in §2b). |
| 39 | `exit()` / `return` from `main` | **ALLOWED** | L02-1 p.5 — `return 0;` = success, `return 1;` or `exit(1)` = error, "return leaves the current function, exit() quits the whole program"; L02-2 p.23 (typhoon `exit(0/1)`); sample_codes_w2/L02-1_selection.c ex6, L02-2_datatype.c ex8–9. |

**Tally of the 39-item list: 36 ALLOWED (6 of them qualified — rows 7, 8, 14, 20, 23, 25), 2 PARTIAL (one sub-feature each NOT COVERED: `%02d`, `scanf %c`), 1 NOT COVERED (`static` functions).**

### 2b. Additional constructs that actually occur in the final `2.c` (checked because they are used)

| Construct | Verdict | Citation |
|---|---|---|
| `getchar()` | **ALLOWED** | Lec03-1 p.26 (**full program `char c; c = getchar(); putchar(c);`**), p.27 (**"getchar reads a single character from the keyboard" / getchar vs scanf**). |
| store `getchar()` result in `int`, then `(char)` cast | **ALLOWED (caveat)** | Explicit cast is taught: Lec03-3 p.37 (`(data_type) expression`, `b = (int)(c+4.6)`), p.38 (`i = (int) f;` explicit vs implicit conversion); L02-2_datatype.c ex4 (`(int)a`). Implicit int→char conversion is also taught (Lec03-3 p.38). Caveat: the lecture's `getchar` example stores into a `char` (Lec03-1 p.26), so "getchar returns int" is not stated verbatim. |
| `if (ch == EOF)` on a `getchar` result | **ALLOWED (small residual gap)** | `EOF` macro: W6 p.20–21, p.27. `getchar`: Lec03-1 p.26–27. The *pairing* "getchar returns EOF at end of input" is **not printed anywhere in the extracted folder** (regex scan: no `getchar` line mentions EOF; no `while (… != EOF)` example). Fully-covered alternative exists: `scanf("%s", buf) != 1` (W6 p.12/p.20 + L02-3 p.17) then `buf[0]`. |
| comparing a `char` to a char literal (`ch == ' '`, `command == 'F'`) | **ALLOWED (caveat)** | Ingredients: char literals & ASCII (`ch = 'A'` Lec03-1 p.9; `printf("%d", 'A')` L02-1 p.12), relational `==` (L02-2 p.22; Lec03-2 p.8), `'\t' '\n'` escapes (L02-1 p.11). No literal `if (c == 'X')` example in the extracted text (only `while (*s != '\0')`, Lec04-2 p.24), so it is composition of taught parts. |
| `-1` sentinel return from a function | **ALLOWED** | Lec03-3 p.35 — binary search source: `if (index == -1) …` and the function body `return -1;` ("Not found"). |
| escape sequences `"\n"` / `'\t'` | **ALLOWED** | L02-1 p.11 (`\n`, `\t`, `\a`, `\\`, `\"`). |
| `//` and `/* */` comments | **ALLOWED** | L02-1 p.13 ("/* Block comment … */", "// Single-line comment", "good comments say why"); Lec03-2 p.24 (commenting). |
| `int main(void)` (not `int main()`) | **ALLOWED** | L02-1 p.3 ("write `int main(void)` (not `void main`, which is non-standard)"); L02-1 p.4; Lec05-1 p.12 ("No parameters? Write `void`. Empty `()` means *unspecified*"). |
| `#define` used as an array bound | **ALLOWED** | Lec03-1 p.5 (`#define SIZE 10` then `int arr[SIZE];`). |
| input-buffer / leftover-newline rationale (why a char reader must skip whitespace) | **ALLOWED** | L02-3 p.19 ("**The input buffer** — scanf takes from the buffer first; `" 3"` is left in the buffer"). |
| chained `\|\|` with three operands | **ALLOWED** | Lec03-2 p.14 (`\|\|`, left-associative, short-circuit); L02-2 p.35. |
| function call used as another function's argument (`print_charge(charge_of(x))`) | **ALLOWED** | Lec05-1 p.14 ("the caller's expression `max(3, 8)` **is replaced by the returned value 8**"); sample_codes_w2/L02-2_datatype.c ex14 (`printf("…", pow(x, 2), …)`, `lhs = pow(x,2) + pow(y,2);`). |
| whole-struct vs member-by-member copy | **ALLOWED, but note W7 p.15** | W7 p.16 ("Member-by-member copy", "Copying all the elements at one go"); W7 p.15 says a whole structure can be assigned with `=` and "**No piecemeal copy is needed**". |

---

## 3. AVOID / risky — constructs NOT evidenced (or evidenced only as bad practice) in the Lecture folder

| Construct | Why | Lecture-compliant replacement |
|---|---|---|
| **`static` functions** (`static int f(…)`) | **No evidence at all** — `static` is only taught for *local variables* (Lec05-3 p.24) / the keyword list / memory layout. `cw1.c` uses `static int calculate_charge` etc.; the final `2.c` correctly does **not**. | Plain (non-`static`) functions — fully covered by Lec05-1 p.11–17. |
| **`scanf(" %c", &c)` / any `%c` input** | **No evidence** — every `%c` in the folder is output (`printf`); no whitespace-skipping format in `scanf` is shown. | `getchar()` + explicit whitespace-skip loop (Lec03-1 p.26–27 + L02-3 p.19) — what final `2.c` does; or `scanf("%s", buf)` then `buf[0]` (W6 p.12/p.20). |
| **`"%02d"` zero-padded output** | **No evidence** — only float width/precision is taught (`%.2f` L02-1 p.10, `%11.4f` L02-2 p.18). 0 hits for a `0` flag anywhere in the 16 extracted PDFs. | Split into `cents/100` and `cents%100`, print `%d`, and print a literal `"0"` when `fen < 10` (what final `2.c` does) — `/`, `%`, `%d`, `if` are all covered. |
| `while (1)` + `break` as the main loop | Shown, but explicitly labelled **"poor style"** and a "never do this" demo (L02-3 p.24; sample ex12). | `while (done == 0)` with a flag set on quit — exactly the taught preferred form (L02-3 p.24). |
| global variables as state | Taught but discouraged — "Why globals are risky" (Lec05-3 p.22). | Local variables + parameters/returns (Lec05-1 p.15, p.44–46). |
| `goto` | Keyword list only (Lec01-1 p.32); no teaching. | Structured loops/`if`. |
| `switch/case` for the command loop | Not risky — it *is* covered (L02-2 p.27–28, sample ex8) — but `if/else if` is equally covered and simpler; `break` is required in `switch` and is covered too. | Either is acceptable. |
| `union`, `enum` | `union` is covered (W7 p.39–41), `enum` is not taught as a construct. | struct + `#define` constants. |
| `string.h` functions, `%s`/`fgets` | Covered (W6 p.19–34) but unnecessary for this spec. | plain `int`/`char` handling. |
| whole-struct assignment vs member-by-member | Both covered (W7 p.15–16); note the lecture explicitly says whole-struct `=` needs "no piecemeal copy" (p.15). | `records[i] = records[i+1];` is the shorter, *more* lecture-cited form; member-by-member is acceptable (p.16). |
| `(void *)` casts, `%p`, pointer arithmetic | Covered (Lec04-2 p.5–13, demo1.c, demo9.c) but not needed. | — |
| `exit()` | Covered (L02-1 p.5) — allowed, but `return` from `main` is the simpler covered route. | `return 1;` from `main`. |

---

## 4. Style notes — what the lecture style actually does (with citations)

1. **`int main(void)`**, never `void main` — L02-1 p.3 ("write `int main(void)` (not `void main`, which is non-standard)"); L02-1 p.4. `int main()` is *not* shown anywhere (regex: 0 hits).
2. **Return codes from `main`**: `return 0;` = success, `return 1;` or `exit(1)` = failure — L02-1 p.5; `exit()` quits the whole program, `return` leaves the current function (L02-1 p.5; sample ex6).
3. **Declare and *initialise*** every variable — "int number = 0; // good / int counter; // garbage" — L02-1 p.8; uninitialised values are unpredictable.
4. **Declarations at the start of a block** — L02-1 p.4, p.8, Lec05-1 p.16–17, Lec05-3 p.21–24 all declare at the top; C99 mid-block declarations do appear (`for (int i = 0; …)` in Lec05-3 p.26–27 and in the samples) but the dominant taught style is top-of-block. `2.c` is consistent with the top-of-block style.
5. **Functions defined (or declared) before they are called** — Lec05-1 p.11: "a function must be declared (or defined) BEFORE the line that calls it"; prototypes are the *alternative* (p.12). Defining helper functions above `main` needs no prototypes.
6. **`void` for no parameters** — Lec05-1 p.12: "No parameters? Write `void`. Empty `()` means 'unspecified', not 'none'."
7. **One statement per line, indented braces, blank lines between functions/sections** — Lec03-2 p.16–17; L02-2 p.7 ("one idea per line").
8. **Comments say *why*, not *what*** — L02-1 p.13; Lec03-2 p.24 (`/* … */` for blocks, `//` for one line).
9. **Named constants instead of magic numbers** — L02-3 p.25 (`const`/`#define`); `#define` is "replaced by text before compiling" and needs no `;` (p.25) — beware the no-brackets pitfall (p.26; sample ex18).
10. **Validate input; "check before using the values"** — L02-1 p.22 (hygienic coding: handle errors, check array bounds); L02-3 p.17 (check `scanf` count); L02-1 p.21 ("C does not check array bounds — that job is yours").
11. **Prefer parameters/returns over globals** — Lec05-3 p.22; `const` for values that never change (Lec05-3 p.27; L02-3 p.25).
12. **Loop whose exit is visible in the header** — L02-3 p.24 ("Readers should see why the loop ends in its header"); avoid `while(1)`.
13. **`%c` for a character, `%d` for its ASCII code** — L02-1 p.12.
14. **Check `printf`/`scanf` conversions match the variable type** — L02-1 p.10; W6 p.20 (each argument must be a pointer to the variable to store into).
15. **`sizeof` in a function on an array parameter is the pointer size** — Lec05-3 p.26 ("pass `n` separately").

---

## 5. Final `2.c` audit

**File audited:** `C:\Users\SLR\Desktop\slr\innb\2a\Programming1038\PCW\2.c`
**Size:** 323 lines, 7 555 bytes
**SHA-256:** `ED1E2F0A7FA387FC4DFF9F1465DC976511DF54CA39AEE8A3482CB3F2A5633D51` — **matches the Lead's announced hash** (verified with `Get-FileHash -Algorithm SHA256`).
**Verdict: PASS.** Every C construct in the file is either explicitly taught in the Lecture folder or is a direct composition of taught constructs, **except one narrow residual gap**: line 41's assumption that `getchar()` returns `EOF` at end of input (the `EOF` macro is taught, but the `getchar`↔`EOF` pairing is not printed in any lecture). No `static` function, no `%02d`, no `scanf(" %c")` — the three known non-covered constructs are all absent.

### 5.1 Construct-by-construct, line by line

| Lines | Construct | Verdict | Citation |
|---|---|---|---|
| 1 | `//` single-line comment | PASS | L02-1 p.13; Lec03-2 p.24 |
| 2 | `#include <stdio.h>` | PASS | L02-1 p.4, p.7 |
| 4–10 | `#define` numeric constants (`MAX_RECORDS 20`, `MIN_ID 1000`, `MAX_ID 9999`, `MIN_MINUTES 1`, `MAX_MINUTES 600`, `CENTS_PER_BLOCK 150`, `MAX_CENTS 1200`) | PASS | L02-3 p.25–26; Lec03-1 p.5 |
| 12 | `/* */` block comment | PASS | L02-1 p.13 |
| 13–17 | `struct Record { int id; int minutes; };` — **tagged** struct definition, `int` members | PASS | W7 p.5 (`struct <structure tag>`), p.6–8 |
| 20 | `int read_int(int *value)` — function returning `int` with an `int *` pointer parameter | PASS | Lec05-1 p.17 (int function), p.39–40 (`void swap(int *a, int *b)`), p.47 (`scanf` needs an address) |
| 22 | `if (scanf("%d", value) != 1)` — `scanf` with `%d` into a pointer; checking the returned count against 1 | PASS (caveat) | `%d`: L02-1 p.9. Count check: L02-3 p.17 ("count = 2: good input / count < 2: bad input / check before using the values"); W6 p.20 (returns count, or `EOF` on end of input). The literal `!= 1` form is not printed, but it is the direct application of the taught rule. |
| 24 | `printf("Input error.\n");` — string literal + `\n` | PASS | L02-1 p.10, p.11 |
| 25, 27 | `return 0;` / `return 1;` — early function-exit values | PASS | Lec05-1 p.14 (return hands back a value); L02-1 p.5 (0 success / non-zero error) |
| 32 | `int read_command(char *command)` — `char *` parameter | PASS | Lec05-1 p.39–40 (pointer params); Lec04-2 p.24 (`int my_strlen(const char *s)`); W6 p.20–34 (`char *` parameters in stdio/string prototypes) |
| 34 | `int ch = 0;` — local, declared and initialised | PASS | L02-1 p.8; Lec05-3 p.21 |
| 36 | `ch = getchar();` | PASS | Lec03-1 p.26 (**`c = getchar();` full program**), p.27 |
| 37 | `while (ch == ' ' \|\| ch == '\t' \|\| ch == '\n')` — `while`, `char` literals, `\t`/`\n` escapes, three-way `\|\|` chain, `==` | PASS (composition) | `while`: L02-3 p.10. `\|\|`: Lec03-2 p.14. `'\t' '\n'`: L02-1 p.11. char literal / ASCII: Lec03-1 p.9. `==`: L02-2 p.22. No literal `if (c=='X')` example exists in the extracted text — composition of taught parts; the *need* to skip whitespace is explicitly motivated by L02-3 p.19 (input buffer). |
| 39 | `ch = getchar();` (inside loop) | PASS | Lec03-1 p.26–27 |
| 41 | `if (ch == EOF)` | **PASS (residual gap)** | `EOF` macro taught at W6 p.20 ("end of the input stream … scanf returns EOF"), p.21, p.27. **`getchar()` returning `EOF` is not stated in the extracted folder** (no `getchar`+EOF line anywhere; the only `getchar` example stores into a `char`). Standard C knowledge; the Lead flagged this correctly. Not a blocking violation because every token in the line (`if`, `==`, `EOF` macro, `getchar` call) is individually taught, but it is the one place where the *combination* is not directly evidenced. |
| 43 | `printf("Input error.\n")` | PASS | L02-1 p.10–11 |
| 46 | `*command = (char)ch;` — write through a pointer + explicit cast | PASS | Write through `*`: Lec04-1 p.18, demo2.c, Lec05-1 p.40. Cast: Lec03-3 p.37–38 (`(data_type) expression`; explicit vs implicit conversion); `(int)a` in sample L02-2_datatype.c ex4. (Without the cast the implicit int→char conversion is also taught, Lec03-3 p.38.) |
| 51 | `int charge_of(int minutes)` — `int` function, `int` parameter | PASS | Lec05-1 p.17 |
| 53–54 | local `int` variables initialised to 0 | PASS | L02-1 p.8 |
| 56 | `blocks = (minutes + 29) / 30;` — integer arithmetic and **integer division** | PASS | L02-2 p.30 (`/` divide); L02-2 p.40 (`7 / 2`); Lec01-1 p.28 ("int ÷ int = int") |
| 57 | `charge = blocks * CENTS_PER_BLOCK;` — `*` with a `#define` constant | PASS | L02-2 p.30; L02-3 p.25 |
| 58–61 | `if (charge > MAX_CENTS) { charge = MAX_CENTS; }` | PASS | L02-2 p.21–22; L02-3 p.25 |
| 62 | `return charge;` | PASS | Lec05-1 p.14 |
| 67 | `void print_charge(int cents)` — `void` function | PASS | Lec05-1 p.14, p.16 |
| 69–70 | local `int yuan, fen` | PASS | L02-1 p.8; Lec05-3 p.21 |
| 72 | `yuan = cents / 100;` | PASS | L02-2 p.30 |
| 73 | `fen = cents % 100;` — `%` remainder | PASS | L02-2 p.30, p.40 |
| 74 | `printf("%d.", yuan);` — `%d` + literal text | PASS | L02-1 p.10; L02-2 p.17 |
| 75–78 | `if (fen < 10) { printf("0"); }` | PASS | L02-2 p.21–22; L02-1 p.10 |
| 79 | `printf("%d", fen);` | PASS | L02-1 p.10 |
| 83 | `void print_record_values(int id, int minutes)` | PASS | Lec05-1 p.14–17 |
| 85 | `printf("%d %d ", id, minutes);` — two `%d` conversions | PASS | L02-1 p.10; L02-2 p.17 |
| 86 | `print_charge(charge_of(minutes));` — call used as an argument | PASS | Lec05-1 p.14 (**return value replaces the call expression**); sample L02-2_datatype.c ex14 (`printf(…, pow(x,2), …)`) |
| 87 | `printf("\n");` | PASS | L02-1 p.11 |
| 91 | `int find_record(struct Record records[], int count, int id)` — **array of structs as a parameter**, plus `int` scalars | PASS (topic-level citation) | W7 p.14 (array of structure), p.18 (structures with functions), **p.25 "Passing pointer of structure array"** (code body in slide image); the generic `T a[]` parameter + decay rule is text-verified in Lec05-3 p.26–27 (`void zero(int a[], int n)`, `void show(const int a[], int n)`). |
| 93 | `int i = 0;` local | PASS | L02-1 p.8 |
| 95 | `for (i = 0; i < count; i++)` | PASS | L02-3 p.6 (syntax), p.7–9; `++`: L02-2 p.32 |
| 97 | `if (records[i].id == id)` — array indexing + **struct member access with `.`** + `==` | PASS | Array indexing: Lec03-1 p.5. Dot operator: **W7 p.12** (`S1.name`); W7 p.32–34 (`v[i].signature`). `==`: L02-2 p.22. |
| 99 | `return i;` | PASS | Lec05-1 p.14 |
| 102 | `return -1;` — **`-1` not-found sentinel** | PASS | Lec03-3 p.35 (`return -1;` + `if (index == -1)` in the binary-search source) |
| 106 | `void print_report(struct Record records[], int count)` | PASS | W7 p.25; Lec05-3 p.26–27; Lec05-1 p.16 (void function) |
| 108–109 | local `int i, total` initialised | PASS | L02-1 p.8 |
| 111 | `printf("ID Minutes Charge\n");` | PASS | L02-1 p.10–11 |
| 112–116 | `for`; member args `records[i].id`, `records[i].minutes`; `total = total + charge_of(…);` | PASS | L02-3 p.6; W7 p.12; L02-2 p.30; Lec05-1 p.14 |
| 117–119 | `printf("Total: CNY "); print_charge(total); printf("\n");` | PASS | L02-1 p.10–11; Lec05-1 p.16 |
| 122 | `int main(void)` | PASS | **L02-1 p.3** (recommended exactly this form), p.4 |
| 124 | `struct Record records[MAX_RECORDS];` — **array of structs sized by a `#define`**, local to `main` | PASS | W7 p.14 (array of structure), p.7 (`Stud[66]`); Lec03-1 p.5 (`#define SIZE 10` + `int arr[SIZE];`); Lec05-3 p.21 (locals) |
| 125–132 | `int` locals + `char command = ' ';` — declared/initialised at top of block | PASS | L02-1 p.8; Lec03-1 p.9 (char literal) |
| 135 | `if (!read_int(&n))` — `!` on a function call, address-of `&`, pointer parameter | PASS | `!`: **Lec03-2 p.9** (`if(!a)` ≡ `if(a==0)`). `&` + pointer param: Lec05-1 p.39 (`swap(&a, &b)`), p.47 |
| 137, 142, 150, 154, 159, 164, 169, 183, 190, 214, 218, 247, 251, 282 | early `return 1;` from `main` (and from the helper functions) | PASS | L02-1 p.5 (return 1 = something went wrong; `return` leaves the current function); Lec05-1 p.14 |
| 139 | `if (n < 0 \|\| n > MAX_RECORDS)` | PASS | `\|\|`: Lec03-2 p.14; `<`/`>`: L02-2 p.22 |
| 141 | `printf("Invalid count.\n");` | PASS | L02-1 p.10–11 |
| 146 | `for (i = 0; i < n; i++)` | PASS | L02-3 p.6–9 |
| 148, 152 | `if (!read_int(&id))`, `if (!read_int(&minutes))` | PASS | Lec03-2 p.9; Lec05-1 p.39, p.47 |
| 156, 161 | bounds checks with `\|\|` | PASS | L02-2 p.22; Lec03-2 p.14 |
| 158, 163, 168 | `printf("Invalid ID.\n")`, `"Invalid duration.\n"`, `"Duplicate ID.\n"` | PASS | L02-1 p.10–11 |
| 166 | `if (find_record(records, count, id) >= 0)` — **array of structs passed as an argument** | PASS | W7 p.25; Lec05-3 p.26 (array argument = address) |
| 171–173 | `records[count].id = id; records[count].minutes = minutes; count++;` — member assignment through an indexed struct array, post-increment | PASS | W7 p.12 (dot), p.14 (array of structure), p.9 (valid operations incl. member assignment); L02-2 p.32 (`++`) |
| 176 | `print_report(records, count);` — array argument | PASS | Lec05-3 p.26; W7 p.25 |
| 179 | `while (done == 0)` — flag-controlled loop | PASS (**and the taught preferred style**) | **L02-3 p.24** — "Avoid `while (1)` … prefer `while (quit == 0)`"; L02-3 p.10 |
| 181 | `if (!read_command(&command))` | PASS | Lec03-2 p.9; Lec05-1 p.39 |
| 186, 210, 243, 278, 307, 311 | `if (command == 'F')` / `else if (command == 'U')` / `'A'` / `'D'` / `'R'` / `'Q'` | PASS (composition) | char literal + ASCII: Lec03-1 p.9; `==`: L02-2 p.22; `if/else if/else`: L02-2 p.21, p.24. No literal char-comparison example in the extracted text, but every ingredient is explicitly taught and the lecture itself shows `while (*s != '\0')` (Lec04-2 p.24) comparing chars. |
| 188, 192–208 | `if (!read_int(&id))`; validation `if (id < MIN_ID \|\| id > MAX_ID)`; nested `if (index < 0) … else …` | PASS | Lec03-2 p.30 (nested `if` taught, with the dangling-`else` warning); L02-2 p.21–22 |
| 198, 206 | `find_record(…)`, `print_record_values(records[index].id, records[index].minutes)` — nested calls with member arguments | PASS | Lec05-1 p.14; W7 p.12 |
| 205, 218, 238, 254, 274, 297 | `printf("Found: ")`, `"Updated: "`, `"Added: "`, `"Deleted: %d\n"` | PASS | L02-1 p.10–11 |
| 210–242 | `'U'` branch: two `read_int`s; `else if (minutes < …)`; `records[index].minutes = minutes;` | PASS | L02-2 p.21–24; W7 p.9, p.12 |
| 243–277 | `'A'` branch: `else if (find_record(…) >= 0)` / `else if (count >= MAX_RECORDS)` / final `else` that appends and prints `records[count - 1]` | PASS | L02-2 p.21–24 (`else if` chain), p.22 (`>=`); W7 p.12, p.14; L02-2 p.30 (subtraction in an index expression) |
| 278–306 | `'D'` branch: `printf("Deleted: %d\n", id);`; shift loop `for (i = index; i + 1 < count; i++) { records[i].id = …; records[i].minutes = …; }`; `count--;` | PASS | `for`: L02-3 p.6. Member copy: **W7 p.16 ("Member-by-member copy")**. `--`: L02-2 p.32–33. See style note below: W7 p.15 says whole-struct `=` is the taught shortcut. |
| 307–315 | `'R'` → `print_report`; `'Q'` → `printf("Goodbye.\n"); done = 1;` | PASS | L02-1 p.10–11; L02-3 p.24 (flag set to stop the loop) |
| 316–319 | final `else { printf("Invalid command.\n"); }` | PASS | L02-2 p.21, p.24 (the final `else` of an if/else-if chain) |
| 322 | `return 0;` — success exit from `main` | PASS | L02-1 p.4–5 |

**Constructs from the candidate list that final `2.c` does *not* use** (so their coverage gaps are irrelevant here): `%02d`, `scanf` with `%c` / `" %c"`, `static` functions, `typedef struct`, `const`, `sizeof`, `malloc`/`free`, `break`, `continue`, compound assignment `+=`, `--` (used only once, covered), string/`char`-array handling (other than single `char`), `exit()`, `while(1)`.

### 5.2 Verdicts on the Lead's five specific questions

1. **Command reading via `getchar()` + whitespace-skip loop + `ch == EOF` + `(char)ch`** — **CONFIRMED as the right choice; `scanf(" %c")` would NOT have been justified.**
   - `getchar()`: explicitly taught with a full program — **Lec03-1 p.26**, and conceptually p.27 ("getchar reads a single character").
   - *Why* whitespace must be skipped: **L02-3 p.19** teaches the input buffer and the leftover `" 3"`/newline problem.
   - The skip loop is a composition of taught parts: `while` (L02-3 p.10), `||` (Lec03-2 p.14), char literal/ASCII (Lec03-1 p.9), `'\t'`/`'\n'` escapes (L02-1 p.11), `==` (L02-2 p.22).
   - Cast: explicit conversion `(data_type) expression` — **Lec03-3 p.37–38**; `(int)a` also in sample `L02-2_datatype.c` ex4. (Even without the cast, the implicit int→char conversion is taught on p.38.)
   - **Residual gap:** the folder teaches the `EOF` macro only as *"scanf returns EOF at end of input"* (**W6 p.20**), never `getchar() == EOF`. So line 41 is standard-C composition, not a printed example. If the Lead wants zero residual risk, the only fully-printed alternative is `char buf[…]; if (scanf("%s", buf) != 1) {…}` + `buf[0]` (W6 p.12/p.20, L02-3 p.17) — but that changes tokenising behaviour, so **keeping `getchar` is the better engineering choice**; the gap is not a blocker.
   - `scanf(" %c", …)`: **no evidence in the folder at all** — no `%c` conversion is ever shown on the *input* side (all 17 `%c` hits are `printf`), and no whitespace-in-format `scanf` example exists. The Lead's choice was correct; `scanf(" %c")` would have been a real (if minor) violation.
2. **Money printing without `"%02d"`** — **CONFIRMED: `%02d` is NOT evidenced, so the split-and-print rewrite is the correct choice.** The only width/precision teaching is float-only: `%.2f` (L02-1 p.10) and `%.4f/%11.4f` (L02-2 p.18); a regex scan of all 16 extracted PDFs for a `0`-flag (`%0…`) returns **0 hits**. The rewrite uses only `/` and `%` on `int` (L02-2 p.30, p.40; Lec01-1 p.28), `%d` (L02-2 p.17), `if` (L02-2 p.21) and literal `"0"` — all covered. This is *more* compliant than `%02d`.
3. **`struct Record` array local to `main`; helpers take `struct Record records[], int count, int id`** — **COVERED.** "Array of structure: structure variable name [size]" is W7 **p.14** (and `Stud[66]` on p.7); "Structures with functions" is *p.18*; "**Passing pointer of structure array / Called function**" is **W7 p.25–26**. The exact `struct X a[]` signature on those two slides is inside a picture (not text-extractable), but the parameter syntax and the array-decays-to-address rule are printed in full for `int` in **Lec05-3 p.26** (`void zero(int a[], int n)` — "an array argument is an address… `a[i]` is the caller's own array") and **p.27** (`void show(const int a[], int n)`). Adding `int count` separately is exactly the taught pattern ("pass `n` separately" — Lec05-3 p.26 `sizeof` trap).
4. **Member-by-member copy on delete** — **COVERED, but note the lecture's preference.** W7 **p.16** explicitly shows "**Member-by-member copy**" / "Copying all the elements at one go", so lines 300–301 are lecture-evidenced. However W7 **p.15** says a whole structure can be assigned with `=` and "**No piecemeal copy is needed**". So `records[i] = records[i + 1];` (one line) is the *more* directly-taught form and also covered; the current member-by-member form is compliant but slightly against the slide's "no piecemeal copy" advice. **Not a violation — a style-only observation.** Keeping it is safe (both forms are covered); switching would shorten the loop.
5. **All remaining constructs** — **all CONFIRMED** with citations: `#define` numeric constants (L02-3 p.25; Lec03-1 p.5) · `int main(void)` (L02-1 p.3–4) · early `return 1` (L02-1 p.5; Lec05-1 p.14) · `while (done == 0)` (L02-3 p.24 — the *preferred* form) · `if`/`else if` chain (L02-2 p.21, p.24) · `for` (L02-3 p.6–9) · `!` (Lec03-2 p.9) · `&&`/`||` (Lec03-2 p.12–15) · relational/arithmetic operators (L02-2 p.22, p.30; Lec03-2 p.8) · `count++` (L02-2 p.32–33) · `(minutes + 29) / 30` (L02-2 p.30, p.40; Lec01-1 p.28) · `getchar` return stored in `int` (Lec03-1 p.26–27 + Lec03-3 p.37–38 for the cast; *caveat:* the lecture stores into `char`) · `printf("%d %d ", …)` (L02-1 p.10; L02-2 p.17) · `printf("\n")` (L02-1 p.11) · `char command = ' ';` (L02-1 p.8 + Lec03-1 p.9) · pointer parameters `int *value` / `char *command` (Lec05-1 p.39–40, p.47; Lec04-2 p.24) · `scanf("%d", value)` with a pointer (L02-1 p.9; Lec05-1 p.47; Lec04-1 p.18) · `scanf(...) != 1` (L02-3 p.17; W6 p.20) · `EOF` macro (W6 p.20–21, p.27) · `//` and `/* */` comments (L02-1 p.13) · `-1` sentinel from `find_record` (Lec03-3 p.35).

### 5.3 Required fixes

**None.** There is no line in the final `2.c` that uses a construct absent from the Lecture folder in a way that violates the user's rule. The single residual gap (line 41, `getchar() == EOF`) is a composition of two individually-taught elements (EOF macro: W6 p.20; getchar: Lec03-1 p.26) and cannot be removed without changing tokenising behaviour; it is reported for transparency, not as a blocker.

Optional (style only, not coverage): replace the two-line member copy at lines 300–301 with the whole-struct assignment `records[i] = records[i + 1];`, which is covered by W7 p.15 and is what the slide recommends ("No piecemeal copy is needed"). Behaviour is identical.

---

## 6. Revision 2 audit (CURRENT FINAL `2.c`) — supersedes §5

**File audited:** `C:\Users\SLR\Desktop\slr\innb\2a\Programming1038\PCW\2.c`
**Size:** 320 lines, 7 568 bytes (LF line endings), **SHA-256 `26CCE624B607B3A961CE51CD074E76705D334DBC6B7109F41BB7CA62A69AFCFB`** — recomputed with `Get-FileHash -Algorithm SHA256`, **matches the Lead's announced hash exactly**.
**Verdict: PASS with ZERO residual gaps.** The single residual gap of Revision 1 (§5, old line 41 `getchar() == EOF`) is **eliminated**; no new coverage gap is introduced. The one new *risk* (unbounded `%s`) is owned by the lecture itself and is analysed in §6.4.

### 6.1 Proof that only `read_command()` changed

The claim "everything else is byte-identical" was verified mechanically, not by eye (`PCW/_audit/verify_revision2.py`):

1. Read the new file as raw bytes (LF, trailing newline).
2. Replace the new `read_command()` block (new lines 30–45) with the exact Revision-1 block (old lines 30–48, `getchar()` version).
3. Re-serialise and hash: reconstructed file = **323 lines / 7 555 bytes / SHA-256 `ED1E2F0A7FA387FC4DFF9F1465DC976511DF54CA39AEE8A3482CB3F2A5633D51`** — **exactly the Revision-1 hash**.
⇒ Every byte outside `read_command()` is identical to the revision audited in §5; all §5.1 line-verdicts carry over unchanged. The change is **−3 lines / +13 bytes**, consistent with a 19-line block becoming a 16-line block.

Additionally confirmed by grep on the new file: the tokens `getchar`, `EOF`, `%c` and the cast `(char)` occur **nowhere** in the file (the only matches for `word[` are lines 36 and 43). Line-number map for the shifted tail: everything after old line 48 is **−3**, e.g. `int main(void)` old 122 → **new 119**; `while (done == 0)` old 179 → **new 176**; delete-shift copy old 300–301 → **new 297–298**; final `return 0;` old 322 → **new 319**; closing `}` new 320.

### 6.2 Construct-by-construct verdict for the new `read_command()` (lines 30–45)

| New line | Construct | Verdict | Printed citation (Lecture folder) |
|---|---|---|---|
| 30–33 | `/* … */` comment describing the word/whitespace behaviour | **PASS** | L02-1 p.13 (`/* Block comment … */`, "good comments say why"); Lec03-2 p.24 |
| 34 | `int read_command(char *command)` — function returning `int`, parameter `char *` | **PASS** | Lec05-1 p.17 (int-returning function with prototype), p.39–40 (pointer parameters), p.12 ("always write a return type"); `char *` parameter printed in Lec04-2 p.24 (`int my_strlen(const char *s)`) and throughout W6 p.20–34 |
| 36 | `char word[100];` — local **`char` array** (a C string) | **PASS** | **W6 p.8** — "Declaring a string in C is as simple as declaring a one-dimensional array: `char string_name[size];`"; W6 p.10 (size must be ≥ n+1 for the `'\0'`); Lec03-1 p.19–21 (`char str[10]; str[0] = 'a';`); **Lec03-1 p.24 (`char name[20];` — exact same declaration shape)** |
| 38 | `if (scanf("%s", word) != 1)` — `%s` input into a char array + **checking the returned count** | **PASS** | **Lec03-1 p.24 — the exact pattern: `char name[20]; … scanf("%s", name);`**; W6 p.12 — "**`%s` reads a string into a character array given the array name or start address. It ends the string with `'\0'`**"; W6 p.19 (scanf string input until blank space/newline); W6 p.20 (scanf returns the number of items matched, or `EOF` at end of input); L02-3 p.17 ("count = 2: good input / count < 2: bad input / **check before using the values**") |
| 40 | `printf("Input error.\n");` | **PASS** | L02-1 p.10–11 (`%d`/printf, `\n` escape) |
| 41 | `return 0;` | **PASS** | Lec05-1 p.14 (`return` hands back a value); L02-1 p.5 (0 = success) |
| 43 | `*command = word[0];` — **array element by index**, assigned **through a pointer**; no cast is needed (`char` = `char`) | **PASS** | Index: **Lec03-1 p.5** ("access an array element e.g. `arr[0]`… index starts from zero"); **Lec03-1 p.21 — `char str[10]; str[0] = 'a';` (exact char-array element write)**; W6 p.14 (`"hello"[1]`). Pointer write: **Lec04-1 p.18 "Dereferencing: write through a pointer"**, demo2.c (`*p = 9;`), Lec05-1 p.40 (`*a = *b;`). `char` type/assignment: Lec03-1 p.9; L02-1 p.8 |
| 44 | `return 1;` | **PASS** | Lec05-1 p.14 |
| 38/43 | `%s` null-termination makes `word[0]` defined after a successful `scanf` | **PASS** | W6 p.12 ("ends the string with `'\0'`"); Lec03-1 p.23 ("appends a null character at the end of the string") |

**Every construct in the new reader has a printed citation. Zero NOT COVERED, zero caveats** — there is no analogue of §5's line-41 composition gap, because `getchar` and `EOF` no longer appear in the program, so they need no citation at all.

### 6.3 Whole-file verdict

- **Final overall verdict: PASS with zero residual gaps.** All constructs used anywhere in the file are printed in the Lecture folder; the previously-flagged gap is gone; no new uncovered construct was introduced.
- §5's tally (36 ALLOWED / 2 PARTIAL / 1 NOT COVERED) remains a correct statement about the *candidate construct list* across the folder, but **none** of the PARTIAL/NOT-COVERED items (`%02d`, `scanf %c`, `static` functions) is used by this file, and — importantly — this revision no longer even uses `getchar`/`EOF`, so even §5's qualified verdicts no longer apply to the shipped code.
- §5.3 "Required fixes: none" still holds. The optional style note (whole-struct assignment on delete, W7 p.15) is unchanged and remains optional.
- Note on process: the Lead overrode §5.2's "keep `getchar`" recommendation. That is the **correct call under the user's stated hard requirement**, because the tie-breaker is "is every element printed?" — and the `%s` route is the only one that is 100 % printed (it was labelled as such in §5.2 item 1). The tokenising delta only affects inputs the spec excludes from testing.

### 6.4 New risk introduced by reading a command as a word — assessment

`char word[100];` + bare `%s` is an **unbounded** input: a single whitespace-delimited token longer than 99 bytes would overflow the array (undefined behaviour). Is this acceptable?

1. **The lecture teaches exactly this pattern.** Lec03-1 p.24 is the lecturer's own demo: `char name[20]; scanf("%s", name);` — same unbounded `%s` into a fixed-size char array (the slide even runs it with "Dennis Ritchie" and shows the tokenised result "Dennis"). W6 p.20 likewise introduces `%s` with "character array to store the input string" and no field width. So this revision is *as-taught*, not a shortcut.
2. **A width-limited fix would itself be UNCOVERED.** `%99s` / any `scanf` field width appears **nowhere** in the folder — the only width-limited specifier in all 16 PDFs is a `printf` (`printf("%4s%21s\n", …)`, L02-3 p.28). Adding `99` would trade a documented, out-of-spec overflow for a real coverage violation. **Bare `%s` is therefore the only lecture-compliant choice.**
3. **The spec excludes the triggering inputs.** Commands are single letters; command tokens in spec-valid input are 1 byte, so `word` never comes near 100 bytes. Overflow requires a >99-byte token, i.e. input the spec does not define and the Lead's 42/42 tests do not exercise.
4. **Behaviour is preserved for valid input.** `%s` skips leading whitespace and stops at space/tab/newline (W6 p.19: "until blank space or newline"; Lec03-1 p.23: stops at space/tab/newline), which is precisely what the old `getchar()` skip loop implemented manually; and `%s` NUL-terminates (W6 p.12; Lec03-1 p.23), so `word[0]` is always valid after a successful conversion. The only behavioural delta versus Revision 1 is a glued token such as `F1234`: Revision 2 takes command `'F'` and discards `1234`, whereas Revision 1 would have left `1234` for the following `scanf("%d")`. This affects only out-of-spec inputs.
5. **Conclusion: ACCEPTABLE — no change recommended.** Residual UB exists only for out-of-spec >99-byte command tokens; the lecture's own example carries the same property, and the alternative would introduce an uncovered construct. (If belt-and-braces were ever wanted without new constructs, `if (word[1] != '\0') { … }` uses only covered indexing/`!=`/`'\0'` — but it would add rejection logic the spec does not ask for.)

---

*Report generated by lecture-auditor. All page citations were verified against `PCW/_audit/page_index.txt` and the page dumps in `PCW/_audit/pages_*.txt`. Revision 1 hash (`ED1E2F0A…`) was re-verified on 2026-11-21; Revision 2 hash (`26CCE624…`) was verified with `Get-FileHash` and the byte-identity of the unchanged portion proved by hash-reconstruction (`verify_revision2.py`).*
