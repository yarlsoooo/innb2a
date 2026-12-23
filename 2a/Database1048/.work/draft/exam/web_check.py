"""Validate the Web-programming appendix code without Flask installed.

1. py_compile every Flask file (syntax check - the required minimum).
2. Execute every handler branch for real: a tiny in-process stub module provides
   `flask.Flask` / `flask.request`, so the *logic* of each route is exercised.
3. Build students.db with sqlite3 and run the Q1.4 route against it (including an
   SQL-injection attempt), so the parameterised query is really executed.
4. Parse each HTML document with html.parser and assert the required structure.
"""
import html.parser
import importlib.util
import os
import py_compile
import sqlite3
import sys
import types

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
OK = 0
BAD = []


def check(label, cond, detail=''):
    global OK
    if cond:
        OK += 1
        print('PASS  %s %s' % (label, detail))
    else:
        BAD.append(label)
        print('FAIL  %s %s' % (label, detail))


# ---------------------------------------------------------------- 1. py_compile
print('== 1. py_compile (syntax) ==')
FLASK_FILES = ['flask_2425_q1_4.py', 'flask_2324_q1_d.py', 'flask_2022_q1_d.py']
for f in FLASK_FILES:
    path = os.path.join(HERE, f)
    try:
        py_compile.compile(path, doraise=True)
        check('py_compile ' + f, True)
    except py_compile.PyCompileError as e:
        check('py_compile ' + f, False, str(e))

# ---------------------------------------------------------------- 2. stub Flask
flask_stub = types.ModuleType('flask')


class _Request:
    def __init__(self):
        self.form = {}


request = _Request()


class _Flask:
    def __init__(self, name):
        self.name = name
        self.routes = {}

    def route(self, rule, methods=None):
        def deco(fn):
            self.routes[rule] = fn
            return fn
        return deco


flask_stub.Flask = _Flask
flask_stub.request = request
sys.modules['flask'] = flask_stub


def load(path):
    spec = importlib.util.spec_from_file_location('mod_' + os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def call(mod, rule, form):
    request.form = dict(form)
    return mod.app.routes[rule]()


print()
print('== 2. handler logic (stub Flask, real branch execution) ==')

# ---- 2024-25 Q1.4
print('-- 2024-25 Q1.4 /enrolled')
db = os.path.join(HERE, 'students.db')
if os.path.exists(db):
    os.remove(db)
con = sqlite3.connect(db)
con.execute('CREATE TABLE Enrolment (ID INTEGER PRIMARY KEY, studentID TEXT, moduleCode TEXT)')
con.executemany('INSERT INTO Enrolment (studentID, moduleCode) VALUES (?, ?)',
                [('1001', 'DBI'), ('1001', 'PGA'), ('1002', 'DBI')])
con.commit()
con.close()

cwd = os.getcwd()
os.chdir(HERE)
try:
    m2425 = load(os.path.join(HERE, 'flask_2425_q1_4.py'))
    r = call(m2425, '/enrolled', {'sid': '1001', 'mcode': 'DBI'})
    check('enrolled -> "Student is enrolled."', r == 'Student is enrolled.', repr(r))
    r = call(m2425, '/enrolled', {'sid': '1001', 'mcode': 'MCS'})
    check('not enrolled -> "Student not enrolled."', r == 'Student not enrolled.', repr(r))
    r = call(m2425, '/enrolled', {'sid': '', 'mcode': 'DBI'})
    check('empty sid -> "Student ID and Module code must be provided."',
          r == 'Student ID and Module code must be provided.', repr(r))
    r = call(m2425, '/enrolled', {'sid': '', 'mcode': ''})
    check('both empty -> validation message',
          r == 'Student ID and Module code must be provided.', repr(r))
    r = call(m2425, '/enrolled', {"sid": "1001' OR '1'='1", "mcode": "x' OR '1'='1"})
    check('SQL-injection attempt returns "Student not enrolled."',
          r == 'Student not enrolled.', repr(r))
    src = open(os.path.join(HERE, 'flask_2425_q1_4.py'), encoding='utf-8').read()
    check('parameterised query uses ? placeholders', '? ' in src or '?' in src)
    check('no f-string / concatenation in the SQL', 'execute(f' not in src and '+ mcode' not in src)
finally:
    os.chdir(cwd)

# ---- 2023-24 Q1 d)
print('-- 2023-24 Q1 d) /process_form')
m2324 = load(os.path.join(HERE, 'flask_2324_q1_d.py'))
cases2324 = [
    ({'user_name': 'Ann', 'user_age': '20'}, 'Hello Ann'),
    ({'user_name': '', 'user_age': '20'}, 'Hello there!'),
    ({'user_name': 'Ann', 'user_age': '17'}, 'You must be over 18!'),
    ({'user_name': 'Ann', 'user_age': '18'}, 'Hello Ann'),
    ({'user_name': '', 'user_age': ''}, 'How old are you?'),
]
for form, expected in cases2324:
    r = call(m2324, '/process_form', form)
    check('process_form %r -> %r' % (form, expected), r == expected, repr(r))

# ---- 2022 Q1 d)
print('-- 2022 Q1 d) /add_new_team')
m2022 = load(os.path.join(HERE, 'flask_2022_q1_d.py'))
cases2022 = [
    ({'team_name': 'Nottingham'}, "Your team's name is: Nottingham"),
    ({'team_name': ''}, 'You must give a team name!'),
    ({'team_name': '   '}, 'You must give a team name!'),
]
for form, expected in cases2022:
    r = call(m2022, '/add_new_team', form)
    check('add_new_team %r -> %r' % (form, expected), r == expected, repr(r))

# ---------------------------------------------------------------- 3. HTML checks
print()
print('== 3. HTML document structure (html.parser) ==')

VOID = {'meta', 'img', 'br', 'hr', 'input', 'link', 'source'}


class Node:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.text_parts = []

    @property
    def text(self):
        return ' '.join(''.join(self.text_parts).split())


class Builder(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('#document', [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].children.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].text_parts.append(data)


def parse(path):
    b = Builder()
    b.feed(open(path, encoding='utf-8').read())
    return b.root


def walk(node):
    yield node
    for c in node.children:
        yield from walk(c)


def find(root, tag):
    return [n for n in walk(root) if n.tag == tag]


def find_text(root, tag):
    return [n.text for n in find(root, tag)]


# 2024-25 Q1.3
print('-- 2024-25 Q1.3 html_2425_q1_3.html')
root = parse(os.path.join(HERE, 'html_2425_q1_3.html'))
check('title == "Welcome to UNNC"', find_text(root, 'title') == ['Welcome to UNNC'],
      repr(find_text(root, 'title')))
imgs = find(root, 'img')
check('exactly one <img>', len(imgs) == 1)
img = imgs[0] if imgs else None
check('img src == "unnc-clock-tower.jpg"', img is not None and img.attrs.get('src') == 'unnc-clock-tower.jpg',
      repr(img.attrs if img else None))
check('img has non-empty alt', bool(img and img.attrs.get('alt')), repr(img.attrs.get('alt') if img else None))
anchors = find(root, 'a')
check('img is wrapped in <a href="https://www.nottingham.edu.cn">',
      len(anchors) == 1 and anchors[0].attrs.get('href') == 'https://www.nottingham.edu.cn'
      and img in anchors[0].children, repr([a.attrs for a in anchors]))
check('h1 absent (spec does not ask for a heading)', find(root, 'h1') == [])
check('head/body both present', len(find(root, 'head')) == 1 and len(find(root, 'body')) == 1)

# 2023-24 Q1 c)
print('-- 2023-24 Q1 c) html_2324_q1_c.html')
root = parse(os.path.join(HERE, 'html_2324_q1_c.html'))
check('title == "Computer Science Modules at UNNC"',
      find_text(root, 'title') == ['Computer Science Modules at UNNC'], repr(find_text(root, 'title')))
check('h1 text == "My CS Modules"', find_text(root, 'h1') == ['My CS Modules'], repr(find_text(root, 'h1')))
uls = find(root, 'ul')
check('one <ul>', len(uls) == 1)
top_lis = [c for c in uls[0].children if c.tag == 'li'] if uls else []
check('3 top-level <li> in the <ul>', len(top_lis) == 3, str(len(top_lis)))
if len(top_lis) == 3:
    for li, year, items in zip(top_lis, ['Qualifying Year', 'Part-I', 'Part-II'],
                               [['DBI', 'PGA'], ['HCI', 'GRP'], ['FYP']]):
        ol = [c for c in li.children if c.tag == 'ol']
        lis = [c for c in ol[0].children if c.tag == 'li'] if ol else []
        check('%s: nested <ol> with %s' % (year, items),
              li.text.startswith(year) and [x.text for x in lis] == items,
              repr((li.text[:30], [x.text for x in lis])))

# 2022 Q1 c)
print('-- 2022 Q1 c) html_2022_q1_c.html')
root = parse(os.path.join(HERE, 'html_2022_q1_c.html'))
check('title == "My Favourite Sports"', find_text(root, 'title') == ['My Favourite Sports'],
      repr(find_text(root, 'title')))
check('h1 text == "My Favourite Sports"', find_text(root, 'h1') == ['My Favourite Sports'],
      repr(find_text(root, 'h1')))
ols = find(root, 'ol')
lis = [c for c in ols[0].children if c.tag == 'li'] if ols else []
check('ordered list with Football/Badminton/Formula 1',
      [x.text for x in lis] == ['Football', 'Badminton', 'Formula 1'], repr([x.text for x in lis]))

print()
print('TOTAL checks passed: %d' % OK)
print('FAILED checks: %d %s' % (len(BAD), BAD))
