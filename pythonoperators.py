# /d:/python-basics/pythonoperators.py
# Demonstrate relational and logical operators in Python

def show(title, expr):
    print(f"{title:40}: {expr}")

def side_effect():
    print("side_effect() called")
    return True

if __name__ == "__main__":
    a = 10
    b = 5
    c = 10

    print("Relational operators")
    show("a == b", a == b)
    show("a != b", a != b)
    show("a > b", a > b)
    show("a >= c", a >= c)
    show("a < b", a < b)
    show("b <= c", b <= c)

    print("\nChained comparisons")
    show("1 < a <= 10", 1 < a <= 10)
    show("0 <= b < a", 0 <= b < a)

    print("\nLogical operators (and, or, not)")
    show("(a > b) and (b < c)", (a > b) and (b < c))
    show("(a == c) or (b > c)", (a == c) or (b > c))
    show("not (a < b)", not (a < b))

    print("\nOperator precedence and grouping")
    show("a > b and a == c", a > b and a == c)          # and has lower precedence than comparison
    show("(a > b) and (a == c)", (a > b) and (a == c))  # same, explicit grouping

    print("\nShort-circuit behavior")
    show("False and side_effect()", False and side_effect())  # side_effect not called
    show("True or side_effect()", True or side_effect())      # side_effect not called
    show("True and side_effect()", True and side_effect())    # side_effect called