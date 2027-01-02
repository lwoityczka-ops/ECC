"""Cache a content-addressed identity, not raw prompts or reference material."""
import hashlib, json, re
from observability.redactor import detect
def cache_key(prompt,seed,reference_hashes=(),*,approved_non_sensitive=False):
    if not approved_non_sensitive or detect(prompt):
        raise ValueError("cache blocked for unapproved or possibly sensitive content")
    if isinstance(seed,bool) or not isinstance(seed,int):
        raise ValueError("integer seed required")
    if not all(isinstance(h,str) and re.fullmatch(r"[0-9a-f]{64}",h) for h in reference_hashes):
        raise ValueError("reference digests only")
    data=json.dumps([prompt,seed,sorted(reference_hashes)],ensure_ascii=False,separators=(",",":"))
    return hashlib.sha256(data.encode()).hexdigest()
