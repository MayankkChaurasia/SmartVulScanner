"""
Test script for the Smart Contract Vulnerability Scanner.

This script tests the scanner with a sample vulnerable contract.
"""

from scanner.analyzer import SmartContractAnalyzer
from scanner.reporter import SecurityReport

def test_scanner():
    """Test the scanner with a sample vulnerable contract."""
    
    # Sample vulnerable Solidity code
    sample_code = '''
    // SPDX-License-Identifier: MIT
    pragma solidity ^0.8.0;

    contract VulnerableBank {
        mapping(address => uint256) public balances;
        address public owner;
        
        constructor() {
            owner = msg.sender;
        }
        
        modifier onlyOwner() {
            require(msg.sender == owner);
            _;
        }
        
        function deposit() public payable {
            balances[msg.sender] += msg.value;
        }
        
        function withdraw(uint256 amount) public {
            require(balances[msg.sender] >= amount);
            
            // Vulnerable to reentrancy attack
            (bool sent, ) = msg.sender.call{value: amount}("");
            require(sent, "Failed to send Ether");
            
            balances[msg.sender] -= amount;
        }
        
        function getBalance() public view returns (uint256) {
            return balances[msg.sender];
        }
        
        // Integer overflow vulnerability (in older Solidity versions)
        function unsafeAdd(uint256 a, uint256 b) public pure returns (uint256) {
            return a + b; // Potential overflow
        }
        
        // Hardcoded address
        function sendToDev() public {
            address dev = 0x742d35Cc6634C0532925a3b8D91D0a6b3b7E0A5A;
            payable(dev).transfer(address(this).balance);
        }
        
        // Function with improper access control
        function changeOwner(address newOwner) public {
            owner = newOwner; // Missing access control
        }
        
        // Unchecked external call
        function unsafeCall(address _addr, bytes memory _data) public {
            _addr.call(_data); // Return value not checked
        }
        
        // Fallback function
        fallback() external payable {}
        
        receive() external payable {}
    }
    '''
    
    print("Testing Smart Contract Vulnerability Scanner...")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = SmartContractAnalyzer()
    
    # Scan the contract
    findings = analyzer.scan_contract(sample_code)
    
    # Generate report
    report = SecurityReport(findings)
    
    # Print summary
    print(report.get_summary())
    print("\n" + "=" * 50)
    
    # Print full report
    print(report.generate_report())

if __name__ == "__main__":
    test_scanner()