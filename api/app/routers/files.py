from fastapi import APIRouter, Request, status

router = APIRouter()

@router.get("/files")
async def read_files():
    return [{"file": "File_1"}, {"file": "File_2"}]

@router.post("/files", status_code=status.HTTP_201_CREATED)
async def create_file(request: Request):
    return {"file": "File_3"}