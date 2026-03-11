#brute force approach
def sec_largest(arr):
  l=len(arr) #7
  arr.sort() # 0,3,5,6.7,8,41,55
  for i in range(l-2,-1,-1):
    if(arr[i]!=arr[l-1]):
      return arr[i]
  return -1
arr=[8,6.7,0,3,5,41,55,56]
sec_largest(arr)


def better_sec_largest(arr):
  l=len(arr)
  largest = -1
  secondlargest = -1
  for i in range(l):
    if(arr[i]>largest):
      largest=arr[i]
  for i in range(l):
    if(arr[i]>secondlargest and arr[i]!=largest):    # time complexity is o(n*2) amd space complexity = (o(1))
      secondlargest=arr[i]
  return secondlargest
arr=[8,6.7,0,3,5,41,55,56]
print(better_sec_largest(arr))




# optimal approach
def optimal_sec_largest(arr):
  l=len(arr)
  largest = -1
  sec_largest = -1
  for i in range(l):
    if(arr[i]>largest):
      sec_largest=largest
      largest=arr[i]

    elif(arr[i]< largest and arr[i]>sec_largest):             # time complextity is o(n) and space complexity =o(1)
      sec_largest=arr[i]
  return sec_largest
arr=[8,6.7,0,3,5,41,55,56]
print(optimal_sec_largest(arr))