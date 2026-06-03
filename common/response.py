from pydantic import BaseModel

class Res(BaseModel):
    code:int
    msg:str
    data:dict|None=None

def success(data=None,msg="ok")->Res:
    return Res(code=200,msg=msg,data=data)

def fail(code=400,msg="fail")->Res:
    return Res(code=code,msg=msg)