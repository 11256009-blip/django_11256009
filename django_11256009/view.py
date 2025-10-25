from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def whoamI(request):
    return HttpResponse(
        f'''
        <html>
        <body>
        <h1>台北商業大學五專資管科<h1>
        <label>11256009<label>
        <h2>洪子翔<h2>
        </body>
        </html>    
        ''' 
    )