# Seedance 2.6 Spicy API: Python Client for Uncensored, High-Intensity AI Video

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Python examples for the **Seedance 2.6 Spicy API** on [Muapi](https://muapi.ai): the high-intensity tier of ByteDance's Seedance 2.6, with bolder contrast, stronger motion and more dramatic scenes. Generate video from text, an image, or reference images, clips and audio through one async REST API and one key.

- Landing page: [muapi.ai/seedance-2.6-spicy](https://muapi.ai/seedance-2.6-spicy)
- Standard tier: [muapi.ai/seedance-2.6](https://muapi.ai/seedance-2.6) and the [Seedance-2.6-API](https://github.com/Anil-matcha/Seedance-2.6-API) guide
- API keys: [muapi.ai/access-keys](https://muapi.ai/access-keys)
- Video walkthrough: [Seedance 2.6 Uncensored (Spicy) API on YouTube](https://www.youtube.com/watch?v=jqd8jUWk-9w)

> **Content policy notice**: Spicy is a higher-intensity tier, not an anything-goes endpoint. Output must still comply with Muapi's terms and applicable law. Do not generate content involving minors, non-consensual imagery, or other prohibited material.

## What is Seedance 2.6 Spicy?

Spicy is Muapi's name for the high-intensity sibling of a standard endpoint: the same Seedance 2.6 family and the same request shape, tuned for bolder contrast, stronger motion and more dramatic scenes. Reported Seedance 2.6 highlights include single takes of up to 45 seconds, up to 70 reference inputs, and one character kept consistent across live action, anime or clay.

## Related Projects

- [Seedance-2.6-API](https://github.com/Anil-matcha/Seedance-2.6-API): standard-tier Seedance 2.6 guide and examples.
- [seedance-2.6-mcp](https://github.com/Anil-matcha/seedance-2.6-mcp): MCP server for Seedance 2.6.
- [seedance-2.6-comfyui](https://github.com/Anil-matcha/seedance-2.6-comfyui): ComfyUI nodes for Seedance 2.6.
- [n8n-nodes-seedance26](https://github.com/Anil-matcha/n8n-nodes-seedance26): n8n nodes for Seedance 2.6.
- [Seedance-2.5-Spicy-API](https://github.com/Anil-matcha/Seedance-2.5-Spicy-API): Spicy tier for Seedance 2.5.
- [Seedance-3-API](https://github.com/Anil-matcha/Seedance-3-API): Seedance 3 API guide.
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI): free, open-source studio; add your Muapi key.

## Quick start

```bash
git clone https://github.com/Anil-matcha/Seedance-2.6-Spicy-API.git
cd Seedance-2.6-Spicy-API
pip install -r requirements.txt
echo "MUAPI_API_KEY=your_key" > .env
```

```python
from seedance_2_6_spicy_api import Seedance26SpicyAPI

api = Seedance26SpicyAPI()
job = api.text_to_video(
    "One continuous tracking shot through a neon night market, a courier in a spacesuit weaving through the crowd",
    resolution="1080p", duration=5, aspect_ratio="16:9",
)
result = api.wait_for_completion(job["request_id"])
print(result["outputs"][0])
```

## Endpoints

All requests are `POST https://api.muapi.ai/api/v1/<endpoint>` with header `x-api-key: YOUR_API_KEY`. They return a `request_id`; poll `GET /api/v1/predictions/{request_id}/result` or pass a `webhook_url`.

| Mode | Endpoint | Key fields |
|---|---|---|
| Text to video | `seedance-2.6-spicy-text-to-video` | `prompt`, `resolution`, `duration`, `aspect_ratio` |
| Image to video | `seedance-2.6-spicy-image-to-video` | `prompt`, `image_url`, `resolution`, `duration`, `aspect_ratio` |
| Reference to video | `seedance-2.6-spicy-reference-to-video` | `prompt`, `images_list`, `videos_list`, `audios_list`, `resolution`, `duration`, `aspect_ratio` |

```bash
curl -X POST https://api.muapi.ai/api/v1/seedance-2.6-spicy-text-to-video \
  -H "x-api-key: YOUR_API_KEY" -H "Content-Type: application/json" \
  -d '{"prompt":"A cinematic tracking shot through a rain-lit city at dusk","resolution":"1080p","duration":5,"aspect_ratio":"16:9"}'
# {"request_id":"..."}

curl https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result -H "x-api-key: YOUR_API_KEY"
```

Check the [Muapi docs](https://muapi.ai/docs) and the landing page for the current parameter limits and pricing; hosted generation is billed per second of video.

## Image to video and references

```python
api.image_to_video("Slow push-in, hair moving in the wind", image_url="https://example.com/photo.jpg")
api.reference_to_video("The same character walks through a market", images_list=["https://example.com/char.png"])
```

## License

MIT
