# Create PR 3: Update Stack Footer
import subprocess, json, urllib.request

token = subprocess.run(["gh", "auth", "token", "--user", "CharlesDupee"], capture_output=True, text=True).stdout.strip()

payload = json.dumps({
    "title": "update(ai-lab): reflect DSv4 Flash as primary in Current Stack footer",
    "head": "update-stack-footer",
    "base": "main",
    "body": (
        "Updates the 'Current Stack' footer in the AI Lab section to reflect "
        "the actual model hierarchy:\n\n"
        "- DeepSeek V4 Flash listed first (production primary)\n"
        "- Qwen3.5-122B moved to second (rotation)\n"
        "- Parakeet TDT and mini-thinking router kept as-is"
    )
})

req = urllib.request.Request(
    "https://api.github.com/repos/CharlesDupee/CharlesDupee.github.io/pulls",
    data=payload.encode(),
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
    },
    method="POST"
)

with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())
    print("PR 3:", result["html_url"])
