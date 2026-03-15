Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #string methods
>>> #len(a)
>>> a="codegnan"
>>> len(a)
8
>>> b="pyhton course"
>>> len(b)
13
>>> c=""
>>> len(c)
0
>>> d=" "
>>> len(d)
1
>>> #count
>>> a='twinkle twinkle little star"
SyntaxError: incomplete input
>>> a="twinkle twinkle little star"
>>> count(a)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count(t)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.count(t)
NameError: name 't' is not defined
>>> a.count("t")
5
>>> a.count("twinkle")
2
>>> a.count("z")
0
>>>  #find a string
>>> a="puthon"
>>> a[1]
'u'
a.find("t")
2
#escape sequences
#n-> new line
#t->tab space
a="name\nmobile no\tclass"
print(a)
name
mobile no	class
 #replace
a"wait until you succeed"
SyntaxError: invalid syntax

a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'

a="wait wait until you succeed"
a.replace("wait","work")
'work work until you succeed'
a="wait wait until you succeed"
print("wait","work",1)
wait work 1
a="wait wait until you succeed"
a.replace("wait","work",1)
'work wait until you succeed'

#upper
a="afkmr"
a.upper()
'AFKMR'
a="SGBHT"
a.lower()
'sgbht'
#lower
a="HDFHN"
a.lower()
'hdfhn'
a="dfndf"
a.captilized()
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    a.captilized()
AttributeError: 'str' object has no attribute 'captilized'. Did you mean: 'capitalize'?
a.capatilize()
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.capatilize()
AttributeError: 'str' object has no attribute 'capatilize'. Did you mean: 'capitalize'?
a.capitalize()
'Dfndf'
a='putyhon course"
SyntaxError: incomplete input
a="pythin course"
a.title()
'Pythin Course'
a.is digit()
SyntaxError: invalid syntax
a.isdigit()
False
a.isalpha()
False
d="1234'
SyntaxError: incomplete input
a="134"
a.isdigit()
True
a.isalnum()
True
#strip
#l strip,r strip
a="     hari     "
a.strip()
'hari'
a.lstrip()
'hari     '
a.rstrip()
'     hari'
#split
a="codegnan"
a.split()
['codegnan']
a="codegnan java c pyth"
a.split()
['codegnan', 'java', 'c', 'pyth']
#join
a="java","python","c"
"".join(a)
'javapythonc'
" ".join(a)
'java python c'
"k".join(a)
'javakpythonkc'
 #concatenation
a="code"
b="gnan"
print(a+b)
codegnan
print(a+" "+b)
code gnan
print(a+" "+b).title()
code gnan
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    print(a+" "+b).title()
AttributeError: 'NoneType' object has no attribute 'title'
print((a+" "+b).title())
Code Gnan
#formatting
a=5
b=6
ptint(a+b)
Traceback (most recent call last):
  File "<pyshell#86>", line 1, in <module>
    ptint(a+b)
NameError: name 'ptint' is not defined. Did you mean: 'print'?
print(a+b)
11
print("the sum is",a+b)
the sum is 11
city="vij"
print("the city is",city)
the city is vij
#format method
a="motu"
b="patilu"
print("hello {}{}".format(a,b))
hello motupatilu
print("hello {} hello {}".format(a,b))
hello motu hello patilu
#fstring
a="aravind"
b="navya"
print(f"hello {a}{b}")
hello aravindnavya
