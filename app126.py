def checksorted(a):
    length=len(a)
    if length==1 or length==0:
        return True
    return a[0]<=a[1] and checksorted(a[1:])
a=[1,2, 3, 4, 5, 6]
if checksorted(a):
    print("\nThe array is sorted")
else:
    print("\nThe array isn't sorted")