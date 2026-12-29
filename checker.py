import re

STOP_WORDS = set('a an the is are was were be been to of in on for and or by with within can may will must you your we our it this that from'.split())


def keywords(text):
    """Extract unique meaningful words, ignoring case and common words."""
    return set(re.findall(r'[a-z]+', text.lower())) - STOP_WORDS


def numbers(text):
    """Extract numeric values written as digits."""
    return set(re.findall(r'\d+(?:\.\d+)?', text))


def check_claims(reference, answer):
    reference_words = keywords(reference)
    reference_numbers = numbers(reference)
    claims = re.split(r'(?<=[.!?])\s+|\n+', answer.strip())
    results = []

    for claim in claims:
        claim = claim.strip()
        if not claim:
            continue
        words = keywords(claim)
        overlap = len(words & reference_words) / len(words) if words else 0
        missing_numbers = numbers(claim) - reference_numbers

        if overlap < 0.4:
            verdict = 'Unsupported'
        elif overlap < 0.8 or missing_numbers:
            verdict = 'Partial'
        else:
            verdict = 'Supported'

        results.append({'claim': claim, 'verdict': verdict,
                        'overlap': round(overlap, 2),
                        'missing_numbers': sorted(missing_numbers)})
    return results
