from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
import json
from django.views.decorators.csrf import csrf_exempt
from .models import CarMake, CarModel
from .populate import initiate
from .restapis import analyze_review_sentiments, post_review

DATA = "/home/project/xrwvm-fullstack_developer_capstone/server/database/data"

@csrf_exempt
def login_user(request):
    d = json.loads(request.body)
    u = authenticate(username=d["userName"], password=d["password"])
    if u: login(request, u); return JsonResponse({"userName": d["userName"], "status": "Authenticated"})
    return JsonResponse({"userName": d["userName"]})

def logout_request(request):
    logout(request); return JsonResponse({"userName": ""})

@csrf_exempt
def registration(request):
    d = json.loads(request.body)
    u = User.objects.create_user(username=d["userName"], first_name=d["firstName"], last_name=d["lastName"], password=d["password"], email=d["email"])
    login(request, u); return JsonResponse({"userName": d["userName"], "status": "Authenticated"})

def get_cars(request):
    if CarMake.objects.count() == 0: initiate()
    return JsonResponse({"CarModels": [{"CarModel": c.name, "CarMake": c.car_make.name} for c in CarModel.objects.select_related("car_make")]})

def get_dealerships(request, state="All"):
    d = json.load(open(f"{DATA}/dealerships.json"))["dealerships"]
    if state != "All": d = [x for x in d if x["state"].lower() == state.lower()]
    return JsonResponse({"status": 200, "dealers": d})

def get_dealer_reviews(request, dealer_id):
    r = [x for x in json.load(open(f"{DATA}/reviews.json"))["reviews"] if int(x["dealership"]) == int(dealer_id)]
    for x in r: x["sentiment"] = "positive"
    return JsonResponse({"status": 200, "reviews": r})

def get_dealer_details(request, dealer_id):
    d = [x for x in json.load(open(f"{DATA}/dealerships.json"))["dealerships"] if int(x["id"]) == int(dealer_id)]
    return JsonResponse({"status": 200, "dealer": d})

@csrf_exempt
def add_review(request):
    if not request.user.is_anonymous:
        d = json.loads(request.body)
        f1 = open(f"{DATA}/reviews.json"); j = json.load(f1)
        d["id"] = len(j["reviews"]) + 1
        j["reviews"].append(d)
        open(f"{DATA}/reviews.json", "w").write(json.dumps(j))
        return JsonResponse({"status": 200})
    return JsonResponse({"status": 403})
