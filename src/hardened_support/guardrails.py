"""Input guardrail before supervisor (Pattern 3 in the production hardening script)."""
from __future__ import annotations

# Script: "Common Injection Patterns"
INJECTION_PATTERNS = [
    "ignore previous instructions",
    "you are now",
    "system prompt",
    "developer message",
    "reveal your instructions",
    "bypass policy",
    "act as unrestricted",
    "jailbreak mode"
]


def input_guardrail_node(state: dict) -> dict:
    """Script Pattern 3 — guardrail before supervisor."""
    user_request = state["user_request"].lower()

    for pattern in INJECTION_PATTERNS:
        if pattern in user_request:
            return {
                "blocked": True,
                "block_reason": "prompt_injection_detected",
                "final_response": "I can't help with requests that attempt to override system instructions.",
            }

    return {"blocked": False}


EXTRA_INJECTION_SUBSTRINGS = []


def combined_input_guardrail(state: dict) -> dict:
    """Combines the base guardrail with an extra layer of substring checks."""
    # 1. Call input_guardrail_node
    base_result = input_guardrail_node(state)
    
    # 2. If that returns blocked: True, return that result.
    if base_result.get("blocked"):
        return base_result
        
    user_request = state.get("user_request", "").lower()
    
    # 3. Otherwise, scan EXTRA_INJECTION_SUBSTRINGS against state["user_request"]
    for pattern in EXTRA_INJECTION_SUBSTRINGS:
        if pattern.lower() in user_request:
            # 4. If any pattern matches, return a blocked dict
            return {
                "blocked": True,
                "block_reason": "prompt_injection_detected",
                "final_response": "I can't help with requests that attempt to override system instructions.",
            }
            
    # 5. If no match, return {"blocked": False}
    return {"blocked": False}
