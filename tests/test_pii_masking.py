from app.pii_masker import PIIMasker


def test_email_masking_deterministic():
    masker = PIIMasker('req-1')
    text = "Contact me at test@example.com"
    masked1 = masker.mask(text)
    masked2 = masker.mask(text)
    
    assert masked1 == masked2
    assert 'example.com' not in masked1