def main():
    lines = input().split(",")
    lines = [s.split("-") for s in lines]
    res = 0
    nums = []
    for par in lines:
        # enterizamos
        l = int(par[0])
        r = int(par[1])
        
        for num in range(l, r+1):
            n = len(str(num))
            
            if n % 2 == 1: 
                continue
            
            m1 = int(str(num)[:n//2])
            m2 = int(str(num)[n//2:])
            if m1 - m2 == 0:
                nums.append(num)
                res = res + num
    print("res: ", res)    

main()
