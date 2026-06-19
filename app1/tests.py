from django.test import TestCase
import json, os, PIL
from PIL import Image
# Create your tests here.


try:
    with open("app1/static/JSON/products.json","r") as file:
        exst_file = json.load(file)
except:
    print("error")

# p_image = Image.open(("app1/static/"+exst_file["1"]["image"]))
# p_image.show()


for i in exst_file:
    # i['id'] = (list(exst_file.keys())).index(i)
    exst_file[i]['id'] = i

with open("app1/static/JSON/products.json","w") as file:
    json.dump(exst_file, file)