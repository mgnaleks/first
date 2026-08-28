from django.shortcuts import render
import math

def calculator(request):
    result = ''
    expression = ''
    
    if request.method == 'POST':
        expression = request.POST.get('expression', '')
        action = request.POST.get('action', '')
        
        # Handle clear
        if action == 'clear':
            expression = ''
            result = ''
        # Handle calculate
        elif action == 'calculate':
            try:
                # Replace display symbols with Python math equivalents
                eval_expr = expression.replace('sin', 'math.sin') \
                                   .replace('cos', 'math.cos') \
                                   .replace('tan', 'math.tan') \
                                   .replace('sqrt', 'math.sqrt') \
                                   .replace('log', 'math.log10') \
                                   .replace('ln', 'math.log') \
                                   .replace('π', 'math.pi') \
                                   .replace('e', 'math.e') \
                                   .replace('^', '**')
                result = eval(eval_expr)
                # Format result
                if isinstance(result, float):
                    result = f"{result:.10g}"
            except Exception as e:
                result = f"Error: {str(e)}"
        # Handle trig functions
        elif action in ['sin', 'cos', 'tan', 'sqrt', 'log', 'ln']:
            try:
                value = float(expression) if expression else 0
                if action == 'sin':
                    result = math.sin(math.radians(value))
                elif action == 'cos':
                    result = math.cos(math.radians(value))
                elif action == 'tan':
                    result = math.tan(math.radians(value))
                elif action == 'sqrt':
                    result = math.sqrt(value)
                elif action == 'log':
                    result = math.log10(value)
                elif action == 'ln':
                    result = math.log(value)
                
                if isinstance(result, float):
                    result = f"{result:.10g}"
                expression = str(result)
            except Exception as e:
                result = f"Error: {str(e)}"
        # Handle constants
        elif action == 'pi':
            expression += 'π'
        elif action == 'e':
            expression += 'e'
        # Handle basic operations
        elif action in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.', 
                       '+', '-', '*', '/', '(', ')', '^']:
            expression += action
    
    context = {
        'expression': expression,
        'result': result,
    }
    return render(request, 'calculator/calculator.html', context)
