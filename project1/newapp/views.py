# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.

# def search_view(request):
#     name = request.GET.get('name')
#     return HttpResponse(f"Hello {name}!")

from django.shortcuts import render

from django.shortcuts import render

def get_calculator_view(request):
    result = None
    error = None

    # URL se query string values nikalna
    a = request.GET.get('a')
    b = request.GET.get('b')
    op = request.GET.get('op')

    # Agar values di hui hain (form submit hua hai)
    if a is not None and b is not None and op is not None:
        try:
            x = float(a)   # string ko number me convert
            y = float(b)

            if op == 'add':
                result = x + y
            elif op == 'sub':
                result = x - y
            elif op == 'mul':
                result = x * y
            elif op == 'div':
                if y == 0:
                    error = "Cannot divide by zero."
                else:
                    result = x / y
            else:
                error = "Invalid operation."
        except ValueError:
            error = "Please enter valid numbers."

    return render(request, "get_calc.html", {
        "result": result,
        "error": error,
        "a": a or "",
        "b": b or "",
        "op": op or ""
    })
