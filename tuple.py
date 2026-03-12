Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#tuple()
a=(2,4.5,"c",7+9j,True,False)
print(a)
(2, 4.5, 'c', (7+9j), True, False)
type(a)
<class 'tuple'>
len(a)
6
a.index(True)
4
a.count(4.5)
1
#sets{}
a={2,5.7,"pooja",6+9j,True,False}
print(a)
{False, True, (6+9j), 2, 5.7, 'pooja'}
b={5,7,8,4,5,6,0}
print(b)
{0, 4, 5, 6, 7, 8}
type(a)
<class 'set'>
a={1,2,3,4,5,6}
b={4,5,6}
a.add(20)
a
{1, 2, 3, 4, 5, 6, 20}
a.issubset(b)
False
b.issubset(a)
True
a={3,4,5,6,7,8}
b={1,2,3,4,5}
a.isupperset(b)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.isupperset(b)
AttributeError: 'set' object has no attribute 'isupperset'. Did you mean: 'issuperset'?
b.isupperset(a)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    b.isupperset(a)
AttributeError: 'set' object has no attribute 'isupperset'. Did you mean: 'issuperset'?
a={1,2,3,4,5,6,7}
b={5,6,7}
a.issupperset(b)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a.issupperset(b)
AttributeError: 'set' object has no attribute 'issupperset'. Did you mean: 'issuperset'?
a.issuperset(b)
True
#union
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#interseection
a={1,2,3,4,5,6,7}
b={5,6,7,8,9,10}
a.intersection(b)
{5, 6, 7}
#difference
a={1,2,3,4,5,6,7}
b={6,7,8,9,10,11,12}
a.difference(b)
{1, 2, 3, 4, 5}
b.difference(a)
{8, 9, 10, 11, 12}
#update
a={8,9,10,11,12,13}
b={1,2,3,4,5,6,7}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b.update(a)

b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a
{4, 5, 6, 7, 8, 9}
a.intersection_update(b)
b
{1, 2, 3, 4, 5, 6}
a.intersection_update(b)
b
{1, 2, 3, 4, 5, 6}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
a={2,3,4,5,6,7}
b={1,2,3,4,5,6,7,8,9}
a.difference_update(a)
a
set()
b.difference_update(b)
a
set()
b.difference_update(a)
b
set()
a={3,4,5,6,7,8,9,10}
b={1,2,3,4,5,6,11,12}
a.difference_update(b)
a
{7, 8, 9, 10}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 11, 12}
a={3,4,5,6,7,8}
b={1,2,3,4,5,6,7}
a.symmetric_difference(b)
{1, 2, 8}
a
{3, 4, 5, 6, 7, 8}
>>> b.symmetric_difference(a)
{1, 2, 8}
>>> a={10,20,30,40,50,60}
>>> b={30,40,50,60,70,80,90}
>>> a.symmetric_difference_update(b)
>>> a
{70, 10, 80, 20, 90}
>>> b.symmetric_difference_update(a)
>>> b
{40, 10, 50, 20, 60, 30}
>>> a={1,2,3,4,5,6,7}
>>> b={3,4,5,6,7,8,9}
>>> a.pop()
1
>>> a.remove(5)
>>> a
{2, 3, 4, 6, 7}
>>> a={1,2,3,4,5,6,7}
>>> a.copy()
{1, 2, 3, 4, 5, 6, 7}
>>> a.clear()
>>> a
set()
>>> b=set()
>>> b.add(30)
>>> b
{30}
>>> a={2,3,4,5,6,7}
>>> a.discard(6)
>>> a
{2, 3, 4, 5, 7}
>>> len(a)
5
>>> a={4,5,6}
>>> b={1,2,3}
>>> a.isdisjoint(b)
True
>>> b.isdisjoint(a)
True
