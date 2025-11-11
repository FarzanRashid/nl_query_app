from .models import Customer
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .langchain_agent import ask_database
import json

def home(request):
    customers = Customer.objects.all()
    return render(request, 'customers/home.html', {'customers': customers})


@csrf_exempt

def ask(request):
    if request.method == "POST":
        data = json.loads(request.body)
        question = data.get("question", "").strip()
        if not question:
            return JsonResponse({"answer": "Please provide a question.", "query": None})

        response = ask_database(question)


        request.session['sql_query'] = response.get("query")
        request.session['result'] = response.get("result")

        return JsonResponse({"redirect": "/result/"})

    return JsonResponse({"error": "Only POST requests are allowed."}, status=405)

def result_page(request):

    sql_query = request.session.get('sql_query')
    result = request.session.get('result')

    table_data = []

    if result:
        if isinstance(result, dict):
            text_result = result.get("result", "")
        else:
            text_result = str(result)

        if isinstance(text_result, str):
            lines = text_result.splitlines()
            for line in lines:
                table_data.append(line.split(','))

    return render(request, 'customers/result.html', {
        'sql_query': sql_query,
        'table_data': table_data
    })
