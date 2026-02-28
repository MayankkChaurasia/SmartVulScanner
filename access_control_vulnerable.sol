// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

// Contract demonstrating access control vulnerability
contract AccessControlVulnerable {
    address public owner;
    uint256 public contractBalance;
    
    constructor() {
        owner = msg.sender;
    }
    
    // Vulnerable - missing access control modifier
    function setOwner(address newOwner) public {
        owner = newOwner; // Anyone can change the owner!
    }
    
    // Vulnerable - missing access control modifier
    function withdrawAll() public {
        // Anyone can withdraw all funds!
        payable(msg.sender).transfer(address(this).balance);
    }
    
    // Vulnerable - missing access control modifier
    function updateBalance(uint256 newBalance) public {
        contractBalance = newBalance; // Anyone can update the balance!
    }
    
    receive() external payable {}
}