"""
Vulnerability patterns module for the Smart Contract Vulnerability Scanner.

This module defines patterns and rules for detecting common Solidity smart contract vulnerabilities.
"""

import re
from typing import List, Dict, Tuple

class VulnerabilityPattern:
    """Represents a vulnerability pattern with its detection rules."""
    
    def __init__(self, name: str, severity: str, pattern: str, description: str, fix_suggestion: str):
        self.name = name
        self.severity = severity  # "High", "Medium", "Low"
        self.pattern = pattern
        self.description = description
        self.fix_suggestion = fix_suggestion
        
    def find_matches(self, code: str) -> List[Tuple[int, str]]:
        """
        Find all matches of this pattern in the given code.
        
        Args:
            code (str): The Solidity code to scan
            
        Returns:
            List[Tuple[int, str]]: List of tuples containing (line_number, matched_code)
        """
        matches = []
        lines = code.split('\n')
        
        # Compile the regex pattern
        regex = re.compile(self.pattern, re.IGNORECASE | re.MULTILINE)
        
        # Check each line for matches
        for i, line in enumerate(lines, 1):
            if regex.search(line):
                matches.append((i, line.strip()))
                
        return matches

# Define vulnerability patterns
VULNERABILITY_PATTERNS = {
    "reentrancy": VulnerabilityPattern(
        name="Reentrancy Attack",
        severity="High",
        pattern=r'\.call\(|\.send\(|\.transfer\(',
        description="External calls can be hijacked by malicious contracts, leading to reentrancy attacks.",
        fix_suggestion="Use the Checks-Effects-Interactions pattern. Consider using transfer() instead of call.value(). Also use mutex locks (reentrancy guards)."
    ),
    
    "integer_overflow": VulnerabilityPattern(
        name="Integer Overflow/Underflow",
        severity="High",
        pattern=r'(\+\+|--|\+=|-=|\+|-|=|>=|<=|>|<)\s*\d+',
        description="Arithmetic operations without proper checks can cause integer overflow or underflow.",
        fix_suggestion="Use OpenZeppelin's SafeMath library or Solidity 0.8.x which has built-in overflow checks."
    ),
    
    "unchecked_external_call": VulnerabilityPattern(
        name="Unchecked External Call",
        severity="Medium",
        pattern=r'\.call\(|\.send\(',
        description="External calls that don't check return values can silently fail, leading to unexpected behavior.",
        fix_suggestion="Always check the return value of external calls. Use require() to validate the result."
    ),
    
    "access_control": VulnerabilityPattern(
        name="Improper Access Control",
        severity="High",
        pattern=r'function\s+\w+\s*\([^)]*\)\s*(public|external)',
        description="Functions with critical operations lack proper access control modifiers like onlyOwner.",
        fix_suggestion="Add appropriate access control modifiers (e.g., onlyOwner) to restrict function access."
    ),
    
    "hardcoded_address": VulnerabilityPattern(
        name="Hardcoded Addresses",
        severity="Medium",
        pattern=r'0x[a-fA-F0-9]{40}',
        description="Addresses hardcoded in the contract make it inflexible and pose security risks.",
        fix_suggestion="Use constructor parameters or configuration functions to set addresses dynamically."
    )
}

def get_all_patterns() -> Dict[str, VulnerabilityPattern]:
    """Return all vulnerability patterns."""
    return VULNERABILITY_PATTERNS