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
            
            for i in range(1,n+1):
                if n % i == 0:
                    print(n//i)
                    m1 = int(str(num)[:n // i])
                    m2 = int(str(num)[n // i:])
                    if m1 - m2 == 0:
                        nums.append(num)
                        res = res + num
                        break
    print("res: ", res)    

main()
