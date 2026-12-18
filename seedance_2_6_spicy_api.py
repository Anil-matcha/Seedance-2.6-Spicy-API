"""Python client for the Seedance 2.6 Spicy API on Muapi (https://muapi.ai/seedance-2.6-spicy)."""
import os
import time

import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:  # python-dotenv is optional
    pass

BASE_URL = "https://api.muapi.ai/api/v1"


class Seedance26SpicyAPI:
    """Text, image, first/last frame, reference, edit and extend with Seedance 2.6 Spicy, the high-intensity tier (relaxed moderation)."""

    def __init__(self, api_key=None, base_url=BASE_URL):
        self.api_key = api_key or os.getenv("MUAPI_API_KEY")
        if not self.api_key:
            raise ValueError("Set MUAPI_API_KEY (get a key at https://muapi.ai/access-keys)")
        self.base_url = base_url.rstrip("/")
        self.headers = {"Content-Type": "application/json", "x-api-key": self.api_key}

    def _post(self, endpoint, payload):
        r = requests.post(f"{self.base_url}/{endpoint}", json=payload, headers=self.headers, timeout=60)
        r.raise_for_status()
        return r.json()

    def text_to_video(self, prompt, resolution="720p", duration=5, aspect_ratio="16:9", **extra):
        payload = {"prompt": prompt, "resolution": resolution, "duration": duration,
                   "aspect_ratio": aspect_ratio, **extra}
        return self._post("seedance-2.6-spicy-text-to-video", payload)

    def image_to_video(self, prompt, image_url, resolution="720p", duration=5, **extra):
        # Output follows the image's aspect ratio.
        payload = {"prompt": prompt, "image_url": image_url, "resolution": resolution,
                   "duration": duration, **extra}
        return self._post("seedance-2.6-spicy-image-to-video", payload)

    def first_last_frame(self, prompt, first_frame, last_frame, resolution="720p", duration=5, **extra):
        payload = {"prompt": prompt, "images_list": [first_frame, last_frame],
                   "resolution": resolution, "duration": duration, **extra}
        return self._post("seedance-2.6-spicy-first-last-frame", payload)

    def reference_to_video(self, prompt, images_list=None, videos_list=None, audios_list=None,
                           resolution="720p", duration=5, aspect_ratio="16:9", **extra):
        # Provide at least one reference. Refer to assets in the prompt as @Image1, @Video1, @Audio1.
        payload = {"prompt": prompt, "images_list": images_list or [], "videos_list": videos_list or [],
                   "audios_list": audios_list or [], "resolution": resolution, "duration": duration,
                   "aspect_ratio": aspect_ratio, **extra}
        return self._post("seedance-2.6-spicy-reference-to-video", payload)

    def video_edit(self, prompt, video_url, images_list=None, audios_list=None, resolution="720p", **extra):
        # The output keeps the source clip's length, so there is no duration field.
        payload = {"prompt": prompt, "video_url": video_url, "images_list": images_list or [],
                   "audios_list": audios_list or [], "resolution": resolution, **extra}
        return self._post("seedance-2.6-spicy-video-edit", payload)

    def video_extend(self, prompt, video_url, resolution="720p", duration=5, **extra):
        # `duration` is the length of the new footage (4-30 seconds).
        payload = {"prompt": prompt, "video_url": video_url, "resolution": resolution,
                   "duration": duration, **extra}
        return self._post("seedance-2.6-spicy-video-extend", payload)

    def get_result(self, request_id):
        r = requests.get(f"{self.base_url}/predictions/{request_id}/result", headers=self.headers, timeout=60)
        r.raise_for_status()
        return r.json()

    def wait_for_completion(self, request_id, poll_interval=5, timeout=900):
        deadline = time.time() + timeout
        while time.time() < deadline:
            result = self.get_result(request_id)
            status = result.get("status")
            if status == "completed":
                return result
            if status in ("failed", "cancelled"):
                raise RuntimeError(f"Request {request_id} {status}: {result}")
            time.sleep(poll_interval)
        raise TimeoutError(f"Request {request_id} did not finish in {timeout}s")


if __name__ == "__main__":
    api = Seedance26SpicyAPI()
    job = api.text_to_video("One continuous tracking shot through a neon night market, a courier in a spacesuit weaving through the crowd")
    print("request_id:", job["request_id"])
    print("video:", api.wait_for_completion(job["request_id"])["outputs"][0])
