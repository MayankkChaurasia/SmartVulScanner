// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

// Contract demonstrating unchecked external call vulnerability
contract UncheckedCallVulnerable {
    address public owner;
    
    constructor() {
        owner = msg.sender;
    }
    
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    
    // Vulnerable - external call without checking return value
    function unsafeTransfer(address recipient, uint256 amount) public onlyOwner {
        // This call might fail silently
        recipient.call{value: amount}("");
    }
    
    // Vulnerable - another unchecked external call
    function unsafeDelegateCall(address target, bytes memory data) public onlyOwner {
        // This delegatecall might fail silently
        target.delegatecall(data);
    }
    
    // Vulnerable - unchecked call with data
    function unsafeCallWithData(address target, bytes memory data) public onlyOwner {
        // This call might fail silently
        target.call(data);
    }
    
    receive() external payable {}
}