import asyncio
from pathlib import Path
import json
import edge_tts
async def main():
    folder = Path("giong-doc")
    folder.mkdir(exist_ok=True)
    for i, (start, end, line) in enumerate(json.loads(Path("doc-loi/loi.json").read_text())):
        target=folder/f"{i:02}.mp3"
        for attempt in range(3):
            try:
                speech = edge_tts.Communicate(line, "vi-VN-HoaiMyNeural", rate="+2%")
                await speech.save(str(target))
                assert target.stat().st_size > 4000
                print(i, target.stat().st_size, flush=True)
                break
            except Exception:
                if attempt==2: raise
                await asyncio.sleep(3)
asyncio.run(main())
