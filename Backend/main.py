# import fastapi modules
from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse,RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

# import os module for paths
import os

# import own modules
from Service.video_service import generate_frames,start,stop
from Event_Manager.event_manager import eventsmanager


# Paths of Events(images) & Templates(html) & Static (css,js)
BASE_DIR =os.path.dirname(os.path.dirname((__file__)))
IMAGE_DIR =os.path.join(BASE_DIR, "Events", "Images")
VIDEO_DIR=os.path.join(BASE_DIR, "Events", "Videos")
TEMPLATE_DIR=os.path.join(BASE_DIR,"Frontend","Templates")
STATIC_DIR=os.path.join(BASE_DIR,"Frontend","Static")

# initilize app
app=FastAPI()

# Give directory of static files
app.mount("/images",StaticFiles(directory=IMAGE_DIR),name="images")
app.mount("/videos",StaticFiles(directory=VIDEO_DIR),name="videos")
app.mount("/Static",StaticFiles(directory=STATIC_DIR),name="Static")

# Directory of html files
template=Jinja2Templates(TEMPLATE_DIR)

# middleware app
app.add_middleware(SessionMiddleware,secret_key="super-secret-key-123456")


# =============== Login Page Redirect ===============
@app.get("/login")
def login_page(request:Request):
    return template.TemplateResponse("login.html",{"request":request})


# ============== Admin Login ==================
@app.post("/login")
async def login(request:Request):
    form=await request.form()
    username=form.get("username")
    password=form.get("password")

    if username=="admin" and password=="1234":
        request.session["user"]=username
        return RedirectResponse(url="/",status_code=302)
    
    else:
        return template.TemplateResponse("login.html",{"request":request,"error":"invalid credentials"})
    

# ============== Admin Logout ==================
@app.post("/logout")
def logout(request:Request):
    request.session.clear()
    return {"status":"Logged out"}

# ============== Admin Authorized function ==================
def is_authorized(request:Request):
    return request.session.get("user")

# show dashbord home page
@app.get("/")
def home(request:Request):
    if not is_authorized(request):
        return RedirectResponse("/login",status_code=302)
    else:
        return template.TemplateResponse("home.html",{"request":request})

# show alerts page on dashbord
@app.get("/alerts")
def alerts(request:Request):
    if not is_authorized(request):
        return RedirectResponse("/login",status_code=302)
    else:
        return template.TemplateResponse("alerts.html",{"request":request})

# camera stream stop through dashbord stop button
@app.post("/stop")
def stoped():
    stop()
    return {"status":"Camera Off"}

# camera stream start through dashbord start button
@app.post("/start")
def started():
    start()
    return {"status":"Camera On"}

# show contineous streaming on dashbord
@app.get("/video")
def video(request:Request):
    if not is_authorized(request):
        return RedirectResponse("/login",status_code=302)
    else:
        return StreamingResponse(generate_frames(),media_type="multipart/x-mixed-replace;boundary=frame")

# return events to show on dashbord
@app.get("/events")
def get_events(request:Request):
    if not is_authorized(request):
        return RedirectResponse("/login",status_code=302)
    else:
        return eventsmanager.get_event()