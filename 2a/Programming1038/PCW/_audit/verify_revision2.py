import hashlib, sys

NEW = r"C:\Users\SLR\Desktop\slr\innb\2a\Programming1038\PCW\2.c"
OLD_HASH = "ED1E2F0A7FA387FC4DFF9F1465DC976511DF54CA39AEE8A3482CB3F2A5633D51"

# The read_command() block of the previously audited revision (lines 30-48), byte-exact.
OLD_BLOCK = """/* Read one command letter. Spaces, tabs and newlines are separators,
   so they are skipped. At the end of the input, print the error. */
int read_command(char *command)
{
    int ch = 0;

    ch = getchar();
    while (ch == ' ' || ch == '\\t' || ch == '\\n')
    {
        ch = getchar();
    }
    if (ch == EOF)
    {
        printf("Input error.\\n");
        return 0;
    }
    *command = (char)ch;
    return 1;
}""".split("\n")

new_text = open(NEW, "r", encoding="utf-8", newline="").read()
assert new_text.endswith("\n"), "unexpected: no trailing newline"
lines = new_text[:-1].split("\n")
print("new file lines:", len(lines))

# new read_command occupies lines 30..45 (1-based) -> indices 29..44
assert lines[29].startswith("/* Read one command."), lines[29]
assert lines[33] == "int read_command(char *command)", lines[33]
assert lines[44] == "}", lines[44]
assert lines[45] == "", repr(lines[45])
assert lines[46].startswith("/* Charge in cents"), lines[46]

old_lines = lines[:29] + OLD_BLOCK + lines[45:]
old_text = "\n".join(old_lines) + "\n"
h = hashlib.sha256(old_text.encode("utf-8")).hexdigest()
print("reconstructed old lines:", len(old_lines), "bytes:", len(old_text.encode()))
print("reconstructed hash:", h.upper())
print("matches audited hash ED1E2F0A...:", h.upper() == OLD_HASH)

# report the tail beyond read_command explicitly
print("tail starts at new line 46:", lines[45][:40])
print("tail ends:", lines[-1][:40])
