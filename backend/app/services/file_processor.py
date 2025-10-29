# ============================================================================
# app/services/file_processor.py - File Processing
# ============================================================================

"""
File processor for handling various file types
"""

import pandas as pd
from io import BytesIO
from typing import Dict, Any
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


class FileProcessor:
    """Process uploaded files"""
    
    async def process(self, file) -> Dict[str, Any]:
        """Process uploaded file based on type"""
        
        filename = file.filename
        content_type = file.content_type
        
        logger.info(f"📄 Processing file: {filename} ({content_type})")
        
        # Read file content
        content = await file.read()
        
        # Process based on type
        if content_type == "text/csv" or filename.endswith(".csv"):
            return await self._process_csv(content, filename)
        
        elif content_type in [
            "application/vnd.ms-excel",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        ] or filename.endswith((".xlsx", ".xls")):
            return await self._process_excel(content, filename)
        
        elif content_type == "application/pdf" or filename.endswith(".pdf"):
            return await self._process_pdf(content, filename)
        
        else:
            return {
                "filename": filename,
                "type": content_type,
                "summary": "File uploaded successfully",
                "size": len(content)
            }
    
    async def _process_csv(self, content: bytes, filename: str) -> Dict[str, Any]:
        """Process CSV file"""
        try:
            df = pd.read_csv(BytesIO(content))
            
            return {
                "filename": filename,
                "type": "csv",
                "rows": len(df),
                "columns": list(df.columns),
                "column_count": len(df.columns),
                "summary": df.describe().to_dict() if len(df) > 0 else {},
                "sample_data": df.head(5).to_dict('records'),
                "data_types": df.dtypes.astype(str).to_dict()
            }
        except Exception as e:
            logger.error(f"❌ CSV processing error: {str(e)}")
            return {"error": str(e), "filename": filename}
    
    async def _process_excel(self, content: bytes, filename: str) -> Dict[str, Any]:
        """Process Excel file"""
        try:
            df = pd.read_excel(BytesIO(content))
            
            return {
                "filename": filename,
                "type": "excel",
                "rows": len(df),
                "columns": list(df.columns),
                "column_count": len(df.columns),
                "summary": df.describe().to_dict() if len(df) > 0 else {},
                "sample_data": df.head(5).to_dict('records'),
                "data_types": df.dtypes.astype(str).to_dict()
            }
        except Exception as e:
            logger.error(f"❌ Excel processing error: {str(e)}")
            return {"error": str(e), "filename": filename}
    
    async def _process_pdf(self, content: bytes, filename: str) -> Dict[str, Any]:
        """Process PDF file"""
        try:
            # Simple PDF processing (you can enhance with PyPDF2)
            return {
                "filename": filename,
                "type": "pdf",
                "size": len(content),
                "summary": "PDF file uploaded successfully. Content extraction available."
            }
        except Exception as e:
            logger.error(f"❌ PDF processing error: {str(e)}")
            return {"error": str(e), "filename": filename}
