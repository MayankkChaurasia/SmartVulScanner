"""
Reporter module for the Smart Contract Vulnerability Scanner.

This module generates formatted security reports from vulnerability findings.
"""

from typing import List
from .analyzer import VulnerabilityFinding

class SecurityReport:
    """Represents a security report generated from vulnerability findings."""
    
    def __init__(self, findings: List[VulnerabilityFinding]):
        self.findings = findings
        
    def generate_report(self) -> str:
        """
        Generate a formatted security report.
        
        Returns:
            str: Formatted security report as a string
        """
        if not self.findings:
            return "✅ No vulnerabilities detected!\n\n"
            
        report = f"🚨 Found {len(self.findings)} potential vulnerabilities:\n\n"
        
        # Group findings by vulnerability type
        findings_by_type = {}
        for finding in self.findings:
            if finding.pattern.name not in findings_by_type:
                findings_by_type[finding.pattern.name] = []
            findings_by_type[finding.pattern.name].append(finding)
            
        # Generate report for each vulnerability type
        for vuln_type, findings in findings_by_type.items():
            report += f"## {vuln_type} ({findings[0].pattern.severity} Severity)\n"
            report += f"{findings[0].pattern.description}\n\n"
            report += "### Detected Instances:\n"
            
            for finding in findings:
                report += f"- Line {finding.line_number}: `{finding.code_snippet}`\n"
                
            report += f"\n### Suggested Fix:\n{findings[0].pattern.fix_suggestion}\n\n"
            report += "---\n\n"
            
        return report
    
    def get_summary(self) -> str:
        """
        Generate a summary of the security report.
        
        Returns:
            str: Summary of the security report
        """
        if not self.findings:
            return "✅ No vulnerabilities detected!"
            
        # Count vulnerabilities by severity
        high_count = sum(1 for f in self.findings if f.pattern.severity == "High")
        medium_count = sum(1 for f in self.findings if f.pattern.severity == "Medium")
        low_count = sum(1 for f in self.findings if f.pattern.severity == "Low")
        
        summary = "Security Scan Summary:\n"
        summary += f"- High Severity Issues: {high_count}\n"
        summary += f"- Medium Severity Issues: {medium_count}\n"
        summary += f"- Low Severity Issues: {low_count}\n"
        summary += f"- Total Issues: {len(self.findings)}"
        
        return summary