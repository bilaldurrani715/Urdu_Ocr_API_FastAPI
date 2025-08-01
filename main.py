import io
import os
import pytesseract
from PIL import Image
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

# Create a FastAPI application instance
app = FastAPI(title="Urdu OCR API")

# Define the response model for the API
class OCRResult(BaseModel):
    result: str

@app.post("/ocr/urdu/", response_model=OCRResult)
async def ocr_urdu(file: UploadFile = File(...)):
    """
    Performs OCR on an uploaded image file using the Urdu language model.
    """
    print(f"Received file: {file.filename}, Content-Type: {file.content_type}")

    # Check if the file is an image
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload an image file."
        )

    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Perform OCR using the 'nawadiraat_urdu' language model
        text = pytesseract.image_to_string(
            image, 
            lang='nawadiraat_urdu', 
            config='--psm 6'
        )

        print(f"Raw OCR output: '{text}'")

        return JSONResponse(content={"result": text.strip()})

    except Exception as e:
        print(f"An error occurred: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {e}"
        )

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
