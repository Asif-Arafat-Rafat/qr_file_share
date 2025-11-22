from django.db.models.functions import Length
from django.shortcuts import render,HttpResponse
import qrcode
import qrcode.image.svg
from io import BytesIO
import random
import base64
import string

def session_gen(length=4):
    chars=string.ascii_letters+string.digits
    session_id=''.join(random.choices(chars,k=length))
    return session_id

def generate_qr_code(s_id):
    img=qrcode.make(s_id)
    buffer = BytesIO()
    img.save(buffer,format="PNG")
    buffer.seek(0)
    response=base64.b64encode(buffer.getvalue()).decode()
    return response
    
def home(request):
    s_id=session_gen()
    session_info=generate_qr_code(s_id)
    return render(request,"base1.html",{"session_info":[session_info,s_id]})
# Create your views here.
