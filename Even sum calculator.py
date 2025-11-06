print ("#Even number sum calculator by GHAITE ELMOURABIT")
print()
print("Input your numbers seperated by spaces:")

nlist= map(int, input().split())

def is_even(n):
	return not n % 2 
	
def even_sum(nums):
	result = 0
	for i in nums:
		if is_even(i):
			result += int(i)
	return(result)

print (even_sum(nlist))
			
