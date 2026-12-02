class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = set(['+', '-', '*', '/'])
        stack = []

        for token in tokens:
            if token in operations:
                a = stack.pop()
                b = stack.pop()

                match token:
                    case '+':
                        c = b + a
                    case '-':
                        c = b - a
                    case '*':
                        c = b * a
                    case '/':
                        c = int(b / a)
                stack.append(c)
            else:
                stack.append(int(token))
        
        return stack[0]