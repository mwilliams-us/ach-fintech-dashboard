from fastapi import APIRouter

router = APIRouter()

@router.get("/files")
async def read_files():
    return [{"file": "File_1"}, {"file": "File_2"}]