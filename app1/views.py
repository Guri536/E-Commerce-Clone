from django.shortcuts import render, redirect, HttpResponseRedirect
from django.contrib.auth.models import User, auth
from django.contrib import auth, messages
import datetime, random
from django.utils.safestring import mark_safe
from django.template import RequestContext
from .models import history
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
import json, os, PIL
from django.http import JsonResponse
from PIL import Image

def main_pg(r):
    if r.method=="POST":
        if r.POST['id'] == "1":
            print("asdh")
            return HttpResponseRedirect('product')
        # print("Wtf")
    return render(r, 'main_page.html')

def main_res(r):
    # print(no)

    if r.method=="GET":
        with open("app1/static/JSON/products.json","r") as file:
            push_fl = json.load(file)
        sample_l = random.sample(list(push_fl.keys()), int(r.GET.get('no')))
        send_fl = {}

        # print(sample_l)
        for i in sample_l:
            send_fl[sample_l.index(i)+1] = push_fl[i]
        # print(send_fl)
        return JsonResponse(send_fl)

def login(r):
    if r.user.is_authenticated:
        return redirect('main')
    if r.method=='POST':
        emailw = r.POST['email']
        passw = r.POST['pass']
        try:
            usernamew = User.objects.get(email=emailw.lower()).username
            user = auth.authenticate(username = usernamew, password=passw)
            if user is not None:
                auth.login(r, user)
                return redirect('main')
            else:
                messages.error(r, "Incorrect email or password.", extra_tags='error')
        except:
            messages.error(r, "Incorrect email or password.", extra_tags='error')
    return render(r, 'login.html')

def sign(r):
    if r.method=='POST':
        username= r.POST['Username']
        email = r.POST['email']
        pass1 = r.POST['pass']
        pass2 = r.POST['pass2']
        if pass1==pass2:
            # print("TEst")
            User.objects.create_user(username=username, email=email, password=pass1)
            return redirect('login')
    return render(r,'sign_up.html')

def logout(r):
    auth.logout(r)
    return redirect('login')

def add_tool(r):
    if r.method == 'POST':
        if r.POST['id'] == "1":
            recieved_data = r.POST['data2']
            data_dict = json.loads(recieved_data)
            push_dic = {}
            items_no = (len(data_dict[list(data_dict.keys())[0]]))
            print(items_no)
            try:
                with open("app1/static/JSON/products.json","r") as file:
                    exst_file = json.load(file)
                    exist_items = len(exst_file)
                    push_dic = exst_file
            except:
                exist_items = 0
            for i in range(items_no):
                push_dic[exist_items+i+1]={}
                for j in (list(data_dict.keys())):
                    # print(j)
                    if(j=="image"):
                        push_dic[exist_items+i+1][j] = []
                        # print(type(data_dict[j][i]), data_dict[j][i])
                        # print(len(data_dict[j][i]))
                        for k in range(len(data_dict[j][i])):
                            # print(k)
                            p_image = Image.open(("app1/static/"+data_dict[j][i][k]))
                            if not os.path.isdir("app1\static\products"):
                                os.mkdir(("app1\static\products"))
                            if not os.path.isdir(("app1\static\products\{}".format(data_dict["name"][i]))):  
                                os.mkdir(("app1\static\products\{}".format(data_dict["name"][i])), 0o666)
                            name = data_dict[j][i][k].rsplit('.',1)
                            p_image.save(("app1/static/products/{}/{}_{}.png".format(data_dict["name"][i],data_dict["title"][i],k)),format="png")
                            push_dic[exist_items+i+1][j].append("{}_{}.png".format(data_dict["title"][i],k))
                    else:
                        push_dic[exist_items+i+1][j]=data_dict[j][i]
            with open("app1/static/JSON/products.json","w") as file:
                json.dump(push_dic,file)
    return render(r, 'admin_add_item.html')

def product_page(r):
    # print(r.GET.get('id'))
    return render(r, 'prd_page.html')

def ret_prd(r):
    if r.method =='GET':
        # print(r.GET.get('id'))
        
        with open("app1/static/JSON/products.json","r") as file:
            var = json.load(file)
        send_prd = var[r.GET.get('id')]
        return JsonResponse(send_prd)