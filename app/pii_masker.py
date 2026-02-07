import re
import hashlib
from typing import Optional

# '_' => if this sign is used before the function then that function is private

class PIIMasker:
    def __init__(self, request_id: str):
        self.request_id = request_id
        self.mapping = {}

    def _stable_hash(self, value: str) -> str:
        """
            Deterministic hash per request (same input -> same mask)
            
            1. hashlib is a package for cryptography
            2. sha256() is algorithmic function to hide the data
            3. key value must be in bytes not in strings, this is why we use key.encode()
            4. hashlib.sha256(key.encode()) => this will return the hash object with the methods
            5. hexdigit() will convert the binary data value of hash into hexadigit for data hiding
        """
        key = f"{self.request_id}:{value}"
        return hashlib.sha256(key.encode()).hexdigest()[:6]

    def _mask(self, value: str, label: str) -> str:
        if value not in self.mapping:
            token = f"[{label}_{self._stable_hash(value)}]"
            self.mapping[value] = token
        return self.mapping[value]

    def mask(self, text: Optional[str]) -> str:
        """
            1. re.sub(regex, replacement, original_string)
            2. m is the object
            3. m.group() give the founded match regex string inside original string
            4. if their are multiple email that follows same regex then both will be done one -> after another 
        """
        if not text:
            return ""

        # EMAIL
        text = re.sub(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
            lambda m: self._mask(m.group(), "EMAIL"),
            text,
        )

        # PHONE (handled BEFORE generic numbers)
        text = re.sub(
            r"\b(?:\+?\d{1,3})?\d{10}\b",
            lambda m: self._mask(m.group(), "PHONE"),
            text,
        )

        # IDs (numbers 6–9 digits, excludes phones)
        text = re.sub(
            r"\b\d{6,9}\b",
            lambda m: self._mask(m.group(), "ID"),
            text,
        )

        # SIMPLE NAME MASKING (capitalized words heuristic)
        text = re.sub(
            r"\b[A-Z][a-z]{2,}\b",
            lambda m: self._mask(m.group(), "NAME"),
            text,
        )

        return text


#This is Completed for Study