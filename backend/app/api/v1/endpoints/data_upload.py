# Create a POST endpoint that:
# 1. Accepts an uploaded file using FastAPI's UploadFile.
# 2. Accepts only .xlsx, .xls, and .csv.
# 3. Returns HTTP 400 for unsupported file extensions.
# 4. Returns the filename and content type for accepted files.
# 5. Does not permanently save the file yet.

from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from pydantic import BaseModel


router = APIRouter()

ALLOWED_EXTENSIONS = {".xlsx", ".xls", ".csv"}


class FileUploadResponse(BaseModel):
    filename: str
    content_type: str | None
    message: str


@router.post(
    "/upload",
    response_model=FileUploadResponse,
    status_code=status.HTTP_200_OK,
)
async def upload_file(
    file: UploadFile = File(...)
) -> FileUploadResponse:

    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file must have a valid filename.",
        )

    file_ext = Path(file.filename).suffix.lower()

    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Unsupported file extension '{file_ext}'. "
                f"Allowed extensions: {', '.join(sorted(ALLOWED_EXTENSIONS))}"
            ),
        )

    return FileUploadResponse(
        filename=file.filename,
        content_type=file.content_type,
        message="File uploaded successfully",
    )
