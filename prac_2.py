# write your code here
n=int(input())

marks=list(map(int,input().split()))

if any(mark < 40 for mark in marks):
	print("Fail")
else:
	avg=sum(marks)/n
	print(f"Aggregate Percentage: {avg:0.2f}")
	if(avg > 75):
		print("Grade: Distinction")
	elif (avg >= 60):
		print("Grade: First Division")
	elif (avg >= 50):
		print("Grade: Second Division")
	elif (avg >= 40):
		print("Grade: Third Division")
	