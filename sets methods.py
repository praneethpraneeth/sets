Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #sets{}
... a={5,8.7,"Dinesh",9+4j,True,False}
... print(a)
... {False, True, 5, (9+4j), 8.7, 'Dinesh'}
... type(a)
... <class 'set'>
... 
... 
... 
... #add{}
... a={4,5,6,7,8,9,10}
... a.add(20)
... a
... {4, 5, 6, 7, 8, 9, 10, 20}
... b={1,2,6,7,9,1,3,}
... a.add(50)
... a
... {4, 5, 6, 7, 8, 9, 10, 20, 50}
... b.add(50)
... b
... {1, 2, 3, 50, 6, 7, 9}
... 
... 
... #issubset{}
... a={2,4,6,7,8,9}
... b={7,8,9}
a.issubset(b)
False
b.issubset(a)
True
b={2,4,6,7}
b.issubset(a)
True


#issuperset{}
a={2,3,5,6,7,9,20}
b={5,6,7,9}
a.issuperset{b)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a.issuperset(b)
True
b.issuperset{a)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
b.issuperset(a)
False


#union()
a={1,2,3,4,5,6,7,8}
b={9,8,10,20,50,70,90}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 70, 9, 10, 50, 20, 90}




#intersection()
a={1,2,3,4,5,6,7,8}
b={4,5,6,9,10,20}
a.intersection(b)
{4, 5, 6}
b.intersection(a)
{4, 5, 6}
a={1,3,4,6,7,9,10}
b={2,5,8,11,13}
a.intersection(b)
set()
b.intersection(a)
set()



#update()
a={2,4,5,6,8,7,9,10}
b={1,3,6,11,27,13}
a.update(b)
b
{1, 3, 6, 27, 11, 13}
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 27}
b.update(a)

b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 27}
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 27}
b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 27}



#difference()
a={10,20,30,40,50,60}
b={40,50,60,70,80,90}
a.difference(b)
{10, 20, 30}
b.difference(a)
{80, 90, 70}
SyntaxError: multiple statements found while compiling a single statement

#symmetric difference()
a={2,3,4,5,1,8,9,10,11,}
b={77,5,2,7,13,14,90}
a.symmetric_difference(b)
{1, 3, 4, 7, 8, 9, 10, 11, 77, 13, 14, 90}
a={1,2,3,4,5,6,7,8}
b={2,3,4,5,6,19,10}
a.symmetric_difference(b)
{1, 7, 8, 10, 19}
b.symmetric_difference(a)
{1, 7, 8, 10, 19}


#difference_update()
a={1,2,3,4,5,6,7,8,9}
b={4,5,6,7,8,9,10}
a.difference_update(b)
a
{1, 2, 3}
b.difference_update(a)
b
{4, 5, 6, 7, 8, 9, 10}
SyntaxError: multiple statements found while compiling a single statement


#intersection_update()
a={11,12,13,14,15,16,17}
b={12,13,14,16,17}
a.intersection_update(b)
a
{12, 13, 14, 16, 17}
b.intersection_update(a)
b
{12, 13, 14, 16, 17}


#symmetric_difference_update()
a={1,2,3,4,5,6,7,8,9}
b={3,4,5,6,7,8}
a.symmetric_difference_update(b)
a
{1, 2, 9}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}


#copy(),#clear(),#pop(),#remove()
a={3,4,5,6,7,8,9}
a.copy()
{3, 4, 5, 6, 7, 8, 9}
a.clear()
a
set()
a={4,5,6,7,8,9,10}
a.pop()
4
a.pop(4)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a.pop(4)
TypeError: set.pop() takes no arguments (1 given)

a.remove(8)
a
{5, 6, 7, 9, 10}
#discard()
a={3,4,5,7,8,9,10}
a.discard()
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a.discard()
TypeError: set.discard() takes exactly one argument (0 given)
a.discard(10)
a
{3, 4, 5, 7, 8, 9}


#disjoint()
a={1,2,3,4,5,6}
b={6,7,8,9,10}
a.isdisjoint(b)
False
a={1,2,3,4,5,6}
b={7,8,9,10,11}
a.isdisjoint(b)
True


a={3,4,5,6,7,8}
len(a)
6
a.index(6)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    a.index(6)
AttributeError: 'set' object has no attribute 'index'
a.count(4)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    a.count(4)
AttributeError: 'set' object has no attribute 'count'
