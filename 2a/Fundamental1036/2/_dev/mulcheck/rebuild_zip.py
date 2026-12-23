"""Rebuild the submission zip from Coursework Assignment/ (same layout as before)."""
import os
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "Coursework Assignment")
DST = os.path.join(ROOT, "yourstudentid_yourname.zip")
BACKUP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "old_submission.zip")

if os.path.exists(DST) and not os.path.exists(BACKUP):
    shutil.copyfile(DST, BACKUP)

names = sorted(os.listdir(SRC))
with zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as z:
    for name in names:
        z.write(os.path.join(SRC, name), "Coursework Assignment/" + name)

with zipfile.ZipFile(DST) as z:
    for info in z.infolist():
        print("%-40s %d" % (info.filename, info.file_size))
print("written", DST)


