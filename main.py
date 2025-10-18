def move_0(a, array_size): 
    zero = 0 
    non_zero = 0 
    while non_zero < array_size: 
        if a[non_zero] != 0: 
            a[zero], a[non_zero] = a[non_zero], a[zero] 
            zero += 1 
        non_zero += 1 

array = [0,4,0,0,6,7,8,3,6,0] 
array_size = len(array)
print("Original array:", array)  
move_0(array, array_size) 
print("Array after moving zeros to the end:", array) 

