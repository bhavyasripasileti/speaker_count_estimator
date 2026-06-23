from pyannote.audio import Pipeline
import json

HF_TOKEN = "YOUR_HUGGINGFACE_TOKEN"

pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-3.1",
    use_auth_token=HF_TOKEN
)

diarization = pipeline("data/sample-speech-1m.wav")

print("\nRAW DIARIZATION OUTPUT:")
print(diarization)

speakers = set()

print("\nDetected Segments:\n")

for turn, _, speaker in diarization.itertracks(yield_label=True):
    print(
        f"{speaker}: "
        f"{turn.start:.2f}s -> {turn.end:.2f}s"
    )

    speakers.add(speaker)

result = {
    "speaker_count": len(speakers)
}

print("\nFinal Result:")
print(result)

with open("output/result.json", "w") as f:
    json.dump(result, f, indent=4)