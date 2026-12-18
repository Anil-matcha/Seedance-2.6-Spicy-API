# Seedance 2.6 Spicy API: Python Client for High-Intensity AI Video

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Python examples for the **Seedance 2.6 Spicy API** on [Muapi](https://muapi.ai): the high-intensity tier of ByteDance's Seedance 2.6, with relaxed content moderation, bolder contrast, stronger motion and more dramatic scenes. Six endpoints cover text-to-video, image-to-video, first and last frame, reference-to-video, video edit and video extend at 720p, 1080p and 4K, with 4–30 second clips and native audio, through one async REST API and one key.

- Landing page: [muapi.ai/seedance-2.6-spicy](https://muapi.ai/seedance-2.6-spicy)
- Standard tier: [muapi.ai/seedance-2.6](https://muapi.ai/seedance-2.6) and the [Seedance-2.6-API](https://github.com/Anil-matcha/Seedance-2.6-API) guide
- API keys: [muapi.ai/access-keys](https://muapi.ai/access-keys)

> **Content policy notice**: Spicy is a higher-intensity tier, not an anything-goes endpoint. Output must still comply with Muapi's terms and applicable law. Do not generate content involving minors, non-consensual imagery, or other prohibited material.

## What is Seedance 2.6 Spicy?

Spicy is Muapi's name for the high-intensity sibling of a standard endpoint: the same Seedance 2.6 family and the same request shape, with relaxed content moderation, tuned for bolder contrast, stronger motion and more dramatic scenes. Output is 4–30 seconds at 720p, 1080p or 4K with native synchronized audio.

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
| Image to video | `seedance-2.6-spicy-image-to-video` | `prompt`, `image_url`, `resolution`, `duration` |
| First & last frame | `seedance-2.6-spicy-first-last-frame` | `prompt`, `images_list` (`[first, last]`), `resolution`, `duration` |
| Reference to video | `seedance-2.6-spicy-reference-to-video` | `prompt`, `images_list` (≤10), `videos_list` (≤5), `audios_list` (≤5), `resolution`, `duration`, `aspect_ratio` |
| Video edit | `seedance-2.6-spicy-video-edit` | `prompt`, `video_url`, `images_list`, `audios_list`, `resolution` (output keeps the source length) |
| Video extend | `seedance-2.6-spicy-video-extend` | `prompt`, `video_url`, `resolution`, `duration` (length of the new footage) |

Common fields: `resolution` is `720p` (default), `1080p` or `4k`; `duration` is 4–30 seconds; `generate_audio` (default `true`) and `seed` are optional. In reference prompts, refer to assets as `@Image1`, `@Video1`, `@Audio1`.

```bash
curl -X POST https://api.muapi.ai/api/v1/seedance-2.6-spicy-text-to-video \
  -H "x-api-key: YOUR_API_KEY" -H "Content-Type: application/json" \
  -d '{"prompt":"A cinematic tracking shot through a rain-lit city at dusk","resolution":"1080p","duration":5,"aspect_ratio":"16:9"}'
# {"request_id":"..."}

curl https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result -H "x-api-key: YOUR_API_KEY"
```

## Pricing

Billed per second of video, Spicy is priced 15% above the standard [Seedance 2.6](https://muapi.ai/seedance-2.6) list price. The standard tier's 5% discount does not apply to Spicy; the rates below are final.

| Resolution | Without reference video | With reference / source video |
|---|---|---|
| 720p | $0.437 / s | $0.2645 / s |
| 1080p | $1.0925 / s | $0.66125 / s |
| 4K | $1.748 / s | $1.058 / s |

With reference or source video (reference-to-video with `videos_list`, video edit, video extend), the lower rate applies to both the billed reference footage and the output. Each reference clip counts at least 2 seconds, the clips are summed and rounded up (capped at 30 seconds), and billed input is at least two thirds of the output duration. Reference images and audio add no charge. A 5-second 720p clip costs $2.185.

## More examples

```python
api.image_to_video("Slow push-in, hair moving in the wind", image_url="https://example.com/photo.jpg")
api.first_last_frame("Smooth transition from day to night", "https://example.com/day.jpg", "https://example.com/night.jpg")
api.reference_to_video("@Image1 walks through a market", images_list=["https://example.com/char.png"])
api.video_edit("Change the scene to golden hour", video_url="https://example.com/clip.mp4")
api.video_extend("Continue the shot as the camera pulls back", video_url="https://example.com/clip.mp4", duration=8)
```

## License

MIT
