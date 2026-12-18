def infixtosuffix(infixequation):
    suffix = []
    stack = []
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    num = ""

    for char in infixequation:
        if char.isdigit():
            num += char
        else:
            if num:
                suffix.append(num)
                num = ""
            if char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    suffix.append(stack.pop())
                stack.pop()  # 弹出左括号
            elif char in '+-*/':
                while stack and stack[-1] != '(' and precedence[stack[-1]] >= precedence[char]:
                    suffix.append(stack.pop())
                stack.append(char)

    if num:
        suffix.append(num)

    while stack:
        suffix.append(stack.pop())

    return suffix

def evaluate_equation(equation):
    suffix_equation = infixtosuffix(equation)
    print("The suffix equation is: ", suffix_equation)
    stack = []
    for char in suffix_equation:
        if char.isdigit():
            stack.append(float(char))
        else:
            b = stack.pop()
            a = stack.pop()
            if char == '+':
                stack.append(a + b)
            elif char == '-':
                stack.append(a - b)
            elif char == '*':
                stack.append(a * b)
            elif char == '/':
                stack.append(a / b)

    return stack[0]
equation = input("Please enter an equation: ")
print ("The result of the equation is: ", evaluate_equation(equation))