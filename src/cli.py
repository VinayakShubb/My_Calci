import sys
import click

# Assuming a calculator.py file exists with these functions
from calculator import add, subtract, multiply, divide, power, square_root


@click.command()
@click.argument('operation', type=click.Choice(['add', 'subtract', 'multiply', 'divide', 'power', 'sqrt']))
@click.argument('num1', type=float)
@click.argument('num2', type=float, required=False)
def calculate(operation, num1, num2=None):
    """
    A simple command-line calculator that performs an operation on one or two numbers.

    Examples:
    \b
    python src/cli.py add 5 3
    python src/cli.py multiply 4 2.5
    python src/cli.py sqrt 16
    """
    # A mapping from operation strings to the actual functions
    operations = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide,
        'power': power,
        'sqrt': square_root,
    }

    # Operations that require only one number
    unary_operations = {'sqrt'}

    try:
        # Validate that two numbers are provided for binary operations
        if operation not in unary_operations and num2 is None:
            click.echo(f"Error: The '{operation}' operation requires a second number.")
            sys.exit(1)

        # Get the corresponding function from the dictionary
        func = operations[operation]

        # Calculate the result
        if operation in unary_operations:
            result = func(num1)
        else:
            result = func(num1, num2)

        # Format the result nicely (integer if it's a whole number)
        if result == int(result):
            click.echo(int(result))
        else:
            click.echo(f"{result:.2f}")

    except ZeroDivisionError:
        click.echo("Error: Cannot divide by zero.")
        sys.exit(1)
    except ValueError as e:
        click.echo(f"Error: Invalid input. {e}")
        sys.exit(1)
    except Exception as e:
        click.echo(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == '__main__':
    calculate()