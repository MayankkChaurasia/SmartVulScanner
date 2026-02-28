"""
Analyzer module for the Smart Contract Vulnerability Scanner.

This module provides the core analysis engine that scans Solidity code for vulnerabilities
using predefined patterns.
"""

from typing import List, Dict, Tuple
from .patterns import get_all_patterns, VulnerabilityPattern

class VulnerabilityFinding:
    """Represents a detected vulnerability in the code."""
    
    def __init__(self, pattern: VulnerabilityPattern, line_number: int, code_snippet: str):
        self.pattern = pattern
        self.line_number = line_number
        self.code_snippet = code_snippet

class SmartContractAnalyzer:
    """Main analyzer class for scanning Solidity smart contracts."""
    
    def __init__(self):
        """Initialize the analyzer with vulnerability patterns."""
        self.patterns = get_all_patterns()
        
    def scan_contract(self, code: str) -> List[VulnerabilityFinding]:
        """
        Scan the provided Solidity code for vulnerabilities.
        
        Args:
            code (str): The Solidity code to analyze
            
        Returns:
            List[VulnerabilityFinding]: List of detected vulnerabilities
        """
        findings = []
        
        # Apply each pattern to the code
        for pattern_key, pattern in self.patterns.items():
            matches = pattern.find_matches(code)
            for line_number, code_snippet in matches:
                finding = VulnerabilityFinding(pattern, line_number, code_snippet)
                findings.append(finding)
                
        return findings
    
    def get_vulnerability_stats(self, findings: List[VulnerabilityFinding]) -> Dict[str, int]:
        """
        Get statistics about the detected vulnerabilities.
        
        Args:
            findings (List[VulnerabilityFinding]): List of detected vulnerabilities
            
        Returns:
            Dict[str, int]: Count of vulnerabilities by severity
        """
        stats = {"High": 0, "Medium": 0, "Low": 0}
        
        for finding in findings:
            severity = finding.pattern.severity
            if severity in stats:
                stats[severity] += 1
                
        return stats