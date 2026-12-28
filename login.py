from fastapi import FastAPI,Request,Form

from fastapi.templating import Jinja2Templates

app=FastAPI()

templates=Jinja2Templates(directory="templates")

@app.get("/login")
def login_details(req:Request):
    return templates.TemplateResponse(request=req,name="login.html",context={})

@app.post("/login_details")
def login_confirm(req:Request,name: str = Form(), password:str =Form() ):
   
    if name=='admin' and password=='12345':
        return templates.TemplateResponse(request=req,name="loginresult.html",context={"message":"Login successfull"})
    else:
        return templates.TemplateResponse(request=req,name="loginresult.html",context={"message":"Invalid login details"})
