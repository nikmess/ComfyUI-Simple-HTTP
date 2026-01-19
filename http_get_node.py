import requests

class HTTPSGetRequestNode:
    """
    A ComfyUI node that sends a HTTPS GET request.
    It passes through an image to ensure it executes at the end of a workflow.
    """
    
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "url": ("STRING", {
                    "multiline": False, 
                    "default": "https://example.com/webhook?msg="
                }),
                "text_to_append": ("STRING", {
                    "multiline": False, 
                    "default": "Done"
                }),
            },
            "optional": {
                # We use an optional input to force execution order.
                # Connect your final image here to ensure this runs last.
                "trigger_image": ("IMAGE",), 
            }
        }

    RETURN_TYPES = ("IMAGE", "STRING",)
    RETURN_NAMES = ("pass_through_image", "server_response")
    FUNCTION = "send_request"
    CATEGORY = "Network"

    def send_request(self, url, text_to_append, trigger_image=None):
        # 1. Construct the Full URL
        full_url = f"{url}{text_to_append}"
        server_response = ""

        print(f"🚀 [HTTPS GET] Sending request to: {full_url}")

        # 2. Execute the Request
        try:
            # Setting a timeout so ComfyUI doesn't hang forever if the server is down
            response = requests.get(full_url, timeout=10)
            
            server_response = f"Status: {response.status_code} | Body: {response.text}"
            
            if response.status_code == 200:
                print(f"✅ [HTTPS GET] Success")
            else:
                print(f"⚠️ [HTTPS GET] Server returned status: {response.status_code}")

        except Exception as e:
            server_response = f"Error: {str(e)}"
            print(f"❌ [HTTPS GET] Request Failed: {e}")

        # 3. Return the inputs to keep workflow alive (Pass-through)
        return (trigger_image, server_response)

# Node Export Mappings
NODE_CLASS_MAPPINGS = {
    "HTTPSGetRequestNode": HTTPSGetRequestNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "HTTPSGetRequestNode": "HTTPS GET Notification"
}