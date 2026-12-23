import hashlib, os, zipfile, sys

def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest().upper()

root = 'Coursework Assignment'
zip_path = 'yourstudentid_yourname.zip'
stale = r'yourstudentid_yourname\Coursework Assignment'

root_files = sorted(f for f in os.listdir(root) if f.lower().endswith('.hdl'))
print('root hdl count:', len(root_files))
for f in root_files + ['readme.txt']:
    print(f'  {f:18} {sha(os.path.join(root,f))}')

print('\n--- zip vs root ---')
with zipfile.ZipFile(zip_path) as z:
    for info in z.infolist():
        name = os.path.basename(info.filename)
        h = hashlib.sha256(z.read(info)).hexdigest().upper()
        if name in root_files or name == 'readme.txt':
            same = h == sha(os.path.join(root,name))
            print(f'  {name:18} {"same" if same else "DIFF"}')
        else:
            print(f'  {name:18} NOT IN ROOT')

print('\n--- stale folder vs root ---')
for f in sorted(os.listdir(stale)):
    if not f.lower().endswith('.hdl'):
        continue
    inroot = os.path.join(root,f)
    if os.path.exists(inroot):
        same = sha(os.path.join(stale,f)) == sha(inroot)
        print(f'  {f:18} {"same" if same else "DIFF (old version)"}')
    else:
        print(f'  {f:18} ONLY IN STALE (obsolete)')
