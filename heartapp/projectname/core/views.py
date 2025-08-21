from django.http import HttpResponse
from django.shortcuts import render
import os
from django.conf import settings
import pickle
import sklearn
model_path= os.path.join(settings.BASE_DIR,"heart-data.pkl")
with open(model_path, 'rb') as file:
    model = pickle.load(file)
def home(request):
    pred = None
    if request.method == "POST":
       age = (request.POST["age"])
       sex = (request.POST["sex"])
       cp= float(request.POST["cp"])
       trestbps = float(request.POST["trestbps"])
       chol = float(request.POST["chol"])
       fbs = request.POST["fbs"]
       restecg = float(request.POST["restecg"])
       thalach = float(request.POST["thalach"])
       exang = request.POST["exang"]
       oldpeak = request.POST["oldpeak"]
       slope = request.POST["slope"]
       ca = request.POST["ca"]
       thal= request.POST["thal"]
    
    
       pred=model.predict([[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
       if pred==1:
           pred = " Heart Disease Detected"
       else:
           pred = " No Heart Disease Detected"
    context={
        "prediction": pred
    }

    return render(request, "home.html",context)

def result(request):
    return HttpResponse("This is the result page")
