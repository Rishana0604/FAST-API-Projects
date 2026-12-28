from fastapi import FastAPI, Request, Form

from fastapi.templating import Jinja2Templates

app=FastAPI()

templates=Jinja2Templates(directory="templates")

@app.get("/home")
def home(req:Request):

    return templates.TemplateResponse(request=req,name="index.html")


@app.get("/student_details")
def studentdetails(req:Request):
    name="Rishana"
    Job="AI Engineer"
    place="United Kingdom"

    return templates.TemplateResponse(request=req,name="details.html",
    context={"name":name,"Job":Job,"place":place})

@app.get("/student_list")
def studentlist(req:Request):
    student_list=[{"name":"Aswanth","age":26},
                  {"name":"swetha","age":22},
                  {"name":"Rishana","age":30}]

    return templates.TemplateResponse(request=req,name="studentlist.html",context={"students":student_list})


@app.get("/student_eligibility")
def studentselection(req:Request):
    student_list=[{"name":"Aswanth","age":26},
                  {"name":"swetha","age":22},
                  {"name":"Rishana","age":30}]
    return templates.TemplateResponse(request=req,name="studenteligibility.html",context={"students":student_list})

@app.get("/register_form")
def register_form(req:Request):
    return templates.TemplateResponse(request=req,name="form1.html",context={})

#@app.post("/register")
#def register(name: str = Form() , age: int = Form() , email: str = Form()):

    return {"name":name,"age":age,"email":email}

@app.post("/register")
def register(req:Request,name: str = Form() , age: int = Form() , email: str = Form()):

    return templates.TemplateResponse(request=req,name='result.html',context= {"name":name,"age":age,"email":email})