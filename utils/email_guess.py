import re

COMMON_PATTERNS = [
    "{first}.{last}",
    "{first_initial}{last}",
    "{first}{last_initial}",
    "{first}{last}",
    "{first}_{last}",
]

HONORIFICS = ["dr", "dr.", "prof", "prof.", "mr", "mr.", "mrs", "mrs.", "ms", "ms."]

def clean_name(full_name: str):
    """Clean name by removing honorifics and punctuation."""
    if not full_name:
        return ("", "")

    # Lowercase + split
    parts = full_name.lower().replace(".", "").split()

    # Remove prefixes like dr, prof, mr, etc.
    parts = [p for p in parts if p not in HONORIFICS]

    if len(parts) == 0:
        return ("", "")

    first = parts[0]
    last = parts[-1] if len(parts) > 1 else ""

    return (first, last)

def sanitize_local(local: str):
    """Remove invalid patterns like double dots, double underscores, leading/trailing punctuation."""
    # Replace multiple dots/underscores
    local = re.sub(r'\.\.+', '.', local)
    local = re.sub(r'__+', '_', local)

    # Remove leftover double punctuation like "._" or "_."
    local = local.replace("._", ".")
    local = local.replace("_.", "_")

    # Strip leading/trailing dots or underscores
    local = local.strip('._')

    return local

def guess_emails(full_name: str, company: str, domain: str = None, limit=5):
    first, last = clean_name(full_name)

    # Guess domain
    if not domain and company:
        domain = company.replace(" ", "").lower() + ".com"

    domain = domain or "example.com"

    guesses = []

    for patt in COMMON_PATTERNS:
        local = patt.format(
            first=first,
            last=last,
            first_initial=first[0] if first else "",
            last_initial=last[0] if last else "",
        )

        local = sanitize_local(local)
        guesses.append(f"{local}@{domain}")

        if len(guesses) >= limit:
            break

    return guesses
