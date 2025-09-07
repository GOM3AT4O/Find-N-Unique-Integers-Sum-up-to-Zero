import numpy as np 
n = int(input("Enter a number: "))
arr = []
if n %2 == 0 :

   for i in range(n //2 ):
            
         num1 = np.random.randint(1, 100)
         num2 = -1 * num1 
         while num1 in arr or num2 in arr :
             num1 = np.random.randint(1, 100)
             num2 = -1 * num1
         arr.append(int(num1))
         arr.append(int(num2))
   arr.sort()   
   print(arr)
else:

    for i in range((n-3) //2 ):
       num1 = np.random.randint(1, 100)
       num2 = -1 * num1 
       while num1 in arr or num2 in arr :
              num1 = np.random.randint(1, 100)
              num2 = -1 * num1

       arr.append(int(num1))
       arr.append(int(num2))
    if n == 1 :
        arr.append(0)
        print(arr)
        exit()
    rng = np.random.default_rng()
    a = rng.integers(1,10)
    b = rng.integers(1,10)
    c = a + b 
    while c > 9  :
                a = rng.integers(1,100)
                b = rng.integers(1,100)
                c = a+b
    c*=-1 
    while a in arr or b in arr or c in arr :
        a = rng.integers(1,100)
        b = rng.integers(1,100)
        c = a + b
        while c > 9  or a == b  :
                a = rng.integers(1,100)
                b = rng.integers(1,100)
                c = a+b
        c*=-1
    arr.append(int(a))
    arr.append(int(b))
    arr.append(int(c))
    arr.sort()
    print(arr)
