# OCR Text Extraction API

A simple Flask API to extract text from PDF and image files using Tesseract OCR and PyMuPDF.

## Routes

### 1. Health Check

**GET** `/status`

- Returns:  
  ```json
  { "status": "working" }
  ```

### 2. Extract Text

**POST** `/extract-text`

- Accepts:  
  - `multipart/form-data`  
  - File under the key `file` (PDF or image formats: jpg, jpeg, png, bmp, tiff, gif)
- Returns:  
  ```json
  { "text": "extracted text" }
  ```

## Usage with n8n

To use this API in n8n with the HTTP Request node:

1. **Enable Send Body** in the HTTP Request node.
2. Set **Body Content Type** to `Form Data`.
3. Add a parameter:
   - **Type:** `n8n Binary File`
   - **Name:** `file`
   - **Input Data Field Name:** Use your attachment field name (e.g., `data` or `attachment`).
4. Set the **URL** to:  
   `http://<your-server>:5000/extract-text`
5. Send your binary file as the attachment.

The API will respond with a JSON object containing the extracted text.

