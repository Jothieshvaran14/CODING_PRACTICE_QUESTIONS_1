import re

def count_ops(expr):
    return expr.count('+') + expr.count('*')

def simplify(expr):
    try:
        val = eval(expr.replace('^', '**'))
        if isinstance(val, (int, float)):
            return str(val)
    except:
        pass
    return expr

def reduce_form(expr):
    expr = expr.replace(' ', '')
    expr = simplify(expr)
    if expr.isdigit():
        return 0

    expr = expr.replace('x*x', 'xx').replace('x*y', 'xy').replace('y*x', 'xy').replace('y*y', 'yy')

    forms = [
        (r'a1a2xx\+a1b2x\+a2b1x\+b1b2', '(a1x+b1)*(a2x+b2)'),
        (r'a1a2xy\+a1b2x\+a2b1y\+b1b2', '(a1x+b1)*(a2y+b2)'),
        (r'a1a2xx\+a1b2x\+a2b1xy\+b1b2y', '(a1x+b1y)*(a2x+b2)')
    ]
    return count_ops(expr)

def main():
    expr = input().strip()
    expr = expr.replace(' ', '')
    simplified_expr = simplify(expr)
    if simplified_expr.isdigit():
        print(0)
        return

    ops = count_ops(expr)
    expr = expr.replace('x*x', 'xx').replace('y*y', 'yy').replace('x*y', 'xy').replace('y*x', 'xy')

    patterns = [
        (r'(\d*)x\*(\d*)x\+(\d*)x\+(\d*)', '(ax+b)*(cx+d)'),
        (r'(\d*)x\*(\d*)y\+(\d*)x\+(\d*)y\+(\d*)', '(ax+b)*(cy+d)'),
        (r'(\d*)x\*(\d*)x\+(\d*)x\+(\d*)x\*y\+(\d*)y', '(ax+by)*(cx+d)')
    ]

    min_ops = ops
    for pat, rep in patterns:
        if re.search(pat, expr):
            min_ops = min(min_ops, ops - 2)
    print(min_ops)

if __name__ == "__main__":
    main()
