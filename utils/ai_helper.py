from dotenv import load_dotenv
from google import genai
import PIL.Image, json, os

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_bill(image_path):

    image = PIL.Image.open(image_path)

    prompt = """
    Extract all purchased items and their prices from this receipt/bill image.

    If this is NOT a receipt or bill, return: {"error": "Not a valid bill or receipt."}

    Otherwise return ONLY valid JSON in this format:

    {
      "items": [
        {
          "name": "Item Name",
          "price": 100
        }
      ],
      "total": 500
    }

    Do not include markdown. Do not include explanations. Return only the JSON object.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=[image, prompt]
        )

        raw = response.text.strip()
        clean = raw.replace("```json", "").replace("```", "").strip()

        data = json.loads(clean)
        return data

    except json.JSONDecodeError as e:
        # Log the raw response so you can debug what Gemini actually returned
        print(f"[JSON ERROR] Could not parse response: {e}")
        print(f"[RAW RESPONSE] {raw if 'raw' in locals() else 'No response captured'}")
        return {"error": "Could not read the bill. Please try a clearer image."}

    except Exception as e:
      print(f"[API ERROR] {type(e).__name__}: {e}")
      error_msg = str(e)
      
      if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
          return {"error": "Daily request limit reached. Please try again tomorrow or upgrade your Google AI plan."}
      elif "404" in error_msg or "NOT_FOUND" in error_msg:
          return {"error": "AI model unavailable. Please contact support."}
      elif "503" in error_msg or "UNAVAILABLE" in error_msg:
          return {"error": "AI service is busy right now. Please wait a moment and try again."}
      