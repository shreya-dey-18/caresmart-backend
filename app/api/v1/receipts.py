from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.models.schemas import ReceiptAnalysisResponse
from app.services.ml_ocr import ReceiptProcessorService

router = APIRouter(prefix="/receipts", tags=["Receipt Processing"])

@router.post(
    "/analyze", 
    response_model=ReceiptAnalysisResponse,
    status_code=status.HTTP_200_OK,
    summary="Upload receipt image/PDF for HSA extraction and pattern recognition"
)
async def analyze_receipt(file: UploadFile = File(...)):
    # Validate file type
    allowed_types = ["image/jpeg", "image/png", "application/pdf"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file format. Upload JPG, PNG, or PDF."
        )

    file_bytes = await file.read()
    
    # Process through ML service
    result = await ReceiptProcessorService.process_receipt_file(
        file_bytes=file_bytes, 
        filename=file.filename
    )
    
    return result