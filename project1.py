import re
# ----------------------------------------------
def findvariable(eq):
    match = re.search(r'[a-zA-Z]', eq)
    return match
# ----------------------------------------------
def eqsign(eq):
    return "=" in eq
# ----------------------------------------------
def solvenovareq(eq):
    try:
        if eqsign(eq):
            left, right = eq.split("=", 1)
            if right.strip() == "":
                result1 = eval(left)
                result = f"{left} = {round(result1)}"
                return result
            elif left.strip() == "":
                print("Wrong input")
            else:
                if eval(left) == eval(right):
                    return f"The equation {eq} is correct"
                else:
                    return f"The equation {eq} is incorrect"
        else:
            result1 = eval(eq)
            result = f"{eq} = {result1}"
            return result
    except ZeroDivisionError:
        print("Can't divide by Zero")
# ----------------------------------------------
def normalize(eq):
    eq = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', eq)
    return eq
# ----------------------------------------------
def finddeg(eq):
    left, right = eq.split("=")
    if left == "" or right == "":
        print("Equation is unsolvable")
        return None
    degrees = re.findall(r'[a-zA-Z]\*\*(\d+)', eq)
    if not degrees:
        return 1
    return max(map(int, degrees))
# ----------------------------------------------
def parseline(eq,var="x"):
    left,right = eq.split("=")
    combined = f"({left})-({right})"
    def f(val):
        return eval(combined.replace(var, f"({val})"))
    f0 = f(0)
    f1 = f(1)
    b = f0
    k = f1-f0
    return k,b
# ----------------------------------------------
def solvelineeq(eq,var):
    k,b = parseline(eq,var)
    if k == 0:
        if b == 0:
            return "Any variable is a solution"
        else:
            return "No solution"
    result = -b/k
    return f"For equation {eq}, {var} = {result}"
# ----------------------------------------------
def parsequad(eq, var="x"):
    left, right = eq.split("=")
    combined = f"({left})-({right})"
    def f(val):
        return eval(combined.replace(var, f"({val})"))
    
    f0 = f(0)
    f1 = f(1)
    f2 = f(2)
    
    a = (f2 - 2*f1 + f0) / 2
    b = f1 - f0 - a
    c = f0
    
    return a, b, c
# ----------------------------------------------
def solvequadeq(eq,var="x"):
    a,b,c = parsequad(eq,var)
    if a == 0:
        return solvelineeq(eq, var)
    discr = b**2-4*a*c
    if discr < 0:
        return "No solution exists for this equation"
    elif discr == 0:
        result = -b/(2*a)
        return f"For equation {eq}: \n {var}={result}"
    else:
        result1 = (-b+discr**(1/2))/(2*a)
        result2 = (-b-discr**(1/2))/(2*a)
        return f"For equation {eq}: \n {var}1 = {result1}\n{var}2 = {result2}"
# ----------------------------------------------
def findallvariables(eq):
    return list(set(re.findall(r'[a-zA-Z]', eq)))
# ----------------------------------------------
def parseline2var(eq, var1="x", var2="y"):
    left, right = eq.split("=")
    combined = f"({left})-({right})"
    def f(v1, v2):
        return eval(combined.replace(var1, f"({v1})").replace(var2, f"({v2})"))
    a = f(1, 0) - f(0, 0)
    b = f(0, 1) - f(0, 0)
    c = f(0, 0)
    return a, b, c
# ----------------------------------------------
def solve2vareqs(eq1, eq2, var1, var2):
    a1, b1, c1 = parseline2var(eq1, var1, var2)
    a2, b2, c2 = parseline2var(eq2, var1, var2)
    det = a1*b2 - a2*b1
    if det == 0:
        return "No unique solution (parallel or same lines)"
    x = (-c1*b2 + c2*b1) / det
    y = (-a1*c2 + a2*c1) / det
    return f"{var1} = {x}\n{var2} = {y}"
# ----------------------------------------------
def main():
    print("Choose operation")
    print("-----------------------")
    print("1. Solve equation;")
    print("2. See the last 10 operations;")
    print("3. Exit;")
    try:
        chosenop = int(input("Enter operation number: "))
        if chosenop == 1:
            print("Use these for correct answer:")
            print("Plus     | +")
            print("Minus    | -")
            print("Multiply | *")
            print("Division | /")
            print("Power    | **")
            print("x-th Root   | **(1/x)")
            print("don't use spaces!")
            print("-----------------------")
            eq = input("Enter equation: ").replace(" ", "")

            if not eq:
                print("No input provided.")
                return
            if len(findallvariables(eq)) < 2:
                if findvariable(eq) is None:
                    result = solvenovareq(eq)
                    print(result)
                    with open ("log.txt","a") as f:
                        f.write(result + "\n" +"---" +"\n")
                else:
                    eq = normalize(eq)
                    var = findvariable(eq).group()
                    deg = finddeg(eq)
                    if deg is None:
                        return
                    elif deg == 1:
                        result = solvelineeq(eq,var)
                        if isinstance(result, str):
                            print("-----------------------")
                            print(result)
                            with open ("log.txt","a") as f:
                                f.write(result + "\n"+"---" +"\n")
                        else:
                            print("-----------------------")
                            print(f"[  x = {result}  ]")
                            with open ("log.txt","a") as f:
                                f.write(result + "\n"+"---" +"\n")
                    elif deg == 2:
                        result = solvequadeq(eq,var)
                        print(result)
                        with open ("log.txt","a") as f:
                            f.write(result + "\n"+"---" +"\n")
                    else:
                        print("Not Supported Yet")
                print("-----------------------")
            elif len(findallvariables(eq)) == 2:
                var1, var2 = findallvariables(eq)
                eq = normalize(eq)
                print(f"Two variables detected: {var1}, {var2}")
                eq2 = input("Enter second equation: ").replace(" ", "")
                eq2 = normalize(eq2)
                eq2_vars = set(findallvariables(eq2))
                eq1_vars = {var1, var2}
                if eq2_vars != eq1_vars:
                    print(f"Error: second equation must use the same variables ({var1}, {var2}).")
                else:
                    result = solve2vareqs(eq, eq2, var1, var2)
                    print(result)
                    with open("log.txt", "a") as f:
                        f.write(eq + "\n" + eq2 + "\n" + result + "\n" + "---" + "\n")

            else:
                print("Not supported yet")
            
        elif chosenop == 2:
            print("---")
            with open("log.txt", "r") as f:
                content = f.read()
            entries = [e.strip() for e in content.split("---") if e.strip()]
            last10 = entries[-10:][::-1]
            for i, entry in enumerate(last10, 1):
                print(f"{i}. {entry}")
                print("---")
        elif chosenop == 3:
            exit()
        else:
            print("Input value should be in range [1;3]")
    except ValueError:
        print("--------------------")
        print("Input should be int!")
        print("--------------------")
# ----------------------------------------------
while True:
    main()