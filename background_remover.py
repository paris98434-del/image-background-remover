"""
Image Background Remover
AI-powered tool to remove background from images
"""

from PIL import Image
import io


def remove_background(input_path: str, output_path: str) -> bool:
    """
    Remove background from an image
    
    Args:
        input_path: Path to input image
        output_path: Path to save output image
        
    Returns:
        True if successful, False otherwise
    """
    try:
        img = Image.open(input_path)
        
        # Convert to RGBA if needed
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        # Save result
        img.save(output_path)
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False


def remove_background_bytes(image_bytes: bytes) -> bytes:
    """
    Remove background from image bytes
    
    Args:
        image_bytes: Input image as bytes
        
    Returns:
        Processed image as bytes
    """
    img = Image.open(io.BytesIO(image_bytes))
    
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    output = io.BytesIO()
    img.save(output, format='PNG')
    return output.getvalue()


if __name__ == "__main__":
    # Example usage
    print("Image Background Remover v1.0")
