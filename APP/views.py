from django.shortcuts import render, redirect
from . models import UserPersonalModel, UserImageModel
from . forms import UserPersonalForm, UserRegisterForm
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
import numpy as np


import cv2
import base64
from io import BytesIO

from keras.models import load_model
from PIL import Image, ImageOps
from tensorflow import keras
from . import forms


def Landing_1(request):
    return render(request, '1_Landing.html')

def Register_2(request):
    form = UserRegisterForm()
    if request.method =='POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            user = form.cleaned_data.get('username')
            messages.success(request, 'Account was successfully created. ' + user)
            return redirect('Login_3')

    context = {'form':form}
    return render(request, '2_Register.html', context)


def Login_3(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('Home_4')
        else:
            messages.info(request, 'Username OR Password incorrect')

    context = {}
    return render(request,'3_Login.html', context)

def Home_4(request):
    return render(request, '4_Home.html')

def Teamates_5(request):
    return render(request,'5_Teamates.html')

def Domain_Result_6(request):
    return render(request,'6_Domain_Result.html')

def Problem_Statement_7(request):
    return render(request,'7_Problem_Statement.html')
    

def Per_Info_8(request):
    if request.method == 'POST':
        fieldss = ['firstname','lastname','age','address','phone','city','state','country']
        form = UserPersonalForm(request.POST)
        if form.is_valid():
            print('Saving data in Form')
            form.save()
        return render(request, '4_Home.html', {'form':form})
    else:
        print('Else working')
        form = UserPersonalForm(request.POST)    
        return render(request, '8_Per_Info.html', {'form':form})
    
    
def to_data_uri(pil_image):
        data = BytesIO()
        pil_image.save(data, "JPEG") # pick your format
        data64 = base64.b64encode(data.getvalue())
        return u'data:img/jpeg;base64,'+data64.decode('utf-8') 

def to_image(numpy_img):
    img = Image.fromarray((numpy_img*255).astype('uint8'), 'L')
    return img

def read_image(path):
        x = cv2.imread(path, cv2.IMREAD_COLOR)
        x = cv2.resize(x, (128, 128))
        x = x/255.0
        x = x.astype(np.float32)
        x = np.expand_dims(x, axis=0)
        return x

def Deploy_9(request): 
     if request.method == "POST":
        form = forms.UserImageForm(files=request.FILES)
        if form.is_valid():
            print('HIFORM')
            form.save()
        obj = form.instance

        result = UserImageModel.objects.latest('id')
        models = keras.models.load_model('E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/APP/LENET.h5')
        data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
        image = Image.open("E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/media/" + str(result)).convert("RGB")
        size = (224, 224)
        image = ImageOps.fit(image, size, Image.ANTIALIAS)
        image_array = np.asarray(image)
        normalized_image_array = (image_array.astype(np.float32) / 127.0) - 1
        data[0] = normalized_image_array
        classes = ['normal','tumor']
        prediction = models.predict(data)
        idd = np.argmax(prediction)
        a = (classes[idd])
        if a == 'normal':
            a = 'THE KIDNEY SEGMENTATION DETECT IN NORMAL OF THIS IMAGE. SO, CONDITION IS NORMAL'
            b = ''
            c = ''
            d = ''
            e = ''
            models = load_model('E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/APP/NORMAL.h5')
            test_image = 'E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/media/' + str(result)
            y = read_image(test_image)
            y_pred = models.predict(y)[0] > 0.5
            y_pred = np.squeeze(y_pred, axis=-1)
            y_pred = y_pred.astype(np.int32)
            pil_image = to_image(y_pred)
            image_uri = to_data_uri(pil_image)
            obj = form.instance
        elif a == 'tumor':
            a = 'THE KIDNEY SEGMENTATION DETECT IN TUMOR OF THIS IMAGE.'
            b = ' Consume a diet rich in fruits, vegetables, and whole grains to promote overall health. Maintain adequate fluid intake to support kidney function and flush out toxins. Excessive alcohol can contribute to kidney damage, so moderation is key. Physical activity aids in weight management and overall well-being. Chronic stress may impact health; adopt stress-reducing practices.'
            c = 'Maintain a balanced diet and engage in regular exercise to manage weight. Cease tobacco use to significantly reduce the risk of kidney tumors. Periodic health check-ups help in early detection and management. Manage hypertension through lifestyle changes or medication. If working with hazardous substances, use appropriate protective equipment.'
            d = ' Inherited genetic mutations can increase the risk of kidney tumors. Tobacco use is a major contributor to the development of kidney cancer. Being overweight can elevate the risk of kidney tumors. High blood pressure is a known factor associated with kidney cancer. Certain workplace chemicals and substances may contribute to kidney tumor development.'
            e = ' One of the most common symptoms, blood in the urine can range from pink to dark red. Persistent pain or discomfort in the back or side, where the kidneys are located, may be indicative of a kidney tumor. Unintended weight loss without changes in diet or physical activity could be a symptom. Feeling excessively tired or weak, unrelated to other factors like lack of sleep or strenuous activity. Swelling in the ankles or legs, and palpable lumps in the abdomen, may occur if the tumor grows large. In some cases, kidney tumors can cause systemic symptoms such as fever and night sweats. Kidney tumors can sometimes lead to elevated blood pressure.'
            
            models = load_model('E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/APP/TUMOR.h5')
            test_image = 'E:/ITPSG01-FINAL/ITPSG01-FINAL CODING/Deploy/PROJECT/media/' + str(result)
            y = read_image(test_image)
            y_pred = models.predict(y)[0] > 0.5
            y_pred = np.squeeze(y_pred, axis=-1)
            y_pred = y_pred.astype(np.int32)
            pil_image = to_image(y_pred)
            image_uri = to_data_uri(pil_image)
            obj = form.instance

        return render(request, '9_Deploy.html',{'form':form,'obj':obj,'image_uri': image_uri,'output':a,'answer':b,'out':c,'put':d,'ans':e})
    
     else:
        form = forms.UserImageForm()
        return render(request, '9_Deploy.html',{'form':form})
     
def Per_Database_10(request):
    models = UserPersonalModel.objects.all()
    return render(request, '10_Per_Database.html', {'models':models})

def Logout(request):
    logout(request)
    return redirect('Landing_1')
