from datetime import date
from django.http import HttpResponse


def index(request):
    template = "<html><body>This is your first view</body></html>"
    return HttpResponse(content=template)


def get_date(request):
    today = date.today()
    template = "<html>" \
               "Today's date is {}" \
               "</html>".format(today)

    return HttpResponse(content=template)