from interpreter import Interpreter
from lexer import Lexer
from parser import Parser


def great():
    print(
        "Welcome to my math interpreter!"
        + "\n"
        + 'Type "quit" or "q" to exit.'
        + "\n"
        + 'Type "help" or "h" for list of operations.'
        + "\n"
    )


def helper():
    print(
        "List of operations:"
        + "\n"
        + '"+" - Plus - a+b'
        + "\n"
        + '"-" - Minus - a-b'
        + "\n"
        + '"*" - Times - a*b'
        + "\n"
        + '"/" - Divisions - a/b'
        + "\n"
        + '"%" - Modulo - a%b'
        + "\n"
        + '"^" - Exponents - a^b'
        + "\n"
        + '"!" - Factorial - a!'
        + "\n"
        + '"$" - Maximum - a$b -> returns the greater value between a and b'
        + "\n"
        + '"&" - Minimum - a&b -> returns the lower value between a and b'
        + "\n"
        + '"@" - Average - a@b -> returns the average value between a and b'
        + "\n"
        + '"~" - Negation - ~a -> returns the opposite signed value of a (works with -a to)'
        + "\n"
        + '"#" - SumDigits - a# -> returns the sum of the digits in "a" (works with floating point)'
        + "\n"
        + 'Type "quit" or "q" to exit.'
        + "\n"
        + 'Type "help" or "h" for list of operations.'
        + "\n"
    )


def main():
    great()
    running = True
    while running:
        try:
            text = input("calc > ")
            if text.lower() == "quit" or text.lower() == "q":
                running = False
                print("exiting...")
                continue
            if text.lower() == "help" or text.lower() == "h":
                helper()
                continue
            lexer = Lexer(text)
            tokens = lexer.generate_tokens()
            parser = Parser(tokens)
            tree = parser.parse()
            if not tree:
                continue
            interpreter = Interpreter()
            value = interpreter.visit(tree)
            print(value)
        except KeyboardInterrupt:
            print("exiting...")
            running = False
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()
