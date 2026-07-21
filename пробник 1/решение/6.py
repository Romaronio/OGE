from turtle import *
tracer(0)
left(0)
screensize(5000, 5000)
k = 10
for i in range(2):
	fd(6 * k)
	left(270)
	back(20 * k)
	right(90)
pu()
fd(3 * k)
right(90)
back(3 * k)
left(90)
pd()
for i in range(2):
	fd(15 * k)
	right(90)
	fd(70 * k)
	right(90)
pu()
for x in range(-40, 40):
	for y in range(-40, 40):
		goto(x * k, y * k)
		dot(2)
done()